# A center strip restores exchange after dielectric changes

Own, unconfirmed. New candidate within both check.py records (NOT_TOUCHED). Item 11 supplied the model and fixed patterns. No external fabrication validation.

## What was held fixed

The two separable strip arrays designed without oxide were retained. No full electrode refit was allowed. A 4 or 8 nm oxide was inserted at fixed total depth, with permittivity ratio 1:3. With the oxide present, the two original transverse patterns were adjusted, with the angle recomputed from the second moment. In a second test one additional longitudinal strip centered over the barrier was allowed to vary. The target J = 0.66 µeV approximates both original designs.

At each iteration the fourth and sixth projected moments were driven to zero within the frozen CI subspace. With the extra control, log(J/0.66) was also driven to zero. The potential, orbitals, Coulomb tensor and both CI sectors were then rebuilt at the new settings. Only rebuilt results are quoted. Up to six iterations were allowed. No experimental feedback or automatic extraction of higher moments was modeled.

| Pitch / total depth / oxide (nm) | J after shapes alone (µeV) | Angle after shapes alone | Added center barrier (mV equivalent) | Final angle | Final stripe/axial |
|---|---:|---:|---:|---:|---:|
| 15 / 12 / 4 | 5.93 | 74.50° | 9.236 | 77.31° | 4.15×10⁻¹¹ |
| 15 / 12 / 8 | 9.04 | 72.99° | 12.585 | 76.87° | 5.39×10⁻¹¹ |
| 20 / 20 / 4 | 6.11 | 74.27° | 11.659 | 77.37° | 6.92×10⁻¹² |
| 20 / 20 / 8 | 9.32 | 72.76° | 15.728 | 77.00° | 8.35×10⁻¹² |

Values at 72 orbitals, h = 2 nm and ℓ = 30 nm. Surface perturbations are electron potential energies expressed as equivalent voltage magnitudes, with the sign chosen to raise the barrier. A physical electrode voltage needs the actual device conversion.

- At 60 and 72 orbitals all eight shapes-only tests gave stripe/axial below 5×10⁻¹⁰, down from roughly 10⁻⁵ after insertion at 60 orbitals. Exchange stayed high. At 48 orbitals both 4 nm cases cycled rather than converging. Robustness of the solver at low cutoff is unproven.
- With the extra strip, all eight 60/72 orbital cases reached |J−0.66| < 10⁻⁶ µeV, |m₄| < 4×10⁻⁷ nm⁴ and |m₆| < 4×10⁻⁵ nm⁶ in the rebuilt basis. The barrier correction agreed to within 0.005 mV between cutoffs. The final stripe ratios at 60 orbitals were 7.7–8.9×10⁻¹⁰. Suppression depth and transverse controls remain cutoff dependent.
- Restoring exchange did not restore the original well. Final minima were at |y| = 26–28 nm with barriers of 5.8–9.6 meV, versus 30 nm and 1.53 meV. There is no proof of unique or minimal controls. Screening, intersecting gate layers, disorder, valley coupling and leakage remain outside the model.

Reproduction from code/ with fourth_modal.py stages oxrestore and barfull. See fourth.py, metal.py, data/data_oxrestore.jsonl and data/data_barfull.jsonl. In the final logs entry, u₁ and u₂ multiply 0.01 and 0.001 respectively and are added to cfg.setpoint. In barfull, u₃ gives the added central energy in meV. The final start field is the rebuilt verification.
