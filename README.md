# A quadrupole rule for the quiet shuttling direction of exchange-coupled silicon spin qubits

Author: Thomas Doherty, with computational and theory assistance from Claude (Anthropic) and Codex (OpenAI)

Status: not yet checked by an expert. The angle rule (section 1) and the residual-power identities (sections 4–5) are derived from small-wavevector expansions; all numerical statements come from truncated two- and three-electron configuration-interaction (CI) calculations in an idealized two-dimensional, single-valley model, with convergence checked in orbital number (16–60) and grid spacing (1–2.5 nm). [Code](subjects/physics/shuttled_exchange_magic_angle/code/) and [data](subjects/physics/shuttled_exchange_magic_angle/data/) are included (337 simulation records).

---

## Summary

Shuttling two exchange-coupled electron spins across a silicon chip averages out most static charge disorder, and a recent proposal [1] reports a sharp, unexplained minimum of the residual noise when the pair moves at about 82° to the line joining the two dots. It is known that the exchange coupling J responds to a potential perturbation through the difference between the triplet and singlet charge densities [2, 3]. The question here is what fixes the quiet direction, and how far the effect can be exploited.

- The quiet direction obeys **tan²θ\* = −Q_yy/Q_xx**, where Q is the quadrupole tensor of n_T − n_S. In exact two-electron CI the noise minimum falls on this angle **within 0.05°** in all **33** symmetric geometries scanned (θ\* = 69.9–84.6°).
- The angle is tilted away from 90° by **electron–electron repulsion**: as the interaction is switched off (ε_r → 10⁶), θ\* → 89.89°.
- At θ\*, frozen disorder is suppressed **~10×** better than for motion along the dot axis and **~700×** better than for transverse motion over 10 µm. Under 1/f noise the gain over axial motion falls to **15–20%**, but remains **~20×** over transverse motion.
- In a three-dot qubit, the shuttle angle and a middle-gate voltage independently cancel the leading **splitting** and **mixing** noise channels, reducing the combined stripe power to **1/12, 1/97 and 1/838** of its axial value at disorder correlation lengths of 30, 100 and 300 nm.

## Definitions

- The interdot axis is y. The motion direction makes angle θ with the transverse x axis (θ = 90° is motion along the axis); n⊥ = (−sin θ, cos θ).
- W = n_T − n_S is the triplet-minus-singlet electron density. By Hellmann–Feynman, δJ = ∫δV W d²r, and ∫W = 0 exactly.
- Q_ij = ½∫r_i r_j W. For a quadratic perturbation δV = rᵀδK r/2, δJ = Q_xx δK_xx + Q_yy δK_yy + 2Q_xy δK_xy.
- Only disorder stripes parallel to the motion survive averaging over a long path L. The **narrowing length** λ_nar(θ) is the coefficient in ℛ(L) → λ_nar/L, where ℛ is the ratio of shuttled to static noise variance.

## 1. What fixes the quiet direction?

With mirror symmetry (x → −x, y → −y) the linear term vanishes and

W̃(k n⊥) = −k² (Q_xx sin²θ + Q_yy cos²θ) + O(k⁴).

**Result.** The long-wavelength stripe amplitude vanishes at **tan²θ\* = −Q_yy/Q_xx**, which exists whenever Q_xx and Q_yy have opposite signs. In every symmetric geometry computed, Q_xx < 0 < Q_yy: the singlet places more weight in the barrier, where Coulomb repulsion widens it transversely, while the triplet has a node there and is longer along y. Without interaction, n_T − n_S = |φ₁|² − |φ₀|² has no transverse structure and θ\* = 90°.

**Example.** Quartic double well along y (half-separation a), harmonic along x, m\* = 0.19 mₑ, ε_r = 11.7, softened Coulomb with z₀ = 3 nm.

|Case|θ\*|
|---|---:|
|a = 35 nm|79.8°|
|a = 25 nm (J = 4.4 µeV)|73.1°|
|ε_r = 300|85.1°|
|ε_r = 1000|86.9°|
|ε_r = 10⁶|89.89°|

θ\* increases with dot separation, with stiffer transverse confinement and with weaker interaction.

**Check.** θ\* = 79.80°, 79.74°, 79.75° for 32, 40, 48 orbitals and 79.79° at grid spacings 1.5 and 1.0 nm. Finite-difference derivatives dJ/dκ_xx and dJ/dκ_yy agree with the density quadrupoles to 0.6% and 0.2%. For Gaussian disorder with correlation length 300 nm the λ_nar minimum coincides with θ\* within the 0.05° grid, with depth λ_nar(min)/λ_nar(90°) = 10⁻⁸ to 2×10⁻¹¹. A detuning bias breaks the y mirror, adds a dipole term ∝ k cos θ, and moves the minimum back to 90°.

## 2. Is the cancellation special to the physical density?

**Result.** At long wavelength the rule is a generic small-k identity. The near-wavelength-independent depth is not: for the physical kernel the minimum stays within 1° of θ\* down to correlation lengths of 10–30 nm (Gaussian and Ornstein–Uhlenbeck), with depth 10⁻³ to 10⁻⁵.

**Check.** 60 smooth random kernels with the same mirror symmetry, ∫W = 0 and the same envelope were tested. 26 have no magic angle. Where one exists, the long-wavelength minimum sits near θ\* (median offset 0.1–0.3°), but at 10–30 nm the minima are offset by a median of 6–25° and are shallow (depth 0.06–0.4). Adding 3%, 10%, 30% random admixture to the physical kernel raises the short-wavelength offset to about 1°, 2–3° and 4–6°.

A proposed explanation, that the transverse marginals of W are the second derivative of a common Gaussian, was tested directly and fails by 38% in relative L² norm for one component. The origin of the broadband suppression is therefore not settled.

## 3. How much is gained over a finite path?

**Result.** Over 1–10 µm at θ\*, the quasistatic residual falls as (λ₂/L)² with λ₂ ≈ 29–35 nm, instead of 1/L. This is a finite-range regime: expanding the window function gives ℛ = λ/L + B/L² + o(L⁻²) with λ > 0 in every saved example, and the estimated crossover back to 1/L lies between **0.32 and 19 mm**.

**Example.** a = 25 nm, Gaussian disorder, correlation length 30 nm; 1/f noise with measurement time T = 414 ns.

|θ|Slope d ln ℛ/d ln L (1–10 µm)|Quasistatic ℛ(10 µm)|1/f ℛ(8 µm)|1/f distance for ℛ = 10⁻²|
|---|---:|---:|---:|---:|
|0°|−1.00|8.7×10⁻³|1.45×10⁻²|11.9 µm|
|45°|−1.00|—|—|3.5 µm|
|θ\* = 73.1°|**−2.00**|**1.2×10⁻⁵**|6.2×10⁻⁴|0.66 µm|
|90°|−1.05 to −1.36|1.3×10⁻⁴|7.5×10⁻⁴|0.68 µm|

Under 1/f noise, time-varying fluctuators set a floor that no spatial structure cancels.

**Check.** The distances for ℛ = 10⁻² (11.9 µm transverse, 0.68 µm axial) are close to those of [1] (8.5 µm, 0.59 µm), obtained with Heitler–London kernels and a different potential. In the two-lane scheme of [1], θ → 90° requires an unbounded lag, whereas θ\* = 70–80° corresponds to a finite lag-to-pitch ratio tan θ\* ≈ 2.75–5.67.

## 4. Tilted dots, fixed lane spacing and calibration

When the dot confinement rotates with the conveyor, a cross term appears and the condition becomes

Q_xx tan²θ − 2Q_xy tan θ + Q_yy = 0,

with Q recomputed self-consistently at each θ.

**Example.** Fixed interdot distance 60 nm; u = ω_parallel/ω_normal.

|u|Self-consistent θ|With Q_xy discarded|
|---:|---:|---:|
|0.70|73.63°|77.91°|
|0.85|75.89°|77.38°|
|1.00|77.03°|77.03°|
|1.15|77.74°|76.77°|
|1.30|78.29°|76.63°|

**Result.** With a fixed lane separation of 14 nm, quiet layouts were bracketed for u = 0.7 and u = 1, but for u = 1.3 the stripe coefficient stayed positive at all ten sampled separations and all six repeats. Lane geometry can therefore exclude the quiet angle and must be considered at design time.

**Calibration.** The tensor elements are DC observables: Q_xx and Q_yy are the slopes of J under pure transverse and longitudinal curvature, and with only inversion symmetry Q_xy = S₄₅ − (S₀ + S₉₀)/2 is needed as well. In simulation, three slopes recovered the density-derived angle **within 0.012°** at 44 orbitals, while two slopes assuming Q_xy = 0 were off by up to 2.2°. A single gate that adds curvature normal to the motion measures q directly, so a zero can be bracketed without reconstructing the tensor. To reach 0.1° statistical precision, the estimated allowed exchange noise per signed mean is 1.9–4.3 kHz (excluding gate-map errors and drift). A [calibration tool](subjects/physics/shuttled_exchange_magic_angle/code/calibrate.py) implements the weighted least-squares inversion.

## 5. Two noise channels in a three-dot qubit

For a linear three-electron dot, the splitting channel Z = n₁₁ − n₀₀ and the mixing channel M = 2n₀₁ have different parities: Z is even in both coordinates, while M is odd in y and starts at first order in k through the dipole D = ∫yM.

**Result.** Extra sign changes do not produce extra quiet directions. At the angle minimizing splitting noise alone, the combined stripe power was **18.1 times** its axial value, because the mixing dipole remained. A middle-gate potential U changes the sign of D between −1.82 and −1.78 meV (bracket stable for 30, 36, 42 orbitals and two grids), while the angle independently cancels the Z quadrupole. At an exact dipole zero and splitting angle, the combined power is O(k⁶).

**Example.** d = 35 nm, U = −1.802291 meV, splitting angle 70.731°, Δ = 22.015 µeV.

|Gaussian correlation length|Combined power relative to axial motion|
|---:|---:|
|30 nm|0.0807 (about 1/12)|
|100 nm|0.01036 (about 1/97)|
|300 nm|0.001193 (about 1/838)|

These are equal-weight noise powers, not gate fidelities.

**A residual identity.** For an amplitude kᵖ(A − Bk²) under Gaussian disorder of correlation length ℓ, the optimal A is (2p+1)B/ℓ² and the residual power relative to A = 0 is

2/(2p + 3).

This predicts 2/5 for the three-dot mixing channel (observed 0.40059 at 300 nm, with the predicted optimal dipole 0.000679 nm against 0.000680 nm selected) and 2/7 for the double dot (observed 0.28568).

## 6. Fourth moments: sign reversal and a second cancellation

**Result.** At a quadrupole root the leading finite-wavelength shift of the optimum is δθ = 5m/(ℓ² q′), where m = ∫z⁴W/24 is the projected fourth moment. Transverse quartic confinement α(x/ℓ_x)⁴ reverses the sign of m and hence of the shift.

**Example.** a = 30 nm, 60 orbitals.

|α (meV)|m (nm⁴)|Shift at 10 nm|Predicted / measured shift at 100 nm|
|---:|---:|---:|---:|
|0|−0.06076|+0.186°|+0.00539° / +0.00529°|
|0.2|+0.04646|−0.298°|−0.00700° / −0.00691°|

Tuning α to the zero of m (between 0.03 and 0.04 meV at 52 and 60 orbitals) cancels both the second and fourth moments. The 30 nm stripe power relative to axial motion fell from **7.55×10⁻⁵** (harmonic) to **8.09×10⁻¹⁰** at 60 orbitals, consistent with k¹² rather than k⁸ scaling. The sixth moment varies strongly with basis size, so the precise depth is unresolved; the bracketed sign change is robust.

## Relation to prior work

- The quiet direction itself was observed, but not explained, in [1].
- The sensitivity of exchange to charge noise through the singlet–triplet density difference, and the quadrupolar character of the (1,1) difference, are known [2, 3].
- No earlier statement of the quadrupole rule, the tilted-dot condition, the three-dot two-channel cancellation or the 2/(2p+3) residual identity was found. The literature search was limited and is not exhaustive.

## Limits

- The model is two-dimensional, single-valley and spin-independent, with a softened Coulomb interaction. Valley physics, three-dimensional confinement and realistic gate electrostatics were not modelled.
- Disorder is static apart from the 1/f comparison. Only the long-path stripe term is computed; gate sequences, leakage and fidelities were not simulated.
- The inverse-square regime is a finite-range observation; the residual eventually returns to 1/L at millimetre scales.
- The calibration precision estimates exclude gate-map errors, drift and truncation. Wide-spacing three-dot cases (45–55 nm) showed large basis dependence and no quantitative claim is made for them.

## References

1. Intrinsic Error Suppression of Two-Qubit Gates between Mobile Spins, [arXiv:2612.28659](https://arxiv.org/abs/2612.28659).
2. Charge-noise tolerant exchange gates of singlet-triplet qubits, [arXiv:1412.1667](https://arxiv.org/abs/1412.1667).
3. Exchange coupling in silicon quantum dots, [arXiv:0906.4793](https://arxiv.org/abs/0906.4793).
