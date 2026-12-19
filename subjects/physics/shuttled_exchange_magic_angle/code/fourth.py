import numpy as np,time,metal,nextpass
from scipy.optimize import root

def configs(stage):
    if stage.startswith("shift"):
        return [dict(p,lengths=[np.sqrt(900+2*38.0998/.19/2.33)]) for p in configs("holdfull")]
    if stage=="envelope":
        return [dict(p,name=f"e{p['amp']}_{s}",t2=.419,alpha=1.3,wobble=s) for p in configs("shotfull") if p["N"]==6000 and p["t2"]==.423 for s in (0,.25,.5,1.)]
    if stage.startswith("shot"):
        import json,os,servo
        with open(os.path.join(os.path.dirname(__file__),"../data/data_gainfull.jsonl")) as f:
            R=sorted([r for r in map(json.loads,f) if r["cfg"]["pitch"]==15 and r["cfg"]["norb"]==60],key=lambda r:r["cfg"]["scale"])
        tab=servo.configs()[0]["table"]
        cfg=[dict(name=f"s{a}_{n}_{t}",table=tab,amp=a,N=n,t2=t,curve=[[r["cfg"]["scale"],r["slope"][r["amp"].index(a)],r["summary"][r["amp"].index(a)]] for r in R]) for a in (5,50,100,200,400) for n in (600,6000,60000) for t in ([.423,.2115] if n==6000 else [.423])]
        return cfg[:1] if stage=="shotpilot" else cfg
    if stage.startswith("hold"):
        import json,os
        with open(os.path.join(os.path.dirname(__file__),"../data/data_nodes2.jsonl")) as f:
            R={r["name"]:r for r in map(json.loads,f)}
        cfg=[dict(r["cfg"],points=r["rows"],foreign=R[k.replace(k[:3],"n60")]["rows"][0]) for k,r in R.items()]
        return cfg[:1] if stage=="holdpilot" else cfg
    if stage.startswith("gain"):
        import tracking
        cfg=[dict(p,norb=n,name=p["name"]+"_"+str(n)) for p in tracking.configs("lock1") if p.get("fd") for n in [60,72]]
        return cfg[:1] if stage=="gainpilot" else cfg
    if stage.startswith("bar"):
        cfg=[p for p in metal.configs("metal2") if "actualoxide" in p]
        if stage=="barpilot": return [dict(cfg[0],bar=3.)]
        return [dict(p,norb=n,name=p["name"]+"_"+str(n),bar=9.) for p in cfg for n in (60,72)]
    if stage.startswith("ox"):
        cfg=[p for p in metal.configs("metal2") if "actualoxide" in p]
        if stage=="oxpilot": return cfg[:1]
        return [dict(p,norb=n,name=p["name"]+"_"+str(n)) for p in cfg for n in (48,60,72)]
    return paths(stage)

def run(p):
    t=time.time()
    r=shift(p) if "lengths" in p else shots(p) if "curve" in p else hold(p) if "foreign" in p else gain(p) if "lock" in p else barrier(p) if "bar" in p else retune(p) if "pitch" in p else gate(p)
    return dict(name=p["name"],cfg=p,secs=time.time()-t,**r)

def retune(p):
    base=np.array(p["setpoint"])
    step=np.array([.01,.001])
    logs=[]
    u=np.zeros(2)
    for it in range(6):
        d=nextpass.Device(dict(p,setpoint=(base+step*u).tolist()))
        start=d.measure([0,0],True)
        hist=[]
        def f(v):
            a=d.measure((v-u)*step)
            hist.append(a)
            return np.array(a["m"][1:3])/[1,50]
        if it==0:
            D=np.stack([(f(u+e)-f(u-e))/.02 for e in .01*np.eye(2)],1)
            cond=np.linalg.cond(D)
        sol=root(f,u,options=dict(eps=1.e-9,xtol=1.e-7,maxfev=26))
        v=sol.x
        final=d.measure((v-u)*step,True)
        ds=np.array(d.info["x"]["coef"])[:,1:]@(step*v)
        logs.append(dict(start=start,u=u.tolist(),end=final,v=v.tolist(),hist=hist,dV=ds.tolist(),info=d.info))
        del d
        if np.max(abs(v-u))<1e-4 or np.max(abs(v))>10:break
        u=v
    return dict(logs=logs,cond=cond,summary=[cond,v.tolist(),start["m"][1:3],final["m"][1:3],final["J"],max(abs(ds))])


def paths(stage):
    if stage=="edgepilot":
        return [dict(name="pilot",l=30,L=1200,deg="Q",turns=1,h=2.5)]
    if stage=="edge":
        return [dict(name=f"{l}_{L}_{deg}_{turns}_{h}",l=l,L=L,deg=deg,turns=turns,h=h)
            for l in [30,100] for L in [300,1200] for deg in ["Q",90] for turns in [1,11]
            for h in ([2.5,2.] if turns==1 else [2.5])]
    raise KeyError(stage)

def travel(t,a,rest):
    # Smooth cosine acceleration from rest over rest*T on either end
    u=np.minimum(t,1-t)
    if rest:
        u=np.where(u<rest,.5*(u-rest*np.sin(np.pi*u/rest)/np.pi),u-rest/2)/(1-rest)
    s=u.copy()
    for _ in range(12):
        s-=(s-a*np.sin(2*np.pi*s)/(2*np.pi)-u)/(1-a*np.cos(2*np.pi*s))
    return np.where(t>.5,1-s,s)

def gate(p):
    from pulses import kernels,spectrum,propagate,sici,toeplitz
    h=p["h"]
    J,x,y,Z,M,th=kernels(dict(h=h,mid=-1.802291 if h==2.5 else -1.80516))
    l,L=p["l"],p["L"]
    deg=p["deg"]
    q,S=spectrum(x,y,Z,M,th if deg=="Q" else np.deg2rad(deg),l,True)
    P=np.pi*p["turns"]
    T=P*.6582119569/J
    n=(320 if h==2.5 else 640)
    tau=(np.arange(n)+.5)/n
    f=(10*T/.6582119569)**2/6
    v=2*np.pi*T*np.arange(1,n)/n
    temporal=toeplitz(np.r_[1,(sici(10*v)[1]-sici(1e-6*v)[1])/np.log(1e7)])
    R=toeplitz(np.cos(P*np.arange(n)/n))
    rows=[]
    for a,rest in [(a,r) for a in [-.5,0,.5,.75] for r in [0,.05]]+[(.75,.01),(.75,.1)]:
        pos=travel(tau,a,rest)
        modes=np.exp(1j*np.outer(pos*L/l,q))
        A,B,D=[((modes*w)@modes.conj().T).real for w in S.T]
        lin=lambda scale:[f*(A*scale).mean(),f*(B*R*scale).mean()]
        sim=None
        if a in (0,.5,.75) and rest in (0,.05):
            C=np.block([[A,D],[D.T,B]])*np.tile(temporal,(2,2))
            sim=propagate(C,n,P,10,T,982 if h==2 else 321,4096)
        rows.append(dict(a=a,rest=rest,vmax=max(np.diff(pos)*n),qs=lin(1),band=lin(temporal),sim=sim))
    return dict(J=J,T=T,n=n,rows=rows,summary=[sum(r["band"])/sum(rows[2]["band"]) for r in rows])



def barrier(p):
    # Central longitudinal strip as a third, independent electrode.
    u=np.array([1.,-.3,p['bar']])
    def device(u):
        return nextpass.Device(dict(p,setpoint=(p["setpoint"]+u[:2]*[.01,.001]).tolist(),bar=u[2]))
    logs=[]
    for i in range(6):
        d=device(u)
        start=d.measure([0,0,0],True)
        item=dict(start=start,u=u.tolist(),info=d.info)
        logs.append(item)
        if "m" not in start or (max(abs(np.array(start["m"][1:3])/[1,50]))<1e-6 and abs(start["J"]-.66)<1e-5): break
        def f(v):
            a=d.measure((v-u)*[.01,.001,1])
            return [a['m'][1]*10,a['m'][2]*.2,np.log(a["J"]/.66)]
        sol=root(f,u,options=dict(eps=1.e-9,xtol=1.e-6,maxfev=35))
        item.update(v=sol.x.tolist(),err=sol.fun.tolist())
        if max(abs(sol.x))>30:break
        u=sol.x
        del d
    return dict(logs=logs,summary=[u.tolist(),start["J"],start.get("m"),start.get("theta")])




def gain(p):
    from tracking import probe,brentq
    d=nextpass.Device(p)
    b=d.measure([0,0])
    _,W=d.solve([0,0])
    ideal=lambda a:(W*probe(d,p,np.deg2rad(a),30)).sum()
    deg=brentq(ideal,b["theta"]-2,b["theta"]+2)
    offsets=[-.25,0,.25]
    amp=np.array([5,25,50,100,200,400])
    data=[]
    for a in offsets:
        d.add(probe(d,p,np.deg2rad(deg+a),30))
        data.append([[d.solve([0,0,s*v*.001])[0] for s in [1,-1]] for v in amp])
        for block in d.blocks:block[2].pop()
    z=np.array(data)
    F=(z[:,:,0]-z[:,:,1])*241798.9242/2
    slope=(F[2]-F[0])/.5
    return dict(deg=deg,base=b,data=data,amp=amp.tolist(),F=F.tolist(),slope=slope.tolist(),
                summary=(-F[1]/slope).tolist())



def hold(p):
    d=nextpass.Device(p)
    k=np.linspace(0,.5,2001)
    ls=np.array([20,24,27,30,33,36,39,45,60,90,100,120])
    w=np.exp(-.5*np.outer(ls,k)**2)
    rows=[]
    for r in [dict(deg=p['nodes']['theta'],c=p['nodes']['c']),*p["points"],p["foreign"]]:
        _,W=d.solve(r["c"])
        t=np.deg2rad(r["deg"])
        F=nextpass.dqd.Wk_line(W,d.x,d.y,1,t,k).real-W.sum()
        rows.append(np.trapezoid(F*F*w,k).tolist())
    ratios=np.array(rows)/rows[0]
    return dict(ls=ls.tolist(),power=rows,ratios=ratios.tolist(),summary=ratios[1].tolist())



def shots(p):
    from scipy.interpolate import CubicSpline
    tab=np.array(p['table'])
    predict=CubicSpline(tab[:,0],tab[:,1:])
    curve=np.array(p['curve'])
    cal=CubicSpline(curve[:,0],curve[:,1:])
    rng=np.random.default_rng(242)
    N,K=800,512
    g=1+.06*np.sin(2*np.pi*np.arange(N)[:,None]/200+rng.random(K)*2*np.pi)
    drift=0.
    for j in range(N):
        drift=.96*drift+.002*rng.normal(size=K)
        g[j]+=drift
    g=np.clip(g,.9,1.1)
    target=predict(g)[:,:,1]
    ref=predict(1.)
    slope,bias=cal(g).transpose(2,0,1)
    center=predict(g)[:,:,3]+bias
    s0,b0=cal(1.)
    # Unknown common carrier phase is shared by interleaved probe signs.
    common=rng.uniform(-np.pi,np.pi,(N,K))
    alpha=p.get("alpha",2)
    t=p["t2"]*alpha**(-1/alpha)
    C=.807*np.exp(-1/alpha-.5*(2*np.pi*t*p.get("wobble",0))**2)
    shots=p["N"]//4
    rad=2*np.pi*t*.001
    out={}
    for mode in ["fixed","one","both","offset","scramble"]:
        theta=np.full(K,ref[1])
        E=[]
        for j in range(N):
            E.append(theta-target[j])
            if mode=="fixed":continue
            u=theta-center[j]
            # Local linearization only. Track near lock, no acquisition claim.
            delta=(slope[j]*u+(20 if mode=="offset" else 0))*rad
            phase=common[j]+np.array([[1],[-1]])*delta
            def sample(f,n):
                return 2*rng.binomial(n,.5+.5*C*f)/n-1
            if mode=="one":
                X=sample(np.sin(phase),2*shots)
                y=(X[0]-X[1])/(2*C*rad)
            else:
                Z=sample(np.cos(phase),shots)+1j*sample(np.sin(phase),shots)
                y=np.angle(Z[0]*Z[1].conj())/(2*rad)
            if mode=="scramble": y=rng.permutation(y)
            theta=np.clip(theta-np.clip(.4*(y/s0-(ref[1]-ref[3]-b0)),-.5,.5),ref[1]-2.5,ref[1]+2.5)
        e=np.array(E)[30:]
        out[mode]=dict(rms=np.sqrt(np.mean(e**2)),p95=np.quantile(abs(e),.95),outside=np.mean(abs(e)>.25))
    return dict(rows=out,summary=[v["rms"] for v in out.values()])



def shift(p):
    import nodes
    opt=nodes.evaluate(p)['rows'][0]
    r=hold(dict(p,points=[opt,p['points'][0],p['points'][1]]))
    return dict(**r,opt=opt)


