# Why the third moment cancellation varies and when spectral tuning transfers

Own, unconfirmed. New candidates within both check.py records (NOT_TOUCHED for reconstruction, node ratio and width correction). Known but neat ingredients include Gaussian Fourier transforms and Laguerre orthogonality. Scope limited to Gaussian long-path stripe power in item 9. No priority claim.

## Correction and reconstruction

All 16 third2 cases were re-evaluated. At 30 nm the gain (double-null stripe/axial divided by triple-null stripe/axial, with each axial reference evaluated at its own controls) ranged from **0.473 to 555**, including two losses. The earlier 1.3–540 range omitted the losses. The largest gain was 555 at 72 orbitals, h = 2 nm and base quartic 0.035 meV. At h = 1.5 nm it was only 5.48 at the same orbital count and base quartic.

With the second and fourth moments zero, the projected Fourier response begins −bk⁶ + ck⁸ − ek¹⁰, using factorial-normalized moments. At the third null b also vanishes. Large gains require substantial b before tuning and small residual c and higher terms afterwards. Contributions can interfere at finite k. At 60 orbitals, h = 2 nm and quartic 0.035, b = 0.00168 before tuning and c barely changes (−1.14 to −1.19). At 72 orbitals b = 0.0167 and c changes from 0.72 to 0.0483. The residual is being divided by a particularly small number.

An approximate Gaussian envelope was factored out using the harmonic ground-state density width A = ℏ/(4mωₓ) = 43.03 nm². Matching through tenth order gives

    F ≈ k⁶ exp(−Ak²) [−b + (c−Ab)k² + (−e+Ac−A²b/2)k⁴].

No fitted width was used. Saved axial denominators were retained. At 30 nm, median absolute relative error of the reconstructed gain was 0.49%, maximum 12.5%. The undamped Taylor polynomial gave 59% median error. Shuffling assignments across the 16 cases gave 97% median error over 500 permutations. The loss at 0.473 was reconstructed as 0.471. At 10 nm maximum error rose to 82%. This identifies the sensitive combination of moments. Convergence of those moments to the continuum value remains unresolved.

## Why the node ratio is steadier

If the first three even coefficients can be locally varied independently, F near the triple null is approximated by a fixed multiple of k² exp(−Ak²) times a monic cubic in k². The effective Gaussian length satisfies ℓeff² = ℓ²+4A. With x = k²ℓeff²/2 the weight for the squared cubic is x^(3/2) exp(−x). The monic Laguerre polynomial minimizes the norm by orthogonality. Its norm divided by that of x³ is

    3! Γ(11/2) / Γ(17/2) = 6/(5.5 × 6.5 × 7.5) = 0.02238.

The common eighth-order scale cancels. The formula is asymptotic when the eighth coefficient is nonzero and the controls are nonsingular. At ℓ = 100 nm the six independently tuned ratios were 0.0204–0.0243. Finite-k corrections and changes of the eighth coefficient are permitted. Item 9's weight follows from factoring out k², even though F may start at higher order at a particular setting.

- Predicted extension tested after the reconstruction. At ℓ = 30 nm the node locations were computed using 32.743 nm and evaluated against 30 nm disorder. Across six variants the residual fell a further 29–35% relative to the original 30 nm nodes, to 0.0102–0.0327 of triple-null power. No universal improvement was found at shorter actual lengths.
- Test with frozen settings. The original 30 nm nodes gave ratios 0.014–0.048 at 30 nm, 0.27–0.94 at 39 nm, 1.78–6.53 at 45 nm and 88–358 at 60 nm. The correction pushed the 45 nm range to 0.565–1.71. These are sample points, not identified thresholds.
- Applying the 60-orbital 30 nm settings unchanged to 64 and 72 orbitals with matched quartic gave 162–575 times each receiving model's retuned moment-null power. Each benchmark is tiny. No experimental tolerance can be inferred from basis changes. The repeatable result is the relative gain after recalibration.

Reproduction in code/pass4_report.py, fourth.py stages holdfull and shift with fourth_modal.py. Saved inputs third2, nodes2 and outputs holdfull, shift in data/data_*.jsonl. Shift reuses nodes.py with optional lengths. Numerical integration used 2001 nonnegative k points through 0.5 nm⁻¹, with the symmetry-projected real transform and residual mass removed.
