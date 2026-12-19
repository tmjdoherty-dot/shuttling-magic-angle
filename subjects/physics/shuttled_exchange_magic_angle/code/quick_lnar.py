import numpy as np, time, sys
from dqd import solve, lambda_nar, magic_angle, BASE
t0=time.time(); r=solve(BASE); th=np.radians(np.arange(60,90.01,0.25))
print("theta*", magic_angle(r["Q"]))
for kind in ("gauss","ou"):
    for lc in (10,30,100,300):
        L=lambda_nar(r,th,lc,kind); i=np.argmin(L)
        print(f"{kind:5} lc={lc:4} min at {np.degrees(th[i]):6.2f}  lnar_min={L[i]:.3e}  lnar(90)={L[-1]:.3e}  lnar(60)={L[0]:.3e}")
print(time.time()-t0,"s")
