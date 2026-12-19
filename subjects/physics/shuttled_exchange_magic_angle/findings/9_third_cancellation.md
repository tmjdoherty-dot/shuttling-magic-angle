# A third moment null exists robustly. Finite-wavelength node tuning beats moment tuning

Own, unconfirmed. New candidate within the checked record (sixth moment MIXED own / NOT_TOUCHED papers; Laguerre node tuning NOT_TOUCHED both). Applies only to the infinite-path stripe term (see item 8).

## Sixth moment

- Double dot, a = 30 nm, quartic shape x⁴ plus a tapered sixth shape u⁶/(1+(u/4.5)¹²) (third2). With the angle fixed at the quadrupole root, Newton tuning zeroed the projected fourth and sixth moments (m = b = 0) in all 16 truncations (40–72 orbitals, h = 2 and 1.5 nm, base quartic 0.025 and 0.035 meV).
- Robust: stepping the sixth control ±0.25 units along the m = 0 curve gave opposite signs of b in every truncation (e.g. ±0.011 nm⁶ at 60 orbitals, ±0.014 at 72).
- Not robust: depth. The 30 nm stripe gain from adding b = 0 ranged from 0.473× to 555× including two losses (corrected in item 13). The control values changed by up to ~10× between truncations. The leftover eighth moment changed sign across truncations (−1.4 to +2.8 nm⁸). At 10 nm the triple null was worse than the double null in 6 of 16 cases.

## Finite-wavelength tuning (nodes2)

- For Gaussian disorder of length ℓ, the residual stripe power is ∫e^{−k²ℓ²/2}|F(k)|²dk. With F ∝ k⁴ near zero, three free parameters (angle plus two shape controls) can zero F at the three roots of the generalized Laguerre polynomial L₃^{(1.5)} mapped to k = √(2x)/ℓ. The F evaluation used the real-space sin² identity with exact zero mass, which removed the round-off failure of the first attempt (one 22.5 ratio in nodes).
- Starting from the moment-tuned point, all 18 (case, ℓ) solves converged (|f| < 5×10⁻¹³). Residual power relative to the moment-tuned point:

| case | ℓ = 30 nm | 60 nm | 100 nm |
|---|---:|---:|---:|
| 60 orb, 0.035 | 0.0144 | 0.0179 | 0.0204 |
| 60 orb, 0.025 | 0.0149 | 0.0181 | 0.0205 |
| 64 orb, 0.035 | 0.0276 | 0.0218 | 0.0220 |
| 64 orb, 0.025 | 0.0272 | 0.0217 | 0.0220 |
| 72 orb, 0.035 | 0.0361 | 0.0248 | 0.0235 |
| 72 orb, 0.025 | 0.0478 | 0.0276 | 0.0243 |

- The ratio spans ~1/21–1/70 after separate tuning in each truncation, even though the absolute moment-tuned residual changes by 10²–10³. The tuned angle stays within 77.86–77.92°. Matching the null to the disorder spectrum is a better use of a third knob than nulling the next moment.

Reproduction: next_modal.py stages thirdpilot, third2, nodes, nodes2. Code nextpass.py, nodes.py. Data data/data_{third2,nodes,nodes2}.jsonl.

## Follow-up, 2026-12-19

Item 13 reconstructs the corrected gain range. Transferring fixed controls to a different length or orbital basis could reverse the gain.
