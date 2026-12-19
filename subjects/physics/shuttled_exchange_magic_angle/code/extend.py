"""Two-dot tilted confinement, gate slopes and wavelength shifts. nm, meV, degrees."""
import numpy as np
from scipy.optimize import minimize_scalar
import dqd
import time

original=dqd.potential
def potential(x,y,p):
    if 'theta' in p:
        s,c=np.sin(np.deg2rad(p['theta'])),np.cos(np.deg2rad(p['theta']))
        b=p['ratio']**2-1
        k=p['hwy']**2*p['meff']/(2*dqd.HB2M_E)
        yy=1+b*s*s
        u=y+x*b*s*c/yy
        a=p['a']
        V=k/2*((1+b)/yy*x*x+yy*(u*u-a*a)**2/(4*a*a))
    else:
        V=original(x,y,p)
    if 'gate' in p:
        g=np.deg2rad(p['gate'])
        V+=p['delta']/2*(x*np.cos(g)+y*np.sin(g))**2
    return V

def line(r,t,k):
    return dqd.Wk_line(r['W'],r['x'],r['y'],r['x'][1]-r['x'][0],np.deg2rad(t),k)

def run(p):
    start=time.time()
    p={**dqd.BASE,'a':30.,'norb':32,**p}
    dqd.potential=potential
    try: r=dqd.solve(p)
    finally: dqd.potential=original
    xx,yy,xy=[r['Q'][i] for i in ('xx','yy','xy')]
    t=np.rad2deg(np.arctan(np.sqrt(-yy/xx))) if xx*yy<0 else None
    roots=sorted(float(np.rad2deg(np.arctan(z))%180) for z in np.roots([xx,-2*xy,yy]) if np.isreal(z))
    out=dict(p=p,J=r['J']*1000,Q=r['Q'],diag=t,roots=roots,mass=r['intW'])
    if 'gate' not in p and roots:
        a=p.get('theta',roots[0])
        b=min(roots,key=lambda z:abs(z-a))
        s,c=np.sin(np.deg2rad(a)),np.cos(np.deg2rad(a))
        out['q']=xx*s*s-2*xy*s*c+yy*c*c
        X,Y=np.meshgrid(r['x'],r['y'],indexing='ij')
        W=r['W']*p['h']**2
        if 'theta' not in p:
            x=r['x']
            p0=W.sum(1)
            p2=(W*Y**2).sum(1)
            sig=np.sqrt((p2*x*x).sum()/p2.sum())
            g=np.exp(-0.5*(x/sig)**2)
            g/=g.sum()
            err=lambda A,B:np.linalg.norm(A-B)/np.linalg.norm(A)
            out.update(sig=sig,err0=err(p0,xx*((x/sig)**2-1)*g/sig**2),
                       err2=err(p2,2*yy*g))
        z=-s*X+c*Y
        m4=np.sum(W*z**4)/24
        dq=2*((xx-yy)*s*c-xy*(c*c-s*s))
        out.update(m4=m4,dq=dq,terms=[np.sum(W*m)/24 for m in ((s*X)**4,6*(s*c*X*Y)**2,(c*Y)**4)])
        out['m6']=np.sum(W*z**6)/720
        spec={}
        for lc in (10,30,100,300):
            k=np.linspace(0,10/lc,251)
            wt=dqd.SV(k,lc,'gauss')
            def cost(u):
                return np.trapezoid(wt*abs(line(r,u,k))**2,k)/np.pi
            lo=minimize_scalar(cost,bounds=(b-4,b+4),method='bounded',options={'xatol':1e-8})
            spec[str(lc)]=dict(opt=lo.x,raw=cost(a),best=lo.fun,ax=cost(90),
                shift=lo.x-a,pred=np.rad2deg(5*m4/dq/lc**2) if dq and 'theta' not in p else None)
        out['spec']=spec
    return dict(name=p['name'],**out,secs=time.time()-start)

def configs(stage):
    if stage=='refine':
        return [dict(name=f'm{v}_{n}_{h}',x4=v,norb=n,h=h)
                for n,h in [(52,2.),(60,2.),(52,1.5)] for v in (0,.02,.03,.04,.05,.06,.08,.2)]+[
                dict(name=f'r{u}_{t}_{n}',ratio=u,theta=t,norb=n)
                for u,t in zip((.7,.85,1.,1.15,1.3),(73.629,75.888,77.030,77.739,78.294)) for n in (32,44)]
    if stage=='pilot': return [dict(name='test',theta=75,ratio=1.2)]
    if stage=='scan':
        return ([dict(name=f't{u}_{t}',theta=t,ratio=u) for u in (.7,.85,1.,1.15,1.3)
                 for t in (0,45,60,65,68,70,72,74,76,78,80,82,84,86,88,90)]
                +[dict(name=f'x{v}_{n}',x4=v,norb=n) for n in (32,44)
                  for v in (0,.005,.01,.02,.03,.05,.08,.12,.2,.5,1,2)])
    if stage=='gate':
        return [dict(name=f'g{u}_{n}_{g}_{d}',theta=75,ratio=u,norb=n,gate=g,delta=d)
                for u in (1.,1.2,.8) for n in (32,44) for g in (0,45,90,165)
                for d in (-2e-5,2e-5)]+[dict(name=f'g{u}_{n}',theta=75,ratio=u,norb=n)
                for u in (1.,1.2,.8) for n in (32,44)]
    if stage=="tuned":
        return [dict(name=f"m{n}_{h}",norb=n,h=h,x4=v) for n,h,v in [(52,2.,.034742268),(60,2.,.034782149),(52,1.5,.034389823)]]+[
            dict(name=f"p{u}_{a}",ratio=u,a=a,theta=float(np.degrees(np.arccos(7/a))),norb=36)
            for u in (.7,1.,1.3) for a in range(22,41,2)]
    if stage=="pitch":
        return [dict(name=f"p{u}_{a}",ratio=u,a=a,theta=float(np.degrees(np.arccos(7/a))),norb=44)
            for u,dist in [(.7,[36,37.34,38]),(1.,[26,27.68,28]),(1.3,[22,24,26,30,36,40])] for a in dist]
    raise ValueError(stage)



