"""Worker: one config -> J, Q, theta*, lambda_nar(theta) for several disorder spectra."""
import numpy as np, time
from dqd import solve, SV, Wk_line, magic_angle, BASE

SPECTRA = [("gauss", 10.0), ("gauss", 30.0), ("gauss", 300.0), ("ou", 30.0), ("ou", 300.0)]


def lnar_all(res, thetas, nk=600):
    W, x, y = res["W"], res["x"], res["y"]
    h = x[1] - x[0]
    k = np.linspace(0, np.pi / h, nk)
    P = 4
    Wf = np.abs(np.fft.fft2(W, s=(P * len(x), P * len(y))) * h * h) ** 2
    kx = 2 * np.pi * np.fft.fftfreq(P * len(x), d=h)
    ky = 2 * np.pi * np.fft.fftfreq(P * len(y), d=h)
    KK = np.hypot(*np.meshgrid(kx, ky, indexing="ij"))
    dk2 = (kx[1] - kx[0]) * (ky[1] - ky[0]) / (2 * np.pi) ** 2
    den = {s: np.sum(SV(KK, s[1], s[0]) * Wf) * dk2 for s in SPECTRA}
    out = {f"{s[0]}_{s[1]:g}": [] for s in SPECTRA}
    for th in thetas:
        w2 = np.abs(Wk_line(W, x, y, h, th, k)) ** 2
        for s in SPECTRA:
            out[f"{s[0]}_{s[1]:g}"].append(float(2 * np.trapezoid(SV(k, s[1], s[0]) * w2, k) / (2 * np.pi) / den[s]))
    return out


def run(cfg):
    t0 = time.time()
    p = dict(BASE); p.update(cfg["p"])
    r = solve(p)
    ts = magic_angle(r["Q"])
    out = dict(name=cfg["name"], group=cfg["group"], p=p, J_ueV=float(r["J"] * 1e3),
               Q={k: float(v) for k, v in r["Q"].items()}, theta_star=None if np.isnan(ts) else float(ts),
               intW=float(r["intW"]), grid=[len(r["x"]), len(r["y"])])
    if cfg.get("lnar", True):
        c = ts if not np.isnan(ts) else 85.0
        coarse = np.arange(0, 90.01, 3.0)
        fine = np.clip(np.arange(c - 4, c + 4.001, 0.05), 0, 90)
        th = np.unique(np.concatenate([coarse, fine]))
        out["theta"] = th.tolist()
        out["lnar"] = lnar_all(r, np.radians(th))
        mins = {}
        for key, L in out["lnar"].items():
            L = np.array(L); i = int(np.argmin(L))
            mins[key] = dict(theta_min=float(th[i]), lnar_min=float(L[i]), lnar_90=float(L[-1]),
                             depth=float(L[i] / L[-1]))
        out["mins"] = mins
    if cfg.get("save_W"):
        out["W"] = r["W"].tolist(); out["x"] = r["x"].tolist(); out["y"] = r["y"].tolist()
    out["secs"] = time.time() - t0
    return out


def configs():
    C = []
    add = lambda g, n, p, **kw: C.append(dict(group=g, name=n, p=p, **kw))
    for n in (16, 24, 32, 40, 48):
        add("conv", f"norb{n}", dict(norb=n), lnar=(n in (24, 48)))
    for h in (1.5, 1.0):
        add("conv", f"h{h}", dict(norb=32, h=h))
    add("conv", "bigbox", dict(norb=32, Lx=2 * 8 * 13.1, Ly=2 * (35 + 8 * 13.1)), lnar=False)
    d = 2e-5
    for ax in ("xx", "yy"):
        for s in (+1, -1):
            add("hf", f"hf_{ax}_{'p' if s > 0 else 'm'}", {"norb": 32, f"extra_{ax}": s * d}, lnar=False)
    add("hf", "hf_0", dict(norb=32), lnar=False, save_W=True)
    for a in (22, 25, 28, 31, 34, 37, 40, 44):
        add("a", f"a{a}", dict(norb=32, a=float(a)))
    for w in (1.6, 2.0, 3.0, 4.0):
        add("aniso", f"hwx{w}", dict(norb=32, a=30.0, hwx=w))
    for e in (6.0, 8.0, 11.7, 16.0, 24.0, 40.0, 100.0):
        add("epsr", f"epsr{e}", dict(norb=32, a=30.0, epsr=e))
    for z in (1.0, 6.0, 10.0):
        add("z0", f"z0_{z}", dict(norb=32, a=30.0, z0=z))
    for x4 in (0.2, 0.5, 1.0, 2.0):
        add("x4", f"x4_{x4}", dict(norb=32, a=30.0, x4=x4))
    for b in (1e-4, 3e-4, 1e-3, 3e-3):
        add("bias", f"bias{b}", dict(norb=32, a=30.0, bias=b))
    return C
