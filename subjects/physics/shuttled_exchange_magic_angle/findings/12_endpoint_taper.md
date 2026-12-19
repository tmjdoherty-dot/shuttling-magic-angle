# Spending less time at both ends can lower finite-path gate error

Own, unconfirmed. New candidate. Both check.py records NOT_TOUCHED. The logical π-gate model of item 8 was retained. No independent priority search was made.

## Mechanism and limit

For normalized distance s, normalized time u and fixed L and T, the dwell per distance was set to

    w(s) = du/ds = 1 − a cos(2πs)
    u(s) = s − a sin(2πs)/(2π).

Positive a speeds up both ends. The velocity is (L/T)/w. For frozen splitting noise at longitudinal spatial frequency q, the amplitude filter is ∫₀¹ w(s) exp(iqLs) ds. Integration by parts gives leading boundary amplitude (1−a)(exp(iqL)−1)/(iqL) at fixed nonzero q. Mixing has an extra rotation exp(iπu), preserving the endpoint magnitudes. Two costs follow.

- Zero endpoint dwell requires unbounded peak velocity for this profile. The narrow region around q = 0 is also retained. Its leading splitting power is multiplied by ∫w² = 1+a²/2.
- For any trajectory with fixed kernel and positive normalized time measure, the splitting filter is continuous and equals one at zero wavevector. For the Gaussian spectrum and nonzero quadrupole, some open set near zero has strictly positive integrand. Exact elimination of total splitting variance by path shaping alone is impossible. This does not exclude cancellation of a particular asymptotic term or active reversal of sensitivity.

## Results

Ratios of leading charge infidelity to constant speed at the same angle and duration. Triple dot at splitting null, 36 orbitals, 1/f from 1 Hz to 10 GHz, 10 µeV rms, π rotation, T ≈ 94 ps. Initial and final speeds are finite unless ramped. Ramps start and finish at rest, using a half-cosine velocity multiplier over each end of the time coordinate, renormalized for fixed distance.

| L (nm) | ℓ (nm) | a = −0.5 | a = 0.5 | a = 0.75 | a = 0.75, 5% ramps | a = 0, 5% ramps |
|---:|---:|---:|---:|---:|---:|---:|
| 300 | 30 | 2.50 | 1.07 | 1.79 | 1.47 | 0.98 |
| 300 | 100 | 0.99 | 1.53 | 1.97 | 1.67 | 0.90 |
| 1200 | 30 | 2.22 | 0.43 | 0.38 | 1.28 | 2.56 |
| 1200 | 100 | 2.52 | 0.59 | 0.82 | 0.83 | 1.12 |

- At 1200/30, charge infidelity fell from 7.05×10⁻⁸ to 2.68×10⁻⁸ for a = 0.75. Stochastic SU(2) ratios were 0.381 and 0.375 at h = 2.5/2 nm with 320/640 steps, independent seeds and 4096 draws per cell. The 5% ramped case beat the equally ramped reference by about half, while losing to uniform motion with no ramps.
- At 1200/30, 1% and 10% ramps gave ratios 0.43 and 2.63 relative to uniform motion. The 11π control at a = 0.75 without ramps gave 2.93. Axial π motion gave 0.94 relative to its own uniform speed. The effect depends on rotation, angle and spectrum.
- At 1200/30 the strongest unramped profile implies a peak speed near 51 km/s. These are ideal electronic trajectories. Neither orbital leakage nor conveyor bandwidth, valley physics or acceleration costs were included. A finite-speed test could be performed inside a longer flight with exchange gated on only during the central operation.

Reproduction from code/ with python -m modal run fourth_modal.py --stage edge and python pass4_report.py. Raw data in data/data_edge.jsonl. Profiles and covariance propagation in fourth.py and pulses.py.
