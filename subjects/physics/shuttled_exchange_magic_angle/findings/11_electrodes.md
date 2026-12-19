# Surface gate arrays can synthesize the tuned wells, but the design does not survive an unmodeled dielectric

Own, unconfirmed. Simultaneous nulls from Laplace gates: known in part (electrode double null TOUCHED own record). Stack sensitivity: NOT_TOUCHED both.

## Model

- Strip gates at the surface (pitch 15 or 20 nm, gap 3 nm, linear gap interpolation) at depth 12–30 nm. Exact half-space Poisson integral per strip (12-point Gauss–Legendre across gaps). Optional oxide/silicon layer as an image series with permittivity ratio 1:3. Strip voltages were fitted by regularized least squares to the harmonic + quartic x-profile and a double-well y-profile. The two shape controls are the fitted x⁴ and tapered x⁶ patterns. The well came out at y = ±30 nm with a 1.53 meV barrier. Fit MSE of the base profile was 6×10⁻⁴–1.3×10⁻³ meV².
- Separable potential only. No disorder, no screening by the 2DEG, no realistic gate stack beyond the image series.

## Results

- metal1 (no oxide, 9 geometries × 48/60 orbitals): every symmetric gate-synthesized potential admitted simultaneous q = m = 0 tuning.
- metal2 (4 or 8 nm oxide, 48/60/72 orbitals): all 12 tuned designs reached q = m = b = 0 (residual moments < 10⁻⁹). At 30 nm the stripe ratio fell from ~4×10⁻⁷ (untuned) to 10⁻⁹–10⁻¹² (tuned).
  - Pitch 15 / depth 12: controls agreed between 60 and 72 orbitals (0.0106–0.0114, −0.0012) but were ~2× smaller at 48.
  - Pitch 20 / depth 20: the double-null point already had a small sixth moment (−0.073, −0.015, +0.001 nm⁶ at 48/60/72), so the third control was ill-conditioned and changed sign with truncation.
- Fixed voltages designed without the oxide, then evaluated with it present:

| pitch | oxide | J (µeV) | barrier (meV) | well y | angle | m (nm⁴) | stripe/axial 30 nm |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 15 | none (design) | 0.66 | 1.53 | ±30 | 77.93° | ≈0 | ~3×10⁻¹⁰ |
| 15 | 4 nm | 6.24 | 0.39 | ±24 | 73.85° | −0.20 | 7.3×10⁻⁶ |
| 15 | 8 nm | 9.70 | 0.19 | ±20 | 72.09° | −0.50 | 1.2×10⁻⁵ |
| 20 | 4 nm | 6.37 | 0.39 | ±22 | 73.72° | −0.18 | 5.6×10⁻⁶ |
| 20 | 8 nm | 9.90 | 0.19 | ±20 | 71.98° | −0.46 | 9.8×10⁻⁶ |

- An unmodeled 4–8 nm dielectric raises J ~10–15× and moves the angle 4–6°. Both shape controls push m toward zero (dm/dc₂ ≈ 150 nm⁴ per unit at pitch 15, 4 nm). A linear estimate puts the needed retune at c₂ ≈ +0.0013, inside the tested range. Expect to recalibrate after fabrication (items 5 and 10) rather than transfer design voltages.

Reproduction: next_modal.py stages metal1, metal2. Code metal.py, nextpass.py. Data data/data_metal{1,2}.jsonl.

## Follow-up, 2026-12-19

Item 14 tests the retuning prediction. Two shapes plus angle suppressed stripe power. A center barrier adjustment also restored exchange.
