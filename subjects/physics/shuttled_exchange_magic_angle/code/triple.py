"""Three electrons, two up and one down. CI in an antisymmetric up-pair basis."""
import numpy as np
from scipy.sparse.linalg import LinearOperator,eigsh
from scipy.optimize import minimize_scalar
import dqd,time

def conf(X,Y,p):
    d=p['d']
    k=p['hwy']**2*p['meff']/(2*dqd.HB2M_E)
    return .5*k*(X**2+np.minimum(Y**2,(abs(Y)-d)**2))+p['mid']*np.exp(-.5*(Y/16)**2)+p.get('bias',0)*Y

def states(e,T):
    n=len(e)
    i,j=np.triu_indices(n,1)
    G=T.transpose(0,2,1,3).reshape(n*n,n*n)
    D=e[i,None]+e[j,None]+e[None,:]
    def lift(v):
        A=np.zeros((n,n,n))
        A[i,j]=v.reshape(-1,n)/np.sqrt(2)
        A[j,i]=-A[i,j]
        return A
    def act(v):
        A=lift(v)
        B=(G@A.reshape(n*n,n)).reshape(A.shape)
        C=(G@A.swapaxes(1,2).reshape(n*n,n)).reshape(A.shape).swapaxes(1,2)
        B+=C-C.swapaxes(0,1)
        return D.ravel()*v+np.sqrt(2)*B[i,j].ravel()
    H=LinearOperator((D.size,)*2,matvec=act,dtype=float)
    E,V=eigsh(H,k=4,which='SA',v0=np.random.default_rng(42).normal(size=D.size),tol=1e-11)
    Psi=[lift(v) for v in V.T]
    quartet=[np.linalg.norm((A+A.transpose(1,2,0)+A.transpose(2,0,1))/3)**2 for A in Psi]
    ids=[i for i,q in enumerate(quartet) if q<1e-6]
    if len(ids)<2 or ids[0]!=0: return E,quartet,None,None,None
    return E,quartet,ids[1],Psi[0],Psi[ids[1]]

def rho(A,B,phi):
    n=len(A)
    f=lambda a:a.reshape(n,-1)
    R=2*f(A)@f(B).T+f(A.transpose(2,0,1))@f(B.transpose(2,0,1)).T
    return ((R@phi)*phi).sum(0)

def run(p):
    t0=time.time()
    p={**dqd.BASE,'norb':15,'d':45,'mid':0,'h':2.5,**p}
    p['a']=p['d']
    x,y=dqd.grid(p)
    old=dqd.potential
    dqd.potential=conf
    try: e,phi,X,Y=dqd.single_particle(p,x,y,p['norb'])
    finally: dqd.potential=old
    E,q,id1,A,B=states(e,dqd.coulomb_tensor(phi,x,y,p))
    if id1 is None: return dict(name=p['name'],p=p,J=None,E=E.tolist(),quartet=q,secs=time.time()-t0)
    P=phi.reshape(len(e),-1)
    den=lambda a,b:rho(a,b,P).reshape(X.shape)
    f,g=den(A,A),den(B,B)
    occ=[[p['h']**2*D[mask].sum() for mask in (Y<-p['d']/2,abs(Y)<=p['d']/2,Y>p['d']/2)] for D in (f,g)]
    def describe(W):
        w=W*p['h']**2
        xx,yy,xy=[(w*m).sum()/2 for m in (X*X,Y*Y,X*Y)]
        dip=[(w*m).sum() for m in (X,Y)]
        th=np.rad2deg(np.arctan(np.sqrt(-yy/xx))) if xx*yy<0 else None
        return dict(cubic=(w*Y**3).sum(),mixed=(w*Y*X**2).sum(),mass=w.sum(),dip=dip,Q=[xx,yy,xy],theta=th,
                    even=np.linalg.norm(W-W[:,::-1])/np.linalg.norm(W),
                    odd=np.linalg.norm(W+W[:,::-1])/np.linalg.norm(W))
    Z,M=g-f,2*den(A,B)
    z,m=describe(Z),describe(M)
    spectra={}
    for lc in (10,30,100,300):
        k=np.linspace(0,9/lc,201)
        w=dqd.SV(k,lc,'gauss')
        def cost(t):
            return np.array([np.trapezoid(w*abs(dqd.Wk_line(W,x,y,p['h'],np.radians(t),k))**2,k)/np.pi for W in (Z,M)])
        ts=np.arange(0,91,3.)
        C=np.array([cost(t) for t in ts])
        def opt(v):
            i=(C@v).argmin()
            r=minimize_scalar(lambda t:cost(t)@v,bounds=(max(0,ts[i]-3),min(90,ts[i]+3)),method='bounded')
            return min((r.fun,r.x),(C[i]@v,ts[i]))[1]
        a,b,c=[opt(v) for v in ([1,0],[0,1],[1,1])]
        spectra[str(lc)]=dict(opt=[a,b,c],atZ=cost(a).tolist(),at90=C[-1].tolist(),at0=C[0].tolist(),atSum=cost(c).tolist(),atQ=cost(z['theta']).tolist() if z['theta'] else None,grid=C.tolist())
    return dict(name=p['name'],p=p,J=1000*(E[id1]-E[0]),E=E.tolist(),quartet=q,occ=occ,Z=z,M=m,spec=spectra,secs=time.time()-t0)

def configs(stage):
    if stage=='tri0': return [dict(name='base')]
    if stage=='tri':
        return [dict(name=f'n{n}_{d}_{v}',norb=n,d=d,mid=v) for n in (12,18,24) for d in (35,45,55) for v in (-1.5,0,1.5)]+[dict(name=f'b{v}',norb=18,bias=v) for v in (-.003,.001,.003)]
    if stage=="tri2":
        return [dict(name=f"n{n}_{d}_{v}",norb=n,d=d,mid=v) for n in (24,30,36) for d in (35,) for v in (-3,-2.5,-2,-1.75,-1.5,-1,0,1.5)]
    if stage=="tri3":
        return [dict(name=f"n{n}_{d}_{v}_{h}",norb=n,d=d,mid=v,h=h)
                for n,d,h in [(30,35,2.5),(36,35,2.5),(36,35,2.),(42,35,2.5),(30,30,2.5),(30,40,2.5)]
                for v in ((-1.82,-1.802,-1.78) if d==35 else (-2.5,-2,-1.8,-1.5,-1))]
    if stage=="tri4":
        return [dict(name=f"c{v}",norb=36,d=35,mid=v,h=2.5) for v in (-1.803,-1.802291,-1.8015,-1.801,-1.80066,-1.8,-1.799,-1.795,-1.79,-1.788,-1.786,-1.784,-1.78,-1.76,-1.74,-1.72,-1.70,-1.68,-1.66,-1.64)]+[
            dict(name=f"fine{v}",norb=36,d=35,mid=v,h=2.) for v in (-1.80516,-1.80355)]
    raise ValueError(stage)





