# Rotating confinement and the constraint from fixed lane spacing

Own, unconfirmed. New candidate within the checked record. Both check.py records returned NOT_TOUCHED. Literature coverage was limited to the workspace and the paper catalog. Independent priority and device validation remain open.

## Model
- The interdot axis was taken along y. Motion was taken at θ from x, with normal n = (−sin θ, cos θ). Only static disorder stripes parallel to motion were considered in the long-distance coefficient.
- For inversion-symmetric W = n_T − n_S, Q = ∫rrᵀW/2 and q = nᵀQn. The leading amplitude is −k²q. At fixed Q the equation is Qxx tan²θ − 2Qxy tan θ + Qyy = 0 away from 90°. An indefinite tensor gives two unoriented null lines. The positive acute branch was used here.
- The wells were rotated with the conveyor. The target Hessian K = K₀[I + (u²−1)vvᵀ] was used at both minima, v = (cos θ,sin θ), u = ω_parallel/ω_normal, ℏω_normal = 2.33 meV, K₀ = m*ω_normal².
- With b = Kxy/Kyy and Y = y + bx, the potential was taken as (Kxx − Kxy²/Kyy)x²/2 + Kyy(Y²−a²)²/(8a²). Its Hessian is K at (0,±a). Inversion is retained. The barrier shape was chosen for calculability. Actual gate electrostatics were not modeled.
- The tensor was recomputed at each θ by finite-grid, truncated two-electron configuration interaction (CI). Default grid 2 nm. Other parameters as in item 1. Rotating layouts require q(θ,Q(θ)) = 0.

## Fixed distance of 60 nm

| u | self-consistent θ in degrees | if Qxy discarded throughout |
|---|---:|---:|
| 0.70 | 73.63 | 77.91 |
| 0.85 | 75.89 | 77.38 |
| 1.00 | 77.03 | 77.03 |
| 1.15 | 77.74 | 76.77 |
| 1.30 | 78.29 | 76.63 |

- Interpolation of q/J was used for 32 orbitals. On recomputing at each proposed layout, the frozen root was within 0.002° at 32 orbitals and 0.05° at 44. The isotropic control recovered the separable result.
- Direct Gaussian stripe powers at those layouts were below 0.001 times their respective frozen axial powers at 30 nm correlation length for 44 orbitals. Comparisons were made at the same tensor and density. A physical change of layout also changes J.

## Fixed lane separation of 14 nm

- As a geometric stress test, 2a cos θ = 14 nm was imposed. Half-separations of 22–40 nm were scanned in steps of 2 nm at 36 orbitals. A sample of layouts was repeated at 44.
- For u = 0.7, the sign changed between 36 and 38 nm (θ near 79.2°). For u = 1 it changed between 26 and 28 nm (near 75.4°). At u = 1.3, q/J was positive at all ten samples and all six repeats despite indefinite frozen tensors. No continuous exclusion between samples is claimed.
- Lane spacing was illustrative. At the two approximate roots, J differed strongly. Physical feasibility requires an electrostatic model, usable exchange and a simultaneous solution of the geometry constraint. A pitch was not inferred from a fabricated chip.

## Reproduction
- code/extend.py with code/extend_modal.py stages scan, refine, tuned, pitch. Saved data/data_{scan,refine,tuned,pitch}.jsonl. Summaries in code/report.py, refined.py and diagnose.py.
- In tilted rows, spec.opt is the local optimum for frozen W. Only spec.raw evaluates that particular rotating layout. The pilot and scan pred field is inapplicable to tilted rows. It is omitted as a prediction in analyses.
