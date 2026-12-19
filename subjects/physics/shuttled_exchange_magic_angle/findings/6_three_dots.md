# A middle gate and a shuttle angle suppress different three-dot noise channels

Own, unconfirmed. New candidate within the checked record. Both check.py records returned NOT_TOUCHED. Literature coverage was limited to the workspace and the paper catalog. Independent priority and device validation remain open.

## Model and observables

- A linear three-electron dot was modeled with V = K₀[x² + min(y²,(|y|−d)²)]/2 + U exp[−y²/(2×16²)] in nm and meV. K₀ and interaction parameters were taken from the double-dot model. U is a potential-energy amplitude. Electrode voltage conversion was not modeled.
- The continuum Hamiltonian was projected onto N single-particle orbitals with two spins up and one down. CI was solved using a matrix-free eigensolver on N²(N−1)/2 coefficients antisymmetric in the two up indices. Quartets were identified by projection onto fully antisymmetric spatial tensors. The lowest two spin doublets at fixed spin projection were taken as |0⟩ and |1⟩.
- For real states, Z = n₁₁−n₀₀ and M = 2n₀₁ give changes of the splitting and the off-diagonal Pauli coefficient respectively, with Hamiltonian convention (Δσz + δZ σz + δM σx)/2 up to the sign of σz. Here nᵢⱼ is a transition density and δZ, δM denote integrals against the perturbing potential.
- Gaussian stripe powers P were integrated as ∫dk S(k)|W̃(kn)|²/(2π), with W = Z or M, n = (−sin θ, cos θ). PZ+PM measures the squared size of the traceless perturbation up to a common factor. It is an equal-weight diagnostic. Off-diagonal noise at low frequency affects energy differently from noise at resonance. Gate error, leakage and relaxation require a time-dependent calculation.

## Why extra sign changes do not guarantee extra quiet directions

- At reflection symmetry the two doublets of the principal example have opposite y parity. Z is even in both coordinates, while M is even in x and odd in y. Thus Z starts at second order in k and its diagonal quadratic form has at most one isolated acute root. M vanishes along the entire Fourier line for axial motion at 90°. It generally starts as −ik cos θ ∫yM elsewhere.
- For d = 35 nm, N = 36, h = 2.5 nm, U = 0, the splitting angle was 62.08°. At the minimum of PZ for 30 nm disorder, PZ+PM was **18.1 times** its axial value. The mixing dipole magnitude was 0.992 nm. At U = +1.5 meV the splitting tensor lost the opposite-sign condition. No robust second acute quadrupole root was found.
- The phase of |1⟩ was chosen so ∫x²yM > 0. With U swept from −1.82 to −1.78 meV the signed dipole D = ∫yM changed from −0.00739 to +0.00929 nm. The mixed third moment stayed positive in this convention and well away from zero. The same bracket was obtained for N = 30, 36, 42 and N = 36 with h = 2 nm.

## Simultaneous suppression

- At U = −1.802291 meV the nominal separation d = 35 nm gave Δ = 22.015 µeV, D = −3.7×10⁻⁸ nm and QZ = diag(−1.447,11.840) nm². The splitting angle was 70.731°. The central occupation was near 0.983 per doublet in this region. A finer grid gave U ≈ −1.80516 meV and 70.738°. The extra digits identify simulation inputs only.
- At an exact dipole zero and splitting angle, M̃ starts at order k³ and Z̃ at k⁴. Combined stripe power is then O(k⁶). No exact broadband common zero is implied.
- At the calculated splitting angle, (PZ+PM)/(PZ+PM)axial was 0.0807, 0.01036 and 0.001193 at Gaussian correlation lengths 30, 100 and 300 nm. Fine-grid values were 0.0812, 0.01041 and 0.001199. The comparison is within each layout.
- The dipole changed sign at other spacings too, between −2.5 and −2 meV at 30 nm and between −1.8 and −1.5 meV at 40 nm (30 orbitals). These are brackets. The d = 45 and 55 nm cases showed large basis dependence. Two 55 nm cases gave quartet ground states at 12 orbitals and recovered doublets at 18 and 24. No quantitative wide-spacing claim was inferred.
- Broken symmetry control at d = 45 nm, N = 18, U = 0. A ±0.003 meV/nm y gradient moved the minimum of PZ at 300 nm from about 72° to 90°. At 30 nm the minimum/axial ratio rose from 0.000057 to 0.33.

## A finite correlation length favors a small nonzero dipole

- Let C = cos²θ ∫y³M + 3sin²θ ∫x²yM. At the Z quadrupole root, M̃ = −ik cos θ [D − k² C/6 + O(k⁴)]. The Gaussian-weighted minimum to leading order occurs at D = C/(2ℓ²), since ∫k⁴S/∫k²S = 3/ℓ². Smooth variation of C and the angle with U affects higher orders for a simple dipole crossing.
- At zero dipole C ≈ 122.2 nm³. At ℓ = 300 nm, D ≈ 0.000679 nm was predicted. Direct integration on a middle-gate grid gave its smallest sampled PM at U = −1.80066 meV, D = 0.000680 nm. At 100 nm D ≈ 0.00611 nm was predicted and 0.00596 nm was selected. At 30 nm the corresponding values were 0.0679 and 0.0508 nm. The expansion degrades as expected.
- The leading optimized PM relative to the dipole-zero PM is 2/5 (item 7). The observed ratio at 300 nm was 0.40059. The combined power relative to axial at this setting was 0.000478. The retuning of U is smaller than the absolute shift upon grid refinement. It must be referenced to a separately determined dipole zero.
- A possible experimental marker is a minimum of the weak transition drive produced by an oscillatory y gradient. Static splitting measurements alone cannot identify D.

## Reproduction and limits

- code/triple_modal.py stages tri0, tri, tri2, tri3 and tri4. Saved data/data_tri*.jsonl, code/summary3.py and diagnose.py. The atQ field evaluates the predicted splitting angle. atZ uses the separately optimized splitting power. Any theta in a record for the odd M channel is meaningless when all its quadratic moments vanish numerically.
- An ideal two-dimensional, single-valley, spin-independent model was used. The result is a symmetry and tuning prediction for an encoded qubit, without a modeled gate sequence. The absolute strength of coupling to an actual conveyor potential is unknown.

## Qualification, 2026-12-19 (third pass)

- The power ratios here are for the infinite-path stripe term. For 0.3–1.2 µm paths the uncancelled finite-path term dominates and gate-error gains are at most ~2× (findings/8_gate_level_limit.md).
