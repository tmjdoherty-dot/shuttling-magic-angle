"""Sweep 2 worker: (A) random-kernel controls, (B) non-interacting limit, (C) finite-L and 1/f noise ratios."""
import numpy as np, time
from dqd import solve, SV, Wk_line, magic_angle, BASE
from sweep import lnar_all, SPECTRA


# ---------- (C) projected spectrum F(k_par) and noise ratios ----------
def F_par(W, x, y, theta, kpar, lc, kind, nperp=801):
    h = x[1] - x[0]
    kmax = np.pi / h
    kp = np.linspace(-kmax, kmax, nperp)
    c, s = np.cos(theta), np.sin(theta)
    ex_perp = np.exp(1j * np.outer(kp * s, x))            # e^{+i k_perp sin th x}
    ey_perp = np.exp(-1j * np.outer(kp * c, y))           # e^{-i k_perp cos th y}
    out = np.empty(len(kpar))
    for i, q in enumerate(kpar):
        A = ex_perp * np.exp(-1j * q * c * x)[None, :]
        B = ey_perp * np.exp(-1j * q * s * y)[None, :]
        w2 = np.abs(((A @ W) * B).sum(1) * h * h) ** 2
        out[i] = np.trapezoid(SV(np.hypot(q, kp), lc, kind) * w2, kp) / (2 * np.pi)
    return out


def ratio_qs(kpar, F, Ls):
    """quasistatic R(L) = int dk/2pi F sinc^2(kL/2) / int dk/2pi F (F even in k)."""
    lk = np.log(kpar[1:])
    lF = np.log(np.maximum(F[1:], 1e-300))
    C0 = 2 * np.trapezoid(F, kpar) / (2 * np.pi)
    out = []
    for L in Ls:
        dk = min(2 * np.pi / (40 * L), kpar[1])
        kk = np.arange(0, kpar[-1], dk)
        Fi = np.interp(np.log(np.maximum(kk, kpar[1])), lk, lF)
        Fi = np.where(kk < kpar[1], F[0] + (F[1] - F[0]) * (kk / kpar[1]) ** 2, np.exp(Fi))
        out.append(2 * np.trapezoid(Fi * np.sinc(kk * L / 2 / np.pi) ** 2, kk) / (2 * np.pi) / C0)
    return np.array(out)


def G_1f(Om, T, wir, wuv, n=300000):
    w = np.geomspace(wir, wuv, n)
    sw = 1 / w
    out = []
    for O in np.atleast_1d(Om):
        g = sw * (np.sinc((w - O) * T / 2 / np.pi) ** 2 + np.sinc((w + O) * T / 2 / np.pi) ** 2)
        out.append(np.trapezoid(g, w))
    return np.array(out)


_GCACHE = {}


def ratio_1f(kpar, F, vs, T, wir, wuv):
    key = (T, wir, wuv)
    if key not in _GCACHE:
        Om = np.geomspace(1.0, 1e13, 700)
        _GCACHE[key] = (G_1f([0.0], T, wir, wuv)[0], np.log(Om), np.log(G_1f(Om, T, wir, wuv)))
    G0, lOm, lG = _GCACHE[key]
    C0 = 2 * np.trapezoid(F, kpar)
    out = []
    for v in vs:
        Om = np.maximum(v * kpar, 1.0)
        G = np.exp(np.interp(np.log(Om), lOm, lG))
        out.append(2 * np.trapezoid(F * G, kpar) / (C0 * G0))
    return np.array(out)


def run_C(cfg):
    t0 = time.time()
    p = dict(BASE); p.update(cfg["p"])
    r = solve(p)
    ts = magic_angle(r["Q"])
    th = ts if cfg["theta"] == "star" else float(cfg["theta"])
    h = r["x"][1] - r["x"][0]
    kpar = np.concatenate([[0.0], np.geomspace(1e-6, np.pi / h, 360)])
    Ls = np.geomspace(10, 1e5, 61)                     # nm
    T = 414e-9                                         # s, gate time as in arXiv:2612.28659
    vs = np.geomspace(0.01, 100, 41)                   # nm/ns
    out = dict(name=cfg["name"], p=p, J_ueV=float(r["J"] * 1e3), theta_star=float(ts), theta=float(th),
               L=Ls.tolist(), v_nm_ns=vs.tolist(), T=T)
    for kind, lc in (("gauss", 30.0), ("ou", 30.0)):
        F = F_par(r["W"], r["x"], r["y"], np.radians(th), kpar, lc, kind)
        out[f"F_{kind}"] = F.tolist()
        out[f"Rqs_{kind}"] = ratio_qs(kpar, F, Ls).tolist()
        # 1/f: v in nm/ns -> Omega = v k (rad/s) with k in 1/nm, v*1e9 nm/s
        out[f"R1f_{kind}"] = ratio_1f(kpar, F, vs * 1e9, T, 2 * np.pi * 1.0, 2 * np.pi * 1e10).tolist()
    out["kpar"] = kpar.tolist()
    out["secs"] = time.time() - t0
    return out


# ---------- (A) random-kernel controls ----------
def run_A(cfg):
    t0 = time.time()
    p = dict(BASE); p.update(dict(norb=32))
    r = solve(p)
    x, y, W0 = r["x"], r["y"], r["W"]
    h = x[1] - x[0]
    X, Y = np.meshgrid(x, y, indexing="ij")
    # envelope: |W0| smoothed support (sum of two Gaussians at the dots, width ~1.5 l)
    env = np.exp(-(X ** 2 + (Y - p["a"]) ** 2) / (2 * 20.0 ** 2)) + np.exp(-(X ** 2 + (Y + p["a"]) ** 2) / (2 * 20.0 ** 2))
    res = []
    for seed in cfg["seeds"]:
        rng = np.random.default_rng(seed)
        f = rng.standard_normal(W0.shape)
        kx = np.fft.fftfreq(len(x), d=h) * 2 * np.pi
        ky = np.fft.fftfreq(len(y), d=h) * 2 * np.pi
        KX, KY = np.meshgrid(kx, ky, indexing="ij")
        f = np.real(np.fft.ifft2(np.fft.fft2(f) * np.exp(-0.5 * (KX ** 2 + KY ** 2) * 8.0 ** 2)))
        f = 0.25 * (f + f[::-1, :] + f[:, ::-1] + f[::-1, ::-1])   # mirror symmetric in x and y
        Wr = env * f
        Wr = Wr - env * Wr.sum() / env.sum()                         # integral zero
        if cfg["mode"] == "random":
            Wt = Wr
        else:  # physical kernel + random admixture of relative rms amplitude eps
            Wt = W0 + cfg["eps"] * Wr * np.sqrt((W0 ** 2).sum() / (Wr ** 2).sum())
        Q = {"xx": 0.5 * np.sum(X ** 2 * Wt) * h * h, "yy": 0.5 * np.sum(Y ** 2 * Wt) * h * h}
        ts = magic_angle(Q)
        item = dict(seed=seed, Q=Q, theta_star=None if np.isnan(ts) else float(ts))
        if not np.isnan(ts):
            th = np.unique(np.clip(np.concatenate([np.arange(0, 90.01, 3.0), np.arange(ts - 6, ts + 6.001, 0.05)]), 0, 90))
            L = lnar_all(dict(W=Wt, x=x, y=y), np.radians(th))
            item["mins"] = {k: dict(theta_min=float(th[int(np.argmin(v))]), depth=float(min(v) / v[-1]),
                                    depth_vs_max=float(min(v) / max(v))) for k, v in L.items()}
        res.append(item)
    return dict(name=cfg["name"], mode=cfg["mode"], eps=cfg.get("eps"), items=res, secs=time.time() - t0)


def run(cfg):
    if cfg["kind"] == "C":
        return run_C(cfg)
    if cfg["kind"] == "A":
        return run_A(cfg)
    from sweep import run as run1
    return run1(cfg)


def configs():
    C = []
    for e in (300.0, 1000.0, 1e6):
        C.append(dict(kind="B", group="epsr", name=f"epsr{e:g}", p=dict(norb=32, a=30.0, epsr=e)))
    for i in range(6):
        C.append(dict(kind="A", name=f"rand{i}", mode="random", seeds=list(range(10 * i, 10 * i + 10))))
    for eps in (0.03, 0.1, 0.3):
        C.append(dict(kind="A", name=f"mix{eps}", mode="mix", eps=eps, seeds=list(range(100, 110))))
    for a in (25.0, 35.0):
        for th in ("star", 0, 45, 60, 85, 90):
            C.append(dict(kind="C", name=f"C_a{a:g}_th{th}", p=dict(norb=32, a=a), theta=th))
    return C
