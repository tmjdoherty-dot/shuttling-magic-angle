# At micron path lengths the stripe cancellation barely improves triple-dot gates

Own, unconfirmed. New candidate within the checked record (check.py NOT_TOUCHED in both records). This narrows items 3 and 6: their large ratios describe only the infinite-path stripe term.

## Gate simulation

- Logical SU(2) propagation of a shuttled mirror-symmetric linear triple-dot qubit (36 orbitals, a = d = 35 nm, middle gate at the transition-dipole zero −1.802291 meV, J = 22.0 µeV, splitting null θ = 70.73°). Splitting (Z) and mixing (M) kernels couple to 2D Gaussian disorder (10 µeV rms). Constant-Hamiltonian steps used the exact Cholesky-factored covariance. 4096 samples per point. Error = (2/3)(phase² + |mixing|²) for a π (1π) or 11π rotation. Quasistatic and 1/f (1 Hz–10 GHz) temporal envelopes were nearly identical because T ≈ 94 ps.

| disorder ℓ | path | π gate, Q angle / axial | 11π gate, Q angle / axial |
|---:|---:|---:|---:|
| 30 nm | 0.3 µm | 1.15 | 0.87 |
| 30 nm | 1.2 µm | 0.49 | 1.75 |
| 100 nm | 0.3 µm | 1.32 | 1.36 |
| 100 nm | 1.2 µm | 0.93 | 0.87 |

- Mesh refinement (h = 2.0 vs 2.5 nm) and a second seed reproduced these ratios to two digits. A smooth cosine speed ramp (pulse2) brought the 30 nm, 1.2 µm ratio from 0.49 to 1.01 and raised the axial error about 6×.

## Why: the finite-path term dominates

- For a straight constant-speed path, quasistatic variance is ∫∫ S|F|² sinc²(q∥L/2). As L → ∞ only the stripe q∥ = 0 survives, ∝ 1/L. That is the term the magic angle cancels. The rest falls as 1/L² and is not cancelled. code/crossover.py evaluates both directly:

| ℓ | L | full Q/axial (Z+M) | stripe-only Q/axial | stripe share at Q |
|---:|---:|---:|---:|---:|
| 30 nm | 1.2 µm | 0.497 | 0.081 | 12% |
| 30 nm | 10 µm | 0.145 | 0.081 | 53% |
| 30 nm | 100 µm | 0.087 | 0.081 | 92% |
| 100 nm | 1.2 µm | 0.917 | 0.0104 | 0.5% |
| 100 nm | 10 µm | 0.212 | 0.0104 | 4% |
| 100 nm | 1 mm | 0.0126 | 0.0104 | 82% |

- The semi-analytic quasistatic ratios match the stochastic π-gate ratios (100 nm: 1.36/0.92 vs 1.32/0.93; 30 nm at 1.2 µm: 0.497 vs 0.49).
- Re-optimizing the angle for the finite path (pathangle2.py) gave only 0.859 (75°) vs 0.917 at 100 nm and 1.2 µm. At 30 nm the best angle (70.0°) matched the splitting null. No shuttle angle beats axial motion by more than ~2× at 1.2 µm in this model.
- Consequence: the asymptotic 12× (30 nm) and 97× (100 nm) reductions need paths of ~100 µm–1 mm. Higher-moment cancellations (items 7, 9) only act on the stripe term, so their practical value is limited to long paths. In this regime the M ratio grows with L at the Q angle because axial motion has an exactly zero M stripe by mirror symmetry. Z dominates the sum.
- Absolute errors were small (π gate ~10⁻⁷–10⁻⁵ at 10 µeV rms), so these are relative statements about one noise model.

Reproduction: code/pulses.py (stages pulse0–2 via next_modal.py), code/crossover.py, code/pathangle.py, code/pathangle2.py. Data: data/data_pulse{0,1,2}.jsonl, data/pathangle2.txt.

## Follow-up, 2026-12-19

In item 12, faster endpoints improved ideal flight at 1.2 µm. Operation from rest, short paths and extra rotations gave counterexamples.
