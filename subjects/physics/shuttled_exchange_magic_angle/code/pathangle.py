"""Best shuttle angle for a finite path (quasistatic Gaussian disorder, Z+M equal weight)."""
import numpy as np, time
from crossover import cols, th, out as _o   # reuses kernels (cheap) -- crossover prints its table again
def total(t,l,L):
    s=L/l
    q=np.concatenate([np.linspace(0,min(8,60/s),2001),np.linspace(min(8,60/s),8,800)[1:]])
    g=cols(t,l,q); f=np.sinc(q*s/2/np.pi)**2
    return sum(2*np.trapezoid(gi*f,q) for gi in g)
t0=time.time()
if __name__=='__main__':
 for l in (30,100):
     for L in (1200,10000):
         ax=total(np.pi/2,l,L)
         degs=np.arange(0,90.1,7.5)
         v=np.array([total(np.radians(d),l,L) for d in degs])/ax
         i=int(np.argmin(v))
         # refine
         fine=np.linspace(degs[max(i-1,0)],degs[min(i+1,len(degs)-1)],9)
         vf=np.array([total(np.radians(d),l,L) for d in fine])/ax
         j=int(np.argmin(vf))
         print(f"lc={l} L={L}: coarse {dict(zip(degs.round(1),v.round(3)))}")
         print(f"   best {fine[j]:.2f} deg ratio {vf[j]:.3f} ; at Q {np.degrees(th):.2f} ratio {total(th,l,L)/ax:.3f}   {time.time()-t0:.0f}s",flush=True)
