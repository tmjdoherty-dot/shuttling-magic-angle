import json, sys, numpy as np
R = {json.loads(l)["name"]: json.loads(l) for l in open(sys.argv[1])}
d = 2e-5
r0 = R["hf_0"]
for ax in ("xx", "yy"):
    fd = (R[f"hf_{ax}_p"]["J_ueV"] - R[f"hf_{ax}_m"]["J_ueV"]) * 1e-3 / (2 * d)
    print(f"HF check Q_{ax}: finite-diff {fd:.5g}  density {r0['Q'][ax]:.5g}  ratio {fd/r0['Q'][ax]:.4f}")
print(f"{'name':12} {'J_ueV':>9} {'Qxx':>10} {'Qyy':>9} {'th*':>6} | theta_min (depth=lnar_min/lnar_90) for g10 g30 g300 ou30 ou300")
for n, r in R.items():
    if "mins" not in r: continue
    m = r["mins"]
    s = "  ".join(f"{m[k]['theta_min']:6.2f}({m[k]['depth']:.0e})" for k in ("gauss_10","gauss_30","gauss_300","ou_30","ou_300"))
    ts = r['theta_star'] if r['theta_star'] else float('nan')
    print(f"{n:12} {r['J_ueV']:9.4g} {r['Q']['xx']:10.3e} {r['Q']['yy']:9.3e} {ts:6.2f} | {s}")
