"""Check finite spectral zeros against independent line integrals."""
from scipy.special import roots_genlaguerre
from nextpass import Device
import dqd,numpy as np
def evaluate(p):
    d=Device(p)
    r=p['nodes']
    t0=np.deg2rad(r['theta'])
    nodes=np.sqrt(2*roots_genlaguerre(3,1.5)[0])
    out=[]
    stable=p.get('stable',False)
    def params(v):
        return np.array(r['c'])+v[1:]*[.001,.0001],t0+v[0]*.001
    def system(v):
        c,t=params(v)
        _,W=d.solve(c)
        k=nodes/l
        if stable:
            z=-d.X*np.sin(t)+d.Y*np.cos(t)
            return np.array([-2*(W*(np.sin(h*z/2)/h)**2).sum() for h in k])
        return dqd.Wk_line(W,d.x,d.y,1,t,k).real/k**2
    for l in p.get("lengths",[30,60,100]):
        v=np.zeros(3)
        trail=[]
        for _ in range(7 if stable else 5):
            f=system(v)
            trail.append([v.tolist(),f.tolist()])
            if np.linalg.norm(f)<(2e-13 if stable else 1e-11):break
            D=np.column_stack([(system(v+u)-system(v-u))/.02 for u in .01*np.eye(3)])
            v-=np.linalg.solve(D,f)
            if np.linalg.norm(v)>100:break
        def integral(a):
            k=np.linspace(0,10/l,501)
            c,t=params(a)
            _,W=d.solve(c)
            F=dqd.Wk_line(W,d.x,d.y,1,t,k)
            if stable: F=F.real-W.sum()
            return np.trapezoid(np.exp(-.5*(k*l)**2)*abs(F)**2,k)
        before=integral(np.zeros(3))
        c,t=params(v)
        out.append(dict(l=l,trail=trail,c=c.tolist(),deg=np.degrees(t),ratio=integral(v)/before,before=before))
    return dict(rows=out,summary=[v['ratio'] for v in out])


