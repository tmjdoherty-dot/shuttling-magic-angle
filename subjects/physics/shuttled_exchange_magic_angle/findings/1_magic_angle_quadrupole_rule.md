# 1. Magic shuttling angle of an exchange-coupled double dot is fixed by the quadrupole of n_T − n_S

Status: own, unconfirmed (no outside expert yet). Label: new (record NOT_TOUCHED ×4; literature: rule not found; kernel-as-density-difference known).

## Setting
- Source question: arXiv:2612.28659 reports a sharp minimum of the quasistatic narrowing length λ_nar(θ) near θ ≈ 82° for a double quantum dot (DQD) shuttled with exchange on, and states it is not explored.
- Geometry: interdot axis = y; θ = angle of motion from the transverse x axis (θ = 90° = along the axis).
- Long-distance quasistatic law: ℛ(L) = ⟨δΦ²⟩_shuttled/⟨δΦ²⟩_static → λ_nar(θ)/L, with
  λ_nar(θ) = ∫dk/(2π) S_V(k n⊥)|W̃(k n⊥)|² / ∫d²k/(2π)² S_V(k)|W̃(k)|², n⊥ = (−sin θ, cos θ).
  Only disorder stripes parallel to the motion survive averaging.

## Rule
1. Hellmann–Feynman: δJ = ∫ δV(r) W(r) d²r with W = n_T − n_S (triplet minus singlet electron density). ∫W = 0 exactly.
2. Mirror symmetry (x→−x, y→−y) removes the k¹ term. Then W̃(k n⊥) = −k² (Q_xx sin²θ + Q_yy cos²θ) + O(k⁴), with Q_ij = ½∫ r_i r_j W for a perturbation δV = rᵀδK r/2, giving δJ = Qxx δKxx + Qyy δKyy + 2Qxy δKxy.
3. Magic angle: **tan²θ* = −Q_yy/Q_xx**. It exists when Q_xx and Q_yy have opposite sign.
4. Q_ii are DC observables: the derivative of J with respect to transverse and longitudinal confinement curvature. θ* can therefore be predicted from two independently calibrated pure-curvature derivatives with mirror symmetry (see item 5).

## Method
- Truncated two-electron configuration interaction (CI) on a 2D grid (code/dqd.py). Parameters: quartic double well along y (minima ±a), harmonic along x, m* = 0.19 mₑ, ε_r = 11.7, Coulomb softened as 1/√(r² + z0²) with z0 = 3 nm, h = 2 nm, 32 orbitals.
- λ_nar(θ) from line Fourier transforms of W. Disorder spectra: Gaussian and Ornstein–Uhlenbeck (OU), λc = 10–300 nm.
- Runs: data/data_sweep1.jsonl, data/data_sweep2.jsonl (Modal). Analysis: code/analyze1.py, code/analyze2.py.

## Results
- Convergence: θ* = 79.80/79.74/79.75° for 32/40/48 orbitals; 79.79° at h = 1.5 and 1.0 nm. Box size has no effect.
- Hellmann–Feynman check: finite-difference dJ/dκ_xx and dJ/dκ_yy agree with the density quadrupoles to 0.6% and 0.2%.
- Sign: Q_xx < 0 < Q_yy in all 33 symmetric geometries scanned (a = 22–44 nm, ħω_x = 1.6–4 meV, ε_r = 6–10⁶, z0 = 1–10 nm, x⁴ anharmonicity 0–2 meV, J = 7×10⁻⁴–233 µeV).
  - Reading: the singlet puts more weight in the barrier, so Coulomb repulsion widens it transversely (Q_xx < 0). The triplet has a node in the barrier, so it is longer along y (Q_yy > 0).
- θ* = 69.9–84.6° for Si-like parameters. θ* increases with dot separation, with stiffer transverse confinement and with weaker Coulomb interaction.
- Example: a = 35 nm gives 79.8°; a = 25 nm (J = 4.4 µeV) gives 73.1°.
- Weak-interaction limit: θ* = 85.1°, 86.9°, 89.89° at ε_r = 300, 1000, 10⁶. Q_xx falls ∝ 1/ε_r (×850 for ×1000). The tilt away from 90° is a Coulomb-correlation effect: without interaction, n_T − n_S = |φ₁|² − |φ₀|² has no transverse structure.
- Location of the λ_nar minimum:
  - Gaussian, λc = 300 nm: equal to θ* within the 0.05° grid in every symmetric geometry. Depth λ_nar(min)/λ_nar(90°) = 10⁻⁸–2×10⁻¹¹.
  - λc = 10–30 nm (Gaussian and OU): within ≤ 1° of θ*, depth 10⁻³–10⁻⁵.
- Detuning bias (1–3×10⁻³ meV/nm) breaks the y-mirror symmetry. It adds a dipole term ∝ k cos θ, so the long-λc minimum is lifted (depth 0.6–1) and moves to 90°.

## Controls
- Random kernels: 60 smooth random fields with the same mirror symmetry, ∫W = 0 and the same envelope.
  - 26/60 have no magic angle (Q of equal sign).
  - Where θ* exists, λc = 300 nm still puts the minimum near θ* (median offset 0.1–0.3°, max 2.1°). The rule itself is generic at long wavelength.
  - At λc = 10–30 nm, random-kernel minima are offset by a median of 6–25° and are shallow (depth 0.06–0.4).
- Physical kernel + random admixture (rms 3%, 10%, 30%): the short-λc offset grows to 1°, 2–3°, 4–6°. Depth degrades from ~5×10⁻⁵ to 3×10⁻³, 2×10⁻², 0.1.
- Conclusion: the quadrupole rule is a generic small-k identity. The near-wavelength-independent, very deep minimum is specific to the physical kernel (item 2).

## Literature
- Charge-noise sensitivity of J as a singlet–triplet density difference is known (arXiv:1412.1667; arXiv:0906.4793, which calls the (1,1) difference quadrupolar).
- arXiv:2612.28659 (Heitler–London kernels) shows the minimum but gives no rule. Its λ_nar(90°) = 0.20 nm (OU, λc = 30 nm); the CI value here is 0.27–0.5 nm.
- No source for tan²θ* = −Q_yy/Q_xx was found.
