"""Infer a fixed tensor from measured exchange slopes. Inputs in consistent units."""
import numpy as np

def estimate(slopes,curvatures,sigma=None):
    """Rows of curvatures = d(Kxx,Kyy,Kxy)/dV for Vpot=r.T K r/2.
    slopes = dJ/dV. sigma optionally gives independent slope standard deviations.
    Returns Q, directions in [0,180) degrees, propagated errors, condition number.
    Assumes full rank, no gradient response, no higher spatial terms.
    """
    C=np.asarray(curvatures,float)*[1.,1.,2.]
    y=np.asarray(slopes,float)
    if C.shape!=(len(y),3): raise ValueError('Need three Hessian components per row')
    if sigma is not None:
        w=1/np.broadcast_to(np.asarray(sigma,float),y.shape)
        if not (np.isfinite(w)&(w>0)).all(): raise ValueError('Invalid uncertainty')
        C,y=C*w[:,None],y*w
    q,_,rank,s=np.linalg.lstsq(C,y,rcond=None)
    if rank<3: raise ValueError('Independent curvatures required')
    a,b,c=q
    eig,U=np.linalg.eigh([[a,c],[c,b]])
    if eig[0]==0 or eig[1]==0: raise ValueError('Degenerate zero, linear error propagation fails')
    roots=[]
    if eig[0]<0<eig[1]:
        for sign in (-1,1):
            x,y=U@np.array([np.sqrt(eig[1]),sign*np.sqrt(-eig[0])])
            t=np.arctan2(-x,y)%np.pi
            u,v=np.sin(t),np.cos(t)
            g=np.array([u*u,v*v,-2*u*v])
            err=np.linalg.norm(g@np.linalg.pinv(C))/(2*np.sqrt(-np.prod(eig)))
            roots.append((float(np.degrees(t)),float(np.degrees(err)) if sigma is not None else None))
    return q,sorted(roots),s[0]/s[-1]

if __name__=="__main__":
    from report import load
    D=load("gate")
    C=[[1,0,0],[.5,.5,.5],[0,1,0]]
    for u in (1.,.8,1.2):
        k=f"g{u}_44"
        S=[(D[f"{k}_{i}_2e-05"]["J"]-D[f"{k}_{i}_-2e-05"]["J"])/.04 for i in (0,45,90)]
        q,roots,cond=estimate(S,C,1e-8/np.sqrt(2)/2e-5)
        assert abs(roots[0][0]-D[k]["roots"][0])<.02
        print(k,q,roots,cond)
    assert estimate([1,1,1],C)[1]==[]
    try: estimate([1,1,1],[C[0]]*3)
    except ValueError: pass
    else: raise AssertionError('rank check')
