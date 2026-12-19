import numpy as np, time, contextlib, io
with contextlib.redirect_stdout(io.StringIO()):
    from pathangle import total, th
for l,L,lo,hi in ((30,1200,64,76),(30,10000,66,74),(100,1200,68,82),(100,10000,68,78)):
    ax=total(np.pi/2,l,L); d=np.linspace(lo,hi,7); v=[total(np.radians(x),l,L)/ax for x in d]
    j=int(np.argmin(v)); print(f"lc={l} L={L}: best {d[j]:.1f} deg ratio {v[j]:.3f}; at Q {total(th,l,L)/ax:.3f}",flush=True)
