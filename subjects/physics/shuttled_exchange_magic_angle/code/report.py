"""Summarize saved data only. Run from code/."""
import numpy as np,json
from scipy.interpolate import PchipInterpolator
from scipy.optimize import brentq

def load(stage):
    return {r['name']:r for r in map(json.loads,open('../data/data_'+stage+'.jsonl'))}

def scan():
    S=load("scan")
    for u in (.7,.85,1.,1.15,1.3):
        R=sorted((r for r in S.values() if r['p'].get('ratio')==u),key=lambda r:r['p']['theta'])
        t=[r['p']['theta'] for r in R]
        def root(f):
            v=[f(r) for r in R]
            return brentq(PchipInterpolator(t,v),0,90)
        print(u,'root, diagonal, frozen@75-ish, J range',root(lambda r:r['q']/r['J']),root(lambda r:r['diag']-r['p']['theta']),[r['roots'][0] for r in R if r['p']['theta']==74], min(r['J'] for r in R),max(r['J'] for r in R))
    print("x4 n t m4 terms shift10 shift30 shift100 predicted100 e0 e2")
    for r in sorted((r for r in S.values() if 'x4' in r['p']),key=lambda r:r['p']['x4']):
        print(r['p']['x4'],r['p']['norb'],*(f"{v:.5g}" for v in [r['diag'],r['m4'],*r['terms'],*[r['spec'][j]['shift'] for j in ('10','30','100')],r['spec']['100']['pred'],r['err0'],r['err2']]))
def gate():
    G=load("gate")
    for u in (1.,1.2,.8):
        for n in (32,44):
            key=f'g{u}_{n}'
            r=G[key]
            xx,yy,xy=r['Q'].values()
            a,c,b,z=[(G[f'{key}_{g}_2e-05']['J']-G[f'{key}_{g}_-2e-05']['J'])/.04 for g in (0,45,90,165)]
            d=c-(a+b)/2
            t=lambda x,y,w: min(np.rad2deg(np.arctan(np.roots([x,-2*w,y])))%180)
            print(key,'true/FD/diag/q165/FD165/J',*[round(v,6) for v in (t(xx,yy,xy),t(a,b,d),t(a,b,0),r['q'],z,r['J'])], 'Q,FD',*[round(v,6) for v in (xx,yy,xy,a,b,d)])
if __name__=='__main__': scan();gate()
