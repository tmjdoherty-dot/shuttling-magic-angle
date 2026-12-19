"""Why noise-power reductions do not reach pi gates: finite-path vs stripe (L->inf) contributions.
Quasistatic Gaussian disorder, straight constant-speed path of length L. Z (splitting) and M (mixing) kernels."""
import numpy as np, time
from pulses import kernels
t0=time.time()
J,x,y,Z,M,th=kernels(dict(mid=-1.802291))
print("J %.3f ueV  theta %.3f  %.1fs"%(J,np.degrees(th),time.time()-t0))
def cols(t,l,q):
    k,w=np.polynomial.hermite_e.hermegauss(48); w/=np.sqrt(2*np.pi)
    a,b=np.meshgrid(q,k,indexing='ij')
    ex=np.exp(1j*np.outer(((a*np.cos(t)-b*np.sin(t))/l).ravel(),x))
    ey=np.exp(1j*np.outer(((a*np.sin(t)+b*np.cos(t))/l).ravel(),y))
    F=lambda W:((ex@W)*ey).sum(1).reshape(a.shape)
    return [(abs(F(W))**2)@w*np.exp(-q*q/2)/np.sqrt(2*np.pi) for W in (Z,M)]  # density in q (dimensionless)
out={}
for l in (30,100):
    for name,t in (("Q",th),("ax",np.pi/2)):
        g0=cols(t,l,np.array([0.]))
        rows=[]
        for L in (300,1200,1e4,1e5,1e6,1e7):
            s=L/l
            # integrate sinc^2(q s/2) g(q) with q-grid resolving 1/s, out to |q|<8
            q=np.concatenate([np.linspace(0,min(8,60/s),4001),np.linspace(min(8,60/s),8,1500)[1:]])
            g=cols(t,l,q)
            f=np.sinc(q*s/2/np.pi)**2
            full=[2*np.trapezoid(gi*f,q) for gi in g]
            stripe=[gi[0]*2*np.pi/s for gi in g0]
            rows.append((L,full,stripe))
        out[(l,name)]=rows
for l in (30,100):
    print(f"--- lc={l} nm: L | Q/axial full (Z, M, Z+M) | stripe-only asymptote Q/axial | stripe share of full at Q")
    for (L,fq,sq),(_,fa,sa) in zip(out[(l,'Q')],out[(l,'ax')]):
        print(f"{L:9.0f}  {fq[0]/fa[0]:8.3g} {fq[1]/fa[1]:8.3g} {sum(fq)/sum(fa):8.3g} | {sum(sq)/sum(sa):8.3g} | {sum(sq)/sum(fq):8.3g}")
print("%.0fs"%(time.time()-t0))
