"""Frozen orbital Galerkin subspace. Re-diagonalize both CI sectors for each perturbation."""
import dqd, numpy as np, time, math
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
from scipy.optimize import root

def layout(p):
    x,y=dqd.grid(p)
    X,Y=np.meshgrid(x,y,indexing='ij')
    u=X/np.sqrt(2*dqd.HB2M_E/p['meff']/p['hwx'])
    shapes=[u**4,u**6/(1+(u/4.5)**12)]
    if 'depth' in p:
        from metal import metal
        return metal(p,x,y)
    return dqd.potential(X,Y,p),shapes,{}

class Device:
    def __init__(self,cfg):
        p={**dqd.BASE,'a':30,'x4':.035,**cfg}
        x,y=dqd.grid(p)
        n=p['norb']
        V,S,self.info=layout(p)
        old=dqd.potential
        dqd.potential=lambda *args:V
        try: e,P,X,Y=dqd.single_particle(p,x,y,n)
        finally: dqd.potential=old
        self.x,self.y,self.X,self.Y,self.h=x,y,X,Y,p['h']
        self.P=P.reshape(n,-1)*self.h
        T=dqd.coulomb_tensor(P,x,y,p)
        G=T.transpose(0,2,1,3).reshape(n*n,n*n)
        del T
        G[np.diag_indices_from(G)]+=(e[:,None]+e).ravel()
        self.blocks=[]
        for sign in [1,-1]:
            i,j=np.triu_indices(n,int(sign<0))
            b=np.arange(len(i))
            a=np.where(i==j,.5,2**(-.5))
            B=coo_matrix((np.r_[a,sign*a],(np.r_[i*n+j,j*n+i],np.r_[b,b])),shape=(n*n,len(b))).tocsr()
            proj=lambda H:(B.T@(B.T@H).T)
            self.blocks.append([B,proj(G),[],np.random.default_rng(42).normal(size=len(b))])
        del G
        for s in S: self.add(s)
    def add(self,s):
        A=(self.P*s.ravel())@self.P.T
        H=np.kron(A,np.eye(len(A)))+np.kron(np.eye(len(A)),A)
        for B,G,R,v in self.blocks: R.append(B.T@(B.T@H).T)
    def solve(self,c,save=False):
        E=[]; D=[]
        for block in self.blocks:
            B,G,R,v=block
            H=G.copy()
            for a,r in zip(c,R):
                if a: H+=a*r
            e,w=eigsh(H,k=1,which='SA',v0=v,tol=3e-14)
            if save: block[3]=w[:,0]
            A=(B@w[:,0]).reshape(len(self.P),-1)
            D.append(2*A@A.T)
            E.append(e[0])
        W=(((D[1]-D[0])@self.P)*self.P).sum(0).reshape(self.X.shape)
        return (E[1]-E[0])*1000,W
    def measure(self,c,detail=False):
        J,W=self.solve(c)
        x,y=self.X,self.Y
        xx,yy=[(W*t*t).sum()/2 for t in (x,y)]
        r=dict(J=J,c=list(c),Q=[xx,yy],mass=W.sum())
        if xx*yy>=0: return r
        t=np.arctan(np.sqrt(-yy/xx))
        z=-x*np.sin(t)+y*np.cos(t)
        r.update(theta=np.rad2deg(t),m=[(W*z**i).sum()/math.factorial(i) for i in [2,4,6,8,10]])
        if detail:
            k=np.linspace(0,1,1001)
            for deg in [90,r['theta']]:
                A=dqd.Wk_line(W,self.x,self.y,1,np.deg2rad(deg),k)
                v=[np.trapezoid(abs(A)**2*np.exp(-.5*(k*l)**2),k) for l in [10,30,60,100]]
                if deg==90: r['ax']=v
                else: r['ratio']=(np.array(v)/r['ax']).tolist()
        return r

def tune(p):
    d=Device(p)
    trace=[]
    def ev(c):
        r=d.measure(c)
        trace.append(r)
        return np.array(r['m'][1:3])
    base=d.measure([0,0],True)
    if 'm' not in base: return dict(base=base,info=d.info)
    controls=[d.measure([a,b]) for a,b in [(-.005,0),(.005,0),(0,-.001),(0,.001)]]
    if p.get('scan'): return dict(base=base,info=d.info,controls=controls)
    def step(v):
        return ev([v[0]*.01,v[1]*.002])
    def jac(v):
        return np.stack([(step(v+e)-step(v-e))/.02 for e in .01*np.eye(2)],axis=1)
    def newton(v,both):
        for i in range(7):
            r=step(v)
            if max(abs(r[:both]))<1e-8: break
            v[:both]-=np.linalg.solve(jac(v)[:both,:both],r[:both])
            if abs(v).max()>9: return None
        return d.measure(v*[.01,.002],True)
    double=newton(np.zeros(2),1)
    triple=newton(np.zeros(2),2)
    extra=[]
    if triple:
        a,b=triple['c']
        for sign in [-1,1]:
            extra.append(newton(np.array([a/.01,b/.002+sign*.25]),1))
    return dict(info=d.info,base=base,controls=controls,double=double,triple=triple,brackets=extra,trace=trace)

def configs(stage):
    if stage=='servo':
        import servo
        return servo.configs()
    if stage in ('nodes','nodes2'):
        import json,os
        with open(os.path.join(os.path.dirname(__file__),'../data/data_third2.jsonl')) as f:
            return [dict(**r['cfg'],stable=stage=='nodes2',nodes=r['triple']) for r in map(json.loads,f) if r['cfg']['norb']>=60 and r['cfg']['h']==2]
    if stage=='thirdpilot': return [dict(name='base',norb=40)]
    if stage=='third2':
        return [dict(name=f'n{n}_{h}_{a}',norb=n,h=h,x4=a) for n,h in [(40,2),(48,2),(52,2),(60,2),(64,2),(72,2),(60,1.5),(72,1.5)] for a in [.035,.025]]
    if stage.startswith('metal'):
        from metal import configs
    elif stage.startswith('pulse'):
        from pulses import configs
    elif stage.startswith('lock'):
        from tracking import configs
    else: raise ValueError(stage)
    return configs(stage)
def run(p):
    start=time.time()
    if 'servo' in p:
        from servo import simulate
        r=simulate(p)
    elif 'nodes' in p:
        from nodes import evaluate
        r=evaluate(p)
    elif 'gate' in p:
        from pulses import simulate
        r=simulate(p)
    elif 'lock' in p:
        from tracking import simulate
        r=simulate(p)
    else: r=tune(p)
    return dict(name=p['name'],cfg=p,secs=time.time()-start,**r)



