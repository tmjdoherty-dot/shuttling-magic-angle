"""Logical SU(2) propagation for a translating three-dot qubit."""
import numpy as np, dqd,triple
from scipy.special import sici
from scipy.linalg import toeplitz,cholesky
def kernels(p):
    cfg={**dqd.BASE,'norb':36,'h':p.get('h',2.5),'a':35,'d':35,'mid':p['mid']}
    x,y=dqd.grid(cfg)
    old=dqd.potential
    dqd.potential=triple.conf
    try: e,P,X,Y=dqd.single_particle(cfg,x,y,36)
    finally: dqd.potential=old
    E,q,i,A,B=triple.states(e,dqd.coulomb_tensor(P,x,y,cfg))
    phi=P.reshape(36,-1)
    rho=lambda a,b:triple.rho(a,b,phi).reshape(X.shape)*cfg['h']**2
    Z=rho(B,B)-rho(A,A)
    M=2*rho(A,B)
    th=np.arctan(np.sqrt(-(Z*Y**2).sum()/(Z*X**2).sum()))
    return (E[i]-E[0])*1000,x,y,Z,M,th

def spectrum(x,y,Z,M,t,l,fine):
    # dimensionless longitudinal q, perpendicular k
    q=np.linspace(-8,8,513 if fine else 321)
    k,w=np.polynomial.hermite_e.hermegauss(48 if fine else 28)
    w/=np.sqrt(2*np.pi)
    a,b=np.meshgrid(q,k,indexing='ij')
    ex=np.exp(1j*np.outer((a*np.cos(t)-b*np.sin(t))/l,x))
    ey=np.exp(1j*np.outer((a*np.sin(t)+b*np.cos(t))/l,y))
    F=lambda W:((ex@W)*ey).sum(1).reshape(a.shape)
    z,m=F(Z).real,1j*F(M).imag
    weights=np.exp(-q*q/2)*(q[1]-q[0])/np.sqrt(2*np.pi)
    return q,weights[:,None]*np.column_stack([f@w for f in [abs(z)**2,abs(m)**2,z*m.conj()]])

def propagate(C,n,phase,rms,T,seed,count):
    rng=np.random.default_rng(seed)
    jitter=C.diagonal().max()*1e-12
    try: F=cholesky(C+np.eye(2*n)*jitter,lower=True)
    except np.linalg.LinAlgError:
        print("min relative eigenvalue",np.linalg.eigvalsh(C)[0]/C.diagonal().max(),flush=True)
        raise
    # exact constant Hamiltonian per interval, left multiplication
    z,m=np.split(F@rng.normal(size=(2*n,count))*(rms*T/(2*n*.6582119569)),2)
    a,b=np.ones(count,complex),np.zeros(count,complex)
    for u,v in zip(z+phase/(2*n),m):
        h=np.hypot(u,v)
        c,s=np.cos(h),np.sinc(h/np.pi)
        a,b=(c-1j*u*s)*a-1j*v*s*b,(c+1j*u*s)*b-1j*v*s*a
    a*=np.exp(1j*phase/2)
    err=(2/3)*(a.imag**2+abs(b)**2)
    return [err.mean(),err.std(ddof=1)/np.sqrt(count),abs(1-abs(a)**2-abs(b)**2).max()]

def simulate(p):
    J,x,y,Z,M,th=kernels(p)
    fine=p.get('fine',False)
    l=p['lc']
    rows=[]
    for deg in p.get('angles',['Q',90,0]):
        t=th if deg=='Q' else np.deg2rad(deg)
        q,S=spectrum(x,y,Z,M,t,l,fine)
        for turns,L in p['paths']:
            phase=np.pi*turns
            T=phase*.6582119569/J # ns
            n=max(128,round(6*L/l),turns*10)*(2 if fine else 1)
            tau=np.arange(n)/n
            R=(np.exp(1j*np.outer(tau*L/l,q))@S).real
            if p.get('smooth'):
                pos=(1-np.cos(np.pi*(tau+.5/n)))/2
                modes=np.exp(1j*np.outer(pos*L/l,q))
                mat=np.array([((modes*w)@modes.conj().T).real for w in S.T])
            for high in p.get('bands',[0,10]):
                scale=np.ones(n)
                if high:
                    # separable normalized temporal spectrum, f in GHz
                    lo=1e-6
                    u=tau[1:]*2*np.pi*T
                    scale[1:]=(sici(u*high)[1]-sici(u*lo)[1])/np.log(high/lo)
                z,m,c=(R*scale[:,None]).T
                # M odd, Z even, C_zm(-t)=-C_zm(t)
                A,B,D=toeplitz(z),toeplitz(m),toeplitz(c,-c)
                if p.get('smooth'):
                    A,B,D=[v*toeplitz(scale) for v in mat]
                C=np.block([[A,D],[D.T,B]])
                rms=p.get('rms',10.)
                fac=(T*rms/.6582119569)**2/6
                lin=[fac*A.mean(),fac*(B*toeplitz(np.cos(phase*tau))).mean()]
                sim=propagate(C,n,phase,rms,T,p.get('seed',721),p.get('count',4096))
                rows.append(dict(deg=deg,turns=turns,L=L,T=T,n=n,high=high,lin=lin,sim=sim))
    return dict(J=J,theta=np.rad2deg(th),rows=rows,summary=[J,np.rad2deg(th),rows[0]['sim']])
def configs(stage):
    nominal=-1.802291
    def cfg(name,l=30,v=nominal,**kw):
        return dict(gate=True,name=name,lc=l,mid=v,**kw)
    if stage=='pulse0': return [cfg('pilot',paths=[(1,300),(11,1800)])]
    paths=[(1,0),(1,100),(1,300),(1,1200),(11,300),(11,1200),(11,2400)]
    if stage=='pulse1':
        return [cfg(f'{l}_{v}',l,v,paths=paths) for l in [30,100] for v in [nominal,-1.788,-1.68,0]]+[
            cfg(f'check{l}_{h}',l,v,paths=[(1,300),(11,1200)],angles=['Q',90],fine=True,h=h,seed=889)
            for l in [30,100] for h,v in [(2.5,nominal),(2.,-1.80516)]]
    if stage=='pulse2':
        return [cfg(f'{l}_{v}_{s}_{t}',l,v,paths=[(t,300),(t,1200)],angles=['Q',90],fine=True,seed=1782,
                    smooth=s,bands=[10]) for t in (1,11) for s in (False,True)
                for l,v in [(30,nominal),(100,nominal),(30,0),(30,-1.68)]]
    raise ValueError(stage)


