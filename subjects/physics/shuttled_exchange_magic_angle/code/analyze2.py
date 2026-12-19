import json, sys, numpy as np
R = [json.loads(l) for l in open(sys.argv[1])]
by = {r["name"]: r for r in R}

print("== (B) weak-interaction limit ==")
for n in ("epsr300", "epsr1000", "epsr1e+06"):
    r = by.get(n)
    if r:
        print(f"{n:10} J={r['J_ueV']:.4g} ueV Qxx={r['Q']['xx']:.3e} Qyy={r['Q']['yy']:.3e} th*={r['theta_star']}",
              {k: (round(v['theta_min'], 2), f"{v['depth']:.0e}") for k, v in r.get('mins', {}).items()})

print("\n== (A) kernel controls: |theta_min - theta*| and depth (min/lnar_90) per spectrum ==")
for r in R:
    if r.get("mode") is None: continue
    its = [i for i in r["items"] if i.get("mins")]
    nomagic = sum(1 for i in r["items"] if not i.get("mins"))
    for key in ("gauss_10", "gauss_30", "gauss_300", "ou_30"):
        off = [abs(i["mins"][key]["theta_min"] - i["theta_star"]) for i in its]
        dep = [i["mins"][key]["depth"] for i in its]
        dmx = [i["mins"][key]["depth_vs_max"] for i in its]
        if its:
            print(f"{r['name']:8} {key:9} n={len(its)} (no magic {nomagic})  offset med {np.median(off):.2f} max {max(off):.2f} deg"
                  f"  depth med {np.median(dep):.1e} (vs max {np.median(dmx):.1e})")

print("\n== (C) noise ratio R vs distance ==")
def cross(L, R, lev):
    L, R = np.array(L), np.array(R)
    i = np.where(R <= lev)[0]
    if not len(i): return float("nan")
    j = i[0]
    if j == 0: return L[0]
    return float(np.exp(np.interp(np.log(lev), [np.log(R[j]), np.log(R[j - 1])], [np.log(L[j]), np.log(L[j - 1])])))
for a in ("25", "35"):
    print(f"-- a = {a} nm --")
    for th in ("star", "0", "45", "60", "85", "90"):
        r = by.get(f"C_a{a}_th{th}")
        if not r: continue
        L = np.array(r["L"]); T = r["T"]; Lv = np.array(r["v_nm_ns"]) * T * 1e9
        s = f"th={r['theta']:6.2f} J={r['J_ueV']:.3g}ueV"
        for kind in ("gauss", "ou"):
            Rq = np.array(r[f"Rqs_{kind}"]); R1 = np.array(r[f"R1f_{kind}"])
            # local slope of log R vs log L at L = 1, 10 um (quasistatic)
            sl = np.gradient(np.log(Rq), np.log(L))
            s += (f" | {kind}: qs L(0.1)={cross(L,Rq,0.1):.3g} L(0.01)={cross(L,Rq,0.01):.3g} nm"
                  f" slope@1um={np.interp(1e3,L,sl):.2f} @10um={np.interp(1e4,L,sl):.2f}"
                  f"  1/f L(0.1)={cross(Lv,R1,0.1):.3g} L(0.01)={cross(Lv,R1,0.01):.3g} nm minR1f={R1.min():.2e}")
        print(s)
