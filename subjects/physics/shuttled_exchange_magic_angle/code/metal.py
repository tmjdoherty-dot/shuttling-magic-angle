"""Gap interpolation at the surface. Laplace solution by Poisson integral of each strip."""
import numpy as np,dqd
def design(r,p,axis):
    pitch=p['pitch']
    depth=p['depth']
    edges=np.arange(pitch/2,104,pitch)
    nodes,weights=np.polynomial.legendre.leggauss(12)
    def uniform(s,z,gap):
        E=edges[:,None]+nodes*gap/2
        B=((np.arctan((E+s[:,None,None])/z)+np.arctan((E-s[:,None,None])/z))@weights)/(2*np.pi)
        return np.diff(np.column_stack([np.zeros(len(s)),B,np.ones(len(s))]),axis=1)
    def basis(s,z=depth,gap=p['gap'],oxide=p.get('oxide',0)):
        if not oxide: return uniform(s,z,gap)
        # oxide / silicon interface, assumed permittivity ratio 1:3
        return sum(.5**(j+1)*uniform(s,z+2*j*oxide,gap) for j in range(45))
    s=np.arange(0.,131.)
    def target(a):
        u=a/np.sqrt(2*dqd.HB2M_E/p['meff']/p['hwx'])
        if axis=='x':
            return np.stack([.5*p['hwx']*u**2+.035*u**4,u**4,u**6/(1+(u/4.5)**12)],axis=1)
        return (p['hwy']**2*p['meff']/(4*dqd.HB2M_E)*(a**2-p['a']**2)**2/(4*p['a']**2))[:,None]
    Y=target(s)
    Y-=Y[0].copy()
    # soft continuation into outer guard
    R=42 if axis=='x' else 64
    Y=np.where((s>R)[:,None],Y[R]+(Y[R]-Y[R-1])*20*np.tanh((s[:,None]-R)/20),Y)
    w=np.where(s<=R,1,.04)
    A=basis(s)
    coef=np.linalg.lstsq(np.vstack([w[:,None]*A,.001*np.eye(A.shape[1])]),
                           np.vstack([w[:,None]*Y,np.zeros((A.shape[1],Y.shape[1]))]),rcond=None)[0]
    if axis=="y" and "bar" in p:
        coef=np.column_stack([coef,np.eye(len(coef))[:,0]])
        coef[:,0]+=p["bar"]*coef[:,1]
    err=A@coef[:,:Y.shape[1]]-Y
    return basis(r,p.get('actual',depth),p.get('actualgap',p['gap']),p.get('actualoxide',p.get('oxide',0)))@coef,dict(edges=edges.tolist(),coef=coef.tolist(),mse=np.mean(err[:R+1]**2,axis=0).tolist())
def metal(p,x,y):
    X,a=design(x,p,'x')
    Y,b=design(y,p,'y')
    if 'setpoint' in p:
        X[:,0]=X@[1,*p['setpoint']]*p.get('scale',1.)
    V=X[:,0,None]+Y[None,:,0]
    info=dict(x=a,y=b,minima=[x[np.argmin(X[:,0])],abs(y[np.argmin(Y[:,0])])],barrier=Y[len(y)//2,0]-Y.min())
    shapes=[np.broadcast_to(z[:,None],V.shape) for z in X.T[1:]]
    if "bar" in p: shapes.append(np.broadcast_to(Y[:,1],V.shape))
    return V,shapes,info
def configs(stage):
    if stage=='metal2':
        return [dict(name=f'm{w}_{d}_{ox}_{n}',depth=d,pitch=w,gap=3,norb=n,oxide=ox)
                for w,d in [(15,12),(20,20)] for ox in [4,8] for n in [48,60,72]]+[
            dict(name=f'fixed{w}_{ox}',depth=d,pitch=w,gap=3,norb=60,actualoxide=ox,
                 setpoint=c,scan=True) for w,d,c in [(15,12,[.00969993032987,-.00105859370997]),
                 (20,20,[-.00631120283589,.00048654118566])] for ox in [4,8]]
    if stage=='metal0': return [dict(name=f'm{w}_{d}',depth=d,pitch=w,gap=3,norb=36,scan=True) for w in [10,15,20] for d in [12,20,30]]
    if stage=='metal1': return [dict(name=f'm{w}_{d}_{n}',depth=d,pitch=w,gap=3,norb=n) for w in [10,15,20] for d in [12,20,30] for n in [48,60]]
    raise ValueError(stage)


