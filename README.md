# A quadrupole rule for the quiet shuttling direction of exchange-coupled silicon spin qubits

Author: Thomas Doherty, with computational and theory assistance from Claude (Anthropic) and Codex (OpenAI)

Status: not yet checked by an expert. The angle rule (section 1) and the residual-power identities (sections 5, 8) are derived from small-wavevector expansions; all numerical statements come from truncated two- and three-electron configuration-interaction (CI) calculations in an idealized two-dimensional, single-valley model, with convergence checked in orbital number (16–72) and grid spacing (1–2.5 nm). [Code](subjects/physics/shuttled_exchange_magic_angle/code/) and [data](subjects/physics/shuttled_exchange_magic_angle/data/) are included (649 simulation records).

---

## Summary

Shuttling two exchange-coupled electron spins across a silicon chip averages out most static charge disorder, and a recent proposal [1] reports a sharp, unexplained minimum of the residual noise when the pair moves at about 82° to the line joining the two dots. It is known that the exchange coupling J responds to a potential perturbation through the difference between the triplet and singlet charge densities [2, 3]. The question here is what fixes the quiet direction, and how far the effect can be exploited.

- The quiet direction obeys **tan²θ\* = −Q_yy/Q_xx**, where Q is the quadrupole tensor of n_T − n_S. In exact two-electron CI the noise minimum falls on this angle **within 0.05°** in all **33** symmetric geometries scanned (θ\* = 69.9–84.6°).
- The angle is tilted away from 90° by **electron–electron repulsion**: as the interaction is switched off (ε_r → 10⁶), θ\* → 89.89°.
- In the long-path limit, frozen disorder at θ\* is suppressed **~10×** better than for motion along the dot axis and **~700×** better than for transverse motion over 10 µm. Under 1/f noise the gain over axial motion falls to **15–20%**, but remains **~20×** over transverse motion.
- In a three-dot qubit, the shuttle angle and a middle-gate voltage independently cancel the leading **splitting** and **mixing** noise channels, reducing the long-path stripe power to **1/12, 1/97 and 1/838** of its axial value at disorder correlation lengths of 30, 100 and 300 nm.
- **These are long-path figures.** For 0.3–1.2 µm paths a finite-path term that no angle cancels dominates, and no shuttle angle improves simulated gate error by more than **~2×** over axial motion. The asymptotic gains need paths of roughly **100 µm–1 mm**.
- Higher-order nulls exist and can be tuned to the disorder spectrum (a further ~1/21–1/70 in stripe power), surface gate arrays can synthesize the tuned wells, and a sinusoidal gate probe can lock the angle under drift. All of these need recalibration on the actual device.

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

Under 1/f noise, time-varying fluctuators set a floor that no spatial structure cancels. These ratios describe the stripe term; section 7 shows what they mean for gates over micron paths.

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

**Calibration.** The tensor elements are DC observables: Q_xx and Q_yy are the slopes of J under pure transverse and longitudinal curvature, and with only inversion symmetry Q_xy = S₄₅ − (S₀ + S₉₀)/2 is needed as well. In simulation, three slopes recovered the density-derived angle **within 0.012°** at 44 orbitals, while two slopes assuming Q_xy = 0 were off by up to 2.2°. A single gate that adds curvature normal to the motion measures q directly, so a zero can be bracketed without reconstructing the tensor. To reach 0.1° statistical precision, the estimated allowed exchange noise per signed mean is 1.9–4.3 kHz (excluding gate-map errors and drift). A [calibration tool](subjects/physics/shuttled_exchange_magic_angle/code/calibrate.py) implements the weighted least-squares inversion. Tracking the angle under drift is treated in section 10.

## 5. Two noise channels in a three-dot qubit

For a linear three-electron dot, the splitting channel Z = n₁₁ − n₀₀ and the mixing channel M = 2n₀₁ have different parities: Z is even in both coordinates, while M is odd in y and starts at first order in k through the dipole D = ∫yM.

**Result.** Extra sign changes do not produce extra quiet directions. At the angle minimizing splitting noise alone, the combined stripe power was **18.1 times** its axial value, because the mixing dipole remained. A middle-gate potential U changes the sign of D between −1.82 and −1.78 meV (bracket stable for 30, 36, 42 orbitals and two grids), while the angle independently cancels the Z quadrupole. At an exact dipole zero and splitting angle, the combined power is O(k⁶).

**Example.** d = 35 nm, U = −1.802291 meV, splitting angle 70.731°, Δ = 22.015 µeV.

|Gaussian correlation length|Combined power relative to axial motion|
|---:|---:|
|30 nm|0.0807 (about 1/12)|
|100 nm|0.01036 (about 1/97)|
|300 nm|0.001193 (about 1/838)|

These are equal-weight long-path noise powers, not gate fidelities (see section 7).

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

## 7. Does the cancellation help gates over micron paths?

**Result.** Mostly not. For a straight constant-speed path the quasistatic variance splits into the stripe term (∝ 1/L, the one the angle cancels) and a finite-path term that falls as 1/L² and is not cancelled. At micron lengths the second term dominates.

**Example.** Logical SU(2) simulation of the three-dot qubit of section 5 (36 orbitals, dipole zero, splitting angle 70.73°), 10 µeV rms Gaussian disorder, 4096 samples per point. π-gate error at the quiet angle relative to axial motion:

|Disorder length|Path|π gate|11π gate|Stripe share of variance at the quiet angle|
|---:|---:|---:|---:|---:|
|30 nm|0.3 µm|1.15|0.87|—|
|30 nm|1.2 µm|0.49|1.75|12%|
|100 nm|0.3 µm|1.32|1.36|—|
|100 nm|1.2 µm|0.93|0.87|0.5%|

The stripe share reaches 92% only at 100 µm (30 nm disorder) and 82% at 1 mm (100 nm disorder), so the asymptotic 12× and 97× reductions need paths of that order. Re-optimizing the angle for a 1.2 µm path gave 0.859 instead of 0.917 of axial. A smooth cosine speed ramp removed the 30 nm, 1.2 µm gain entirely (0.49 → 1.01). Higher-moment cancellations (sections 6, 8) act only on the stripe term.

**Endpoint tapering.** Spending less time at both ends, with dwell per distance w(s) = 1 − a cos 2πs, cut the 1.2 µm, 30 nm charge infidelity to **0.38** of constant speed (a = 0.75). This needs peak speeds near 51 km/s, and it fails with 5% ramps from rest (1.28), for 11π rotations (2.93) and on short paths. Path shaping alone cannot eliminate the total splitting variance: the filter equals one at zero wavevector for any positive time measure.

**Check.** Mesh refinement (h = 2.0 vs 2.5 nm) and a second seed reproduced the gate ratios to two digits, and the semi-analytic quasistatic ratios match the stochastic ones (e.g. 0.497 vs 0.49). Absolute errors were small (π gate ~10⁻⁷–10⁻⁵), so these are relative statements about one noise model.

## 8. A third null, and tuning to the disorder spectrum

**Result.** With a second shape control, the projected sixth moment can also be zeroed, and its sign change along the fourth-moment-zero curve was seen in all 16 truncations (40–72 orbitals, two grids). The depth gained is not robust: at 30 nm it ranged from **0.473× to 555×**, including two losses.

The variation is explained by a Gaussian-damped expansion with the harmonic density width A = ℏ/(4m\*ω_x) = 43.03 nm² (no fitting):

F ≈ k⁶ e^{−Ak²} [−b + (c − Ab)k² + (−e + Ac − A²b/2)k⁴],

which reconstructs the 16 gains with 0.49% median error (59% for the undamped Taylor series, 97% for shuffled cases).

**Node tuning.** A better use of the three controls is to place the zeros of the stripe amplitude at the roots of the Laguerre polynomial L₃^{(1.5)}, matched to the disorder length. Relative to the moment-tuned point this cut residual power to **0.014–0.048** in all 18 cases (angle stable at 77.86–77.92°). Orthogonality predicts an asymptotic ratio

3! Γ(11/2)/Γ(17/2) = 0.02238,

against 0.0204–0.0243 observed at 100 nm. Using the effective length ℓ_eff² = ℓ² + 4A (32.743 nm for 30 nm disorder) lowered the 30 nm residual by a further 29–35%.

**Limits.** Settings do not transfer: 30 nm nodes gave 1.78–6.53× the moment-tuned power at 45 nm and 88–358× at 60 nm, and fixed settings moved to another orbital basis were 162–575× worse. Only the relative gain after recalibration is repeatable.

## 9. Building the wells from surface gates

**Result.** Strip gates at the surface (pitch 15 or 20 nm, gap 3 nm, depth 12–30 nm, exact half-space Laplace potentials) can synthesize the tuned double well. Every symmetric design admitted simultaneous quadrupole and fourth-moment zeros, and with a 4 or 8 nm oxide all 12 designs also reached the sixth-moment zero (stripe/axial at 30 nm: 10⁻⁹–10⁻¹²).

Fixed voltages do not survive an unmodelled dielectric. Evaluating the no-oxide design with a 4–8 nm oxide (permittivity ratio 1:3) raised J from 0.66 to **6.2–9.9 µeV**, moved the angle by **4–6°** and raised stripe/axial from ~3×10⁻¹⁰ to 0.6–1.2×10⁻⁵.

**Recovery.** Retuning the two transverse shapes and the angle restored stripe/axial below 5×10⁻¹⁰ (60 and 72 orbitals) but left J at 5.9–9.3 µeV. Adding one centre strip over the barrier (9.2–15.7 mV equivalent) restored J = 0.66 µeV in all eight cases, with final stripe/axial 7×10⁻¹² to 5×10⁻¹¹ at 72 orbitals. The well itself changes (minima at |y| = 26–28 nm, barrier 5.8–9.6 meV, versus 30 nm and 1.53 meV). At 48 orbitals the iteration cycled in both 4 nm cases.

## 10. Locking the quiet angle under drift

**Result.** A gate-tile pattern approximating cos(k₀z), with z normal to the motion and k₀ = √5/ℓ, gives a J half-difference that vanishes near the optimum. At ±5 µV the slope is 9.84 kHz/° (15 nm pitch, 30 nm probe). Tile aliasing offsets the zero by 0.008° (15 nm pitch) and 0.066° (20 nm pitch), which can be subtracted. Drift matters: ±10% transverse gain moves the optimum ±0.7°.

**Closed loop.** 512 simulated devices, 800 updates, 6% sinusoidal plus random-walk gain drift. RMS angle error:

|Probe|Readout noise|Open loop|Closed loop|
|---|---:|---:|---:|
|±5 µV, 15 nm pitch, 30 nm|0.05 kHz|0.291°|0.029°|
|±5 µV, 15 nm pitch, 30 nm|0.5 kHz|0.291°|0.039°|
|±5 µV, 15 nm pitch, 30 nm|2 kHz|0.291°|0.106°|
|±5 µV, 15 nm pitch, 100 nm|2 kHz|0.293°|0.414°|

Shuffling readouts between devices destroys the lock (1.58°).

**Readout budget.** With the exchange-fringe parameters of [4] (visibility 80.7%, T₂\* ≈ 419 ns, 100 µs readout), 0.5 kHz rms would need ~618 s of readout alone per update. A stronger ±200 µV probe raises the slope to 394 kHz/° (40×) with at most 0.0042° extra zero shift, so ~20 kHz suffices. With 6000 binary shots per update (0.6 s integration) the simulated lock reached **0.040°** rms, but an extra 1 MHz of frequency jitter within a batch lost the lock (0.58°).

## Relation to prior work

- The quiet direction itself was observed, but not explained, in [1].
- The sensitivity of exchange to charge noise through the singlet–triplet density difference, and the quadrupolar character of the (1,1) difference, are known [2, 3].
- Simultaneous nulls from electrode-synthesized potentials and feedback on a drifting quiet point partly appear in the author's own earlier notes.
- No earlier statement of the quadrupole rule, the tilted-dot condition, the three-dot two-channel cancellation, the 2/(2p+3) residual identity, the Laguerre-node tuning or the finite-path limit was found. The literature search was limited and is not exhaustive.
- Experimental numbers in section 10 are benchmarks from [4, 5]; the proposed lock has not been demonstrated.

## Limits

- The model is two-dimensional, single-valley and spin-independent, with a softened Coulomb interaction. Valley physics, three-dimensional confinement and realistic gate electrostatics were not modelled; the surface-gate model is separable, without 2DEG screening or intersecting gate layers.
- Disorder is static apart from the 1/f comparisons. Gate simulations are logical SU(2) propagations for one noise model; leakage, relaxation and acceleration costs were not included, and the tapered trajectories are idealized (peak speeds up to ~51 km/s).
- The inverse-square regime is a finite-range observation; the residual eventually returns to 1/L at millimetre scales. Conversely, the large stripe suppression only matters for paths of ~100 µm or more.
- Higher-moment depths (sixth moment and beyond) are truncation-sensitive; only sign changes and recalibrated relative gains are robust.
- The calibration and lock precision estimates exclude gate-map errors, correlated shot noise, relative phase drift and actuator bandwidth. Wide-spacing three-dot cases (45–55 nm) showed large basis dependence and no quantitative claim is made for them.

## References

1. Intrinsic Error Suppression of Two-Qubit Gates between Mobile Spins, [arXiv:2612.28659](https://arxiv.org/abs/2612.28659).
2. Charge-noise tolerant exchange gates of singlet-triplet qubits, [arXiv:1412.1667](https://arxiv.org/abs/1412.1667).
3. Exchange coupling in silicon quantum dots, [arXiv:0906.4793](https://arxiv.org/abs/0906.4793).
4. Hamonic et al., Nature Electronics, [s41928-026-01654-9](https://www.nature.com/articles/s41928-026-01654-9).
5. Connors et al., Nature Communications (2022), [s41467-022-28519-x](https://www.nature.com/articles/s41467-022-28519-x).
