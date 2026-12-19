"""Feedback driven only by the observed exchange half-difference. Angles in degrees."""
import numpy as np
from scipy.interpolate import CubicSpline
def configs():
    import json,os
    with open(os.path.join(os.path.dirname(__file__),'../data/data_lock1.jsonl')) as f:
        R=sorted((r for r in map(json.loads,f) if 'scale' in r['cfg']), key=lambda r:r['cfg']['scale'])
    return [dict(servo=True,name=f'{w}_{l}_{sigma}',sigma=sigma,table=[
        [r['cfg']['scale'],*r['rows'][l]['angles'],*r['rows'][l]['coeff']] for r in R if r['cfg']['pitch']==w])
        for w in [15,20] for l in [0,1] for sigma in [.05,.5,2]]
def simulate(p):
    data=np.array(p['table'])
    predict=CubicSpline(data[:,0],data[:,1:])
    rng=np.random.default_rng(242)
    N,K=800,512
    step=np.arange(N)[:,None]
    phase=rng.random(K)*2*np.pi
    g=1+.06*np.sin(2*np.pi*step/200+phase)
    drift=0.
    for j in range(N):
        drift=.96*drift+.002*rng.normal(size=K)
        g[j]+=drift
    g=np.clip(g,.9,1.1)
    pred=predict(g)
    target=pred[:,:,1]
    ref=predict(1.)
    noise=rng.normal(size=(N,K))*p['sigma']
    slope=ref[5]
    bias=ref[1]-ref[3]
    rows={}
    for mode in ['fixed','raw','correct','shuffle','fast']:
        # shuffle paired detector readings between independent devices
        theta=np.full(K,ref[1] if mode=='fixed' else ref[1]+2)
        err=[]
        for j in range(N):
            err.append(theta-target[j])
            if mode=='fixed':continue
            u=theta-pred[j,:,3]
            y=np.polynomial.polynomial.polyval(u,pred[j,:,4:].T,tensor=False)+noise[j]
            if mode=='shuffle':y=rng.permutation(y)
            correction=0 if mode=='raw' else bias
            gain=.85 if mode=='fast' else .4
            theta=np.clip(theta-np.clip(gain*(y/slope-correction),-.5,.5),ref[1]-2.5,ref[1]+2.5)
        E=np.abs(err)
        rows[mode]=dict(rms=np.sqrt(np.mean(E[30:]**2)),p95=np.quantile(E[30:],.95),
                        first20=np.sqrt(np.mean(E[:20]**2,axis=1)).tolist())
    return dict(rows=rows,summary=[v['rms'] for v in rows.values()])

