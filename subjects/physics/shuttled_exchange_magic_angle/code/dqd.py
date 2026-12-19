"""Exact (CI) two-electron double quantum dot in 2D: exchange J, response kernel W = n_T - n_S,
kernel quadrupole, and motional-narrowing length lambda_nar(theta) for shuttling at angle theta.

Units: nm, meV. Interdot axis = y. theta = 0: motion along x (transversal), theta = 90 deg: along y.
Si-like parameters: m* = 0.19 m_e, eps_r = 11.7. Coulomb softened as 1/sqrt(r^2 + z0^2) (finite well width).
"""
import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as spl

HB2M_E = 38.0998  # hbar^2 / (2 m_e) in meV nm^2
KE = 1439.96      # e^2 / (4 pi eps0) in meV nm


def potential(X, Y, p):
    """Quartic double well along y, harmonic along x. Minima at y = +-a.
    Near each minimum: 0.5 m w_y^2 (y-+a)^2; barrier height = (hbar w_y) a^2 / (8 l_y^2)."""
    m = p["meff"]
    hb2m = 2 * HB2M_E / m          # hbar^2/m in meV nm^2
    kx = (p["hwx"] ** 2) / hb2m    # m w^2 = (hbar w)^2 m / hbar^2
    ky = (p["hwy"] ** 2) / hb2m
    a = p["a"]
    V = 0.5 * kx * X ** 2 + 0.5 * ky * (Y ** 2 - a ** 2) ** 2 / (4 * a ** 2)
    V = V + p.get("extra_xx", 0.0) * 0.5 * X ** 2 + p.get("extra_yy", 0.0) * 0.5 * Y ** 2
    if p.get("x4", 0.0):  # anharmonic transverse term, x4 in meV, scale = l_x: x4 * (x/l_x)^4
        lx = np.sqrt(2 * HB2M_E / m / p["hwx"])
        V = V + p["x4"] * (X / lx) ** 4
    if p.get("bias", 0.0):
        V = V + p["bias"] * Y
    return V


def grid(p):
    h = p["h"]
    ly = np.sqrt(2 * HB2M_E / p["meff"] / p["hwy"])
    lx = np.sqrt(2 * HB2M_E / p["meff"] / p["hwx"])
    Lx = p.get("Lx", 2 * 6 * lx)
    Ly = p.get("Ly", 2 * (p["a"] + 6 * ly))
    nx = int(round(Lx / h)) | 1
    ny = int(round(Ly / h)) | 1
    x = (np.arange(nx) - nx // 2) * h
    y = (np.arange(ny) - ny // 2) * h
    return x, y


def single_particle(p, x, y, norb):
    h = p["h"]
    X, Y = np.meshgrid(x, y, indexing="ij")
    V = potential(X, Y, p)
    t = HB2M_E / p["meff"] / h ** 2
    nx, ny = len(x), len(y)
    Dx = sp.diags([-np.ones(nx - 1), 2 * np.ones(nx), -np.ones(nx - 1)], [-1, 0, 1])
    Dy = sp.diags([-np.ones(ny - 1), 2 * np.ones(ny), -np.ones(ny - 1)], [-1, 0, 1])
    H = t * (sp.kron(Dx, sp.eye(ny)) + sp.kron(sp.eye(nx), Dy)) + sp.diags(V.ravel())
    e, v = spl.eigsh(H.tocsc(), k=norb, sigma=V.min() - 1.0, which="LM")
    o = np.argsort(e)
    e, v = e[o], v[:, o] / h  # normalise so sum |phi|^2 h^2 = 1
    return e, v.T.reshape(norb, nx, ny), X, Y


def coulomb_tensor(phi, x, y, p):
    """(ac|bd) = int int phi_a phi_c (r) v(r-r') phi_b phi_d (r')."""
    norb, nx, ny = phi.shape
    h = p["h"]
    C = KE / p["epsr"]
    z0 = p["z0"]
    Px, Py = 2 * nx, 2 * ny
    dx = (np.arange(Px) - Px * (np.arange(Px) >= Px // 2)) * h
    dy = (np.arange(Py) - Py * (np.arange(Py) >= Py // 2)) * h
    DX, DY = np.meshgrid(dx, dy, indexing="ij")
    vk = np.fft.rfft2(C / np.sqrt(DX ** 2 + DY ** 2 + z0 ** 2))
    iu, ju = np.triu_indices(norb)
    rho = (phi[iu] * phi[ju]).reshape(len(iu), -1)          # pair densities
    U = np.empty_like(rho)
    for n in range(len(iu)):
        r = rho[n].reshape(nx, ny)
        U[n] = np.fft.irfft2(np.fft.rfft2(r, s=(Px, Py)) * vk, s=(Px, Py))[:nx, :ny].ravel() * h * h
    G = (U @ rho.T) * h * h                                   # G[pair1, pair2]
    idx = np.zeros((norb, norb), int)
    idx[iu, ju] = np.arange(len(iu))
    idx[ju, iu] = np.arange(len(iu))
    T = G[idx[:, :, None, None], idx[None, None, :, :]]       # T[a,c,b,d] = (ac|bd)
    return T


def ci(e, T):
    """Two-electron CI in the product basis. Returns (E_S, C_S), (E_T, C_T); C is norb x norb coefficient
    matrix with Psi(r1,r2) = sum C_ab phi_a(r1) phi_b(r2)."""
    norb = len(e)
    # <ab|H|cd> = (e_a+e_b) d_ac d_bd + (ac|bd)
    H = np.einsum("acbd->abcd", T).reshape(norb ** 2, norb ** 2)
    H[np.diag_indices_from(H)] += (e[:, None] + e[None, :]).ravel()
    iu, ju = np.triu_indices(norb)
    S, A = [], []
    for a, b in zip(iu, ju):
        v = np.zeros((norb, norb))
        if a == b:
            v[a, a] = 1.0
            S.append(v.ravel())
        else:
            v[a, b] = v[b, a] = 1 / np.sqrt(2)
            S.append(v.ravel())
            w = np.zeros((norb, norb))
            w[a, b], w[b, a] = 1 / np.sqrt(2), -1 / np.sqrt(2)
            A.append(w.ravel())
    out = []
    for B in (np.array(S).T, np.array(A).T):
        Es, Vs = np.linalg.eigh(B.T @ H @ B)
        out.append((Es[0], (B @ Vs[:, 0]).reshape(norb, norb)))
    return out


def density(C, phi):
    D = C @ C.T
    return 2 * np.einsum("ab,axy,bxy->xy", D, phi, phi)


def solve(p):
    x, y = grid(p)
    e, phi, X, Y = single_particle(p, x, y, p["norb"])
    T = coulomb_tensor(phi, x, y, p)
    (ES, CS), (ET, CT) = ci(e, T)
    nS, nT = density(CS, phi), density(CT, phi)
    W = nT - nS
    h = p["h"]
    Q = {"xx": 0.5 * np.sum(X ** 2 * W) * h * h, "yy": 0.5 * np.sum(Y ** 2 * W) * h * h,
         "xy": 0.5 * np.sum(X * Y * W) * h * h}
    return dict(J=ET - ES, ES=ES, ET=ET, W=W, x=x, y=y, Q=Q, e=e, intW=np.sum(W) * h * h)


# ---------- narrowing length ----------
def SV(k, lc, kind):
    if kind == "ou":
        return 2 * np.pi * lc ** 2 / (1 + (lc * k) ** 2) ** 1.5
    if kind == "gauss":
        return 2 * np.pi * lc ** 2 * np.exp(-0.5 * (k * lc) ** 2)
    raise ValueError(kind)


def Wk_line(W, x, y, h, theta, k):
    """W~(k n_perp), n = (cos th, sin th), n_perp = (-sin th, cos th)."""
    ex = np.exp(1j * np.outer(k * np.sin(theta), x))     # e^{-i k (-sin th) x}
    ey = np.exp(-1j * np.outer(k * np.cos(theta), y))
    return ((ex @ W) * ey).sum(axis=1) * h * h


def lambda_nar(res, thetas, lc, kind, nk=800):
    W, x, y = res["W"], res["x"], res["y"]
    h = x[1] - x[0]
    kmax = np.pi / h
    k = np.linspace(0, kmax, nk)
    # denominator: int d^2k/(2pi)^2 S_V |W~|^2 via zero-padded FFT
    P = 4
    Wf = np.fft.fft2(W, s=(P * len(x), P * len(y))) * h * h
    kx = 2 * np.pi * np.fft.fftfreq(P * len(x), d=h)
    ky = 2 * np.pi * np.fft.fftfreq(P * len(y), d=h)
    KX, KY = np.meshgrid(kx, ky, indexing="ij")
    dk2 = (kx[1] - kx[0]) * (ky[1] - ky[0])
    den = np.sum(SV(np.hypot(KX, KY), lc, kind) * np.abs(Wf) ** 2) * dk2 / (2 * np.pi) ** 2
    out = []
    for th in thetas:
        w2 = np.abs(Wk_line(W, x, y, h, th, k)) ** 2
        num = 2 * np.trapezoid(SV(k, lc, kind) * w2, k) / (2 * np.pi)
        out.append(num / den)
    return np.array(out)


def magic_angle(Q):
    r = -Q["yy"] / Q["xx"]
    return np.degrees(np.arctan(np.sqrt(r))) if r > 0 else np.nan


BASE = dict(meff=0.19, epsr=11.7, z0=3.0, hwx=2.33, hwy=2.33, a=35.0, h=2.0, norb=24)

if __name__ == "__main__":
    import time
    t0 = time.time()
    r = solve(BASE)
    print(f"J = {r['J']*1e3:.3f} ueV  intW = {r['intW']:.2e}  Q = {r['Q']}  theta* = {magic_angle(r['Q']):.2f}"
          f"  grid {len(r['x'])}x{len(r['y'])}  {time.time()-t0:.1f}s")
