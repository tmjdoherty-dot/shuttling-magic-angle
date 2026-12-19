"""Frozen applied tile voltages, changing depth, gap or transverse gain."""
from nextpass import Device
import numpy as np,dqd
from scipy.optimize import minimize_scalar,brentq

def probe(d,p,t,l,m=3):
    # Reconstruct harmonic of linearly interpolated tile grid in a uniform half-space
    k=np.sqrt(5)/l
    a,b=-k*np.sin(t),k*np.cos(t)
    w=p['pitch']
    K=2*np.pi*np.arange(-m,m+1)/w
    u,v=a+K,b+K
    f=lambda q:np.sinc(q*w/(2*np.pi))*np.sinc(q*p.get('actualgap',p['gap'])/(2*np.pi))
    A=np.outer(f(u),f(v))*np.exp(-p.get('actual',p['depth'])*np.hypot(u[:,None],v))
    return (np.exp(1j*np.outer(d.x,u))@A@np.exp(1j*np.outer(v,d.y))).real

def simulate(p):
    d=Device(p)
    base=d.measure([0,0],True)
    J,W=d.solve([0,0])
    t=np.deg2rad(base['theta'])
    rows=[]
    for l in [30,100]:
        k=np.linspace(0,10/l,201)
        w=np.exp(-.5*(k*l)**2)
        def power(t):
            return np.trapezoid(w*abs(dqd.Wk_line(W,d.x,d.y,1,t,k))**2,k)/base['ax'][[10,30,60,100].index(l)]
        opt=minimize_scalar(power,bounds=(t-.06,t+.06),method='bounded',options={'xatol':1e-12})
        k0=np.sqrt(5)/l
        ideal=lambda v:np.sum(W*np.cos(k0*(-d.X*np.sin(v)+d.Y*np.cos(v))))
        signal=lambda v:(W*probe(d,p,v,l)).sum()*.005*241798924.2 # kHz, half swing for 5 uV
        solve=lambda f:brentq(f,t-.09,t+.09)
        a,b=solve(ideal),solve(signal)
        der=(signal(b+.001)-signal(b-.001))/.002*np.pi/180
        row=dict(l=l,angles=np.rad2deg([t,opt.x,a,b]).tolist(),power=[power(v) for v in (t,opt.x,a,b,np.deg2rad(p['fixed']))],
                 kHz_deg=der,aliascheck=(W*(probe(d,p,b,l,5)-probe(d,p,b,l))).sum()*.005*241798924.2/der)
        # actual nonlinear finite central difference at predicted lock
        if p.get('fd'):
            d.add(probe(d,p,b,l))
            row['fd_deg']=[]
            for amp in [.005,.0025]:
                vals=[d.solve([0,0,v])[0] for v in [amp,-amp]]
                row['fd_deg'].append((vals[0]-vals[1])/2*241798.9242*(.005/amp)/der)
            for block in d.blocks: block[2].pop()
        # sample signed signal around root for closed-loop interpolation
        row['coeff']=np.polynomial.polynomial.polyfit(np.arange(-4,5),[signal(b+np.deg2rad(j)) for j in range(-4,5)],4).tolist()
        rows.append(row)
    return dict(base=base,rows=rows,summary=[J,base['theta'],rows[0]['angles']])

def configs(stage):
    import json,os
    with open(os.path.join(os.path.dirname(__file__),'../data/data_metal1.jsonl')) as f:
        R={r['name']:r['triple'] for r in map(json.loads,f)}
    def cfg(w,z,label,**kw):
        nom=R[f'm{w}_{z}_60']
        return dict(name=f'{w}_{z}_{label}',lock=True,norb=60,pitch=w,depth=z,gap=3,setpoint=nom['c'],fixed=nom['theta'],**kw)
    if stage=='lock0': return [cfg(15,12,'0',fd=True)]
    if stage=='lock1':
        return [cfg(w,z,f'g{g}',scale=g,fd=(g in [.9,1,1.1])) for w,z in [(15,12),(20,20)] for g in [.9,.925,.95,.975,1,1.025,1.05,1.075,1.1]]+[
            cfg(w,z,key+str(j),**{key:v+j}) for w,z in [(15,12),(20,20)] for key,v in [('actual',z),('actualgap',3)] for j in [-1,1]]
    raise ValueError(stage)

