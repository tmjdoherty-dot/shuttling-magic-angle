from report import load,np
def crossover():
    for k,r in sorted(load("sweep2").items()):
        if not k.endswith("thstar"): continue
        for s in ("gauss","ou"):
            F=np.array(r['F_'+s])
            x=np.array(r['kpar'])
            C=np.trapezoid(F,x)/np.pi
            lam=F[0]/C
            B=2*np.trapezoid((F[1:]-F[0])/x[1:]**2,x[1:])/np.pi/C-2*F[0]/np.pi/C/x[-1]
            print(k,s,'lambda nm, B nm2, crossover mm, R10um, fit',lam,B,B/lam/1e6,r['Rqs_'+s][45],lam/1e4+B/1e8)
def calibration():
    for key,r in sorted(load("gate").items()):
        if 'gate' in r['p'] or r['p']['norb']!=44:continue
        s,c=np.sin(np.deg2rad(r['roots'][0])),np.cos(np.deg2rad(r['roots'][0]))
        x,y,z=r['Q'].values()
        dq=abs(2*((x-y)*s*c-z*(c*c-s*s)))
        f=np.linalg.norm([s*s+s*c,c*c+s*c,-2*s*c] if r['p']['ratio']!=1 else [s*s,c*c])
        # independent errors per J reading, target angle uncertainty 0.1 degree
        sigma=np.deg2rad(.1)*dq*2e-5*np.sqrt(2)/f
        print(key,"sigma J neV, frequency Hz",sigma*1e6,sigma*2.417989e11)
def pitch():
    from scipy.interpolate import CubicSpline
    for u in (.7,1.,1.3):
        R=sorted([r for r in load("tuned").values() if r['p'].get('ratio')==u],key=lambda r:r['p']['a'])
        t=[r['p']['a'] for r in R]
        vals=[r['q']/r['J'] for r in R]
        print(u, np.round(vals,5),CubicSpline(t,vals).roots(extrapolate=False))
def mid(stage):
    for k,r in sorted(load(stage).items()):
        if r['J']==None: print(k,'excluded');continue
        m=r['M']
        print(k,*(f"{v:.5g}" for v in [r['J'],r['Z']['theta'] or 0,m['dip'][1]*np.sign(m['mixed']),m['cubic']*np.sign(m['mixed']),abs(m['mixed']),*[sum(r['spec'][s]['atZ'])/sum(r['spec'][s]['at90']) for s in ('30','300')]]))
if __name__=='__main__': crossover();calibration();pitch();mid('tri2')



def final():
    R=load('tri4')
    for k,r in sorted(R.items()):
        m=r['M']
        t=np.deg2rad(r['Z']['theta'])
        d=m['dip'][1]*np.sign(m['mixed'])
        third=(m['cubic']*np.cos(t)**2+3*m['mixed']*np.sin(t)**2)*np.sign(m['mixed'])
        print(k,*(f"{v:.6g}" for v in [r['Z']['theta'],d,third,*[sum(r['spec'][s]['atQ'])/sum(r['spec'][s]['at90']) for s in ('30','100','300')]]))
    for l in ['30','100','300']:
        best=min((r['spec'][l]['atQ'][1],k) for k,r in R.items() if k.startswith('c'))
        print(l,best)
    for k,r in sorted(load('pitch').items()):
        print(k,round(r['p']['theta'],3),round(r['roots'][0],3),r['q']/r['J'])
if __name__=='__main__':final()
