# Magic shuttling angle of exchange-coupled double quantum dots: logbook

Newest at the bottom. At most 5 lines per entry. Label: new / known but neat / noise.

## 2026-12-18: origin
- Source: draw.py arxiv (cond-mat.mes-hall) → arXiv:2612.28659 (shuttled exchange gates). Paper reports a sharp unexplained minimum of the narrowing length λ_nar(θ) near θ≈82° and states it is not explored.
- Hypothesis: stripes of disorder parallel to motion are not averaged; at long wavelength a stripe = curvature, so δJ ∝ Q_xx sin²θ + Q_yy cos²θ, Q_ij = ½∫r_i r_j W, W = n_T − n_S (Hellmann–Feynman). Magic angle tan²θ* = −Q_yy/Q_xx.
- Record checks: "magic angle tan²θ* = −Q_yy/Q_xx, W = n_T − n_S" NOT_TOUCHED / NOT_TOUCHED; "k⁴ filter from zero moments" NOT_TOUCHED; shuttled-gate suppression NOT_TOUCHED (record), but paper exists.
- Literature: density-difference origin of charge-noise sensitivity known (arXiv:1412.1667, arXiv:0906.4793: (1,1) difference is quadrupolar). Magic-angle rule not found.

## 2026-12-18: first exact-CI test (local, code/dqd.py, code/quick_lnar.py)
- Model: 2D quartic double well along y (a=35 nm, ħω=2.33 meV, m*=0.19, ε_r=11.7, z0=3 nm), 79×115 grid h=2 nm, CI in 24 orbitals.
- J = 0.085 µeV; ∫W = 2e-15; Q_xx = −4.21e-3 nm², Q_yy = +0.1236 nm² → θ* = 79.55°.
- λ_nar(θ) min at 79.50° (0.25° grid) for Gaussian and OU disorder, λc = 10, 30, 100, 300 nm; depth λ_nar(min)/λ_nar(90°) = 1e-4 to 6e-5. λ_nar(90°) = 0.27–0.81 nm, λ_nar(60°) ≈ 9–26 nm.
- Label: new (pending convergence, HF check, controls). Next: Modal sweep 1 (convergence, HF finite difference, geometry, ε_r, x⁴ anharmonicity, detuning bias).

## 2026-12-18: sweep 1 (Modal, code/sweep.py, data/data_sweep1.jsonl, analysis code/analyze1.py)
- Convergence: θ* = 78.29/79.55/79.80/79.74/79.75° for 16/24/32/40/48 orbitals; h = 1.5, 1.0 nm → 79.79°; larger box unchanged. θ* converged to ~0.05°.
- Hellmann–Feynman: finite-difference dJ/dκ vs density quadrupole: ratio 1.006 (xx), 0.998 (yy).
- 30 symmetric geometries (a = 22–44 nm, ħω_x = 1.6–4 meV, ε_r = 6–100, z0 = 1–10 nm, x⁴ term): Q_xx < 0 < Q_yy always; θ* = 69.9–84.6°; J = 7e-4–57 µeV. λ_nar minimum at θ* within 0.05° for Gaussian λc = 300 nm (depth 1e-8–2e-11); within ≤1° and depth 1e-3–1e-5 for λc = 10–30 nm and OU.
- Anharmonic transverse x⁴ (0.2–2 meV): short-λc depth degrades to 1e-2, offset −0.3 to −0.8°; long-λc minimum still at θ*. Detuning bias 1e-3–3e-3 meV/nm: long-λc minimum lifted (depth 0.6–1) and moved to 90° (dipole term).
- Label: new. Next: random-kernel controls, non-interacting limit, finite-L and 1/f noise ratios (sweep 2).

## 2026-12-18: sweep 2 (Modal, code/sweep2.py, data/data_sweep2.jsonl, code/analyze2.py)
- Weak interaction: θ* = 85.13/86.89/89.89° at ε_r = 300/1000/1e6; Q_xx ∝ 1/ε_r. Tilt = Coulomb-correlation effect.
- Random-kernel control (60 kernels): 26 lack a magic angle; λc=300 minimum at θ* (median 0.1–0.3°); λc=10–30 offsets 6–25°, depth 0.06–0.4. Physical+3/10/30% noise: short-λc offset ~1/2–3/4–6°.
- Finite L (a=25, 35): quasistatic slope −2.00 at θ* vs −1 at 0°/45°; ℛ_qs(10 µm) = 1.2e-5 (θ*), 1.3e-4 / 3.4e-5 (90°), 8.7e-3 (0°). 1/f (T=414 ns): ℛ(8 µm) 6.2e-4 (θ*), 7.5e-4 (90°), 1.45e-2 (0°); L(ℛ=1e-2) 0.66 / 0.68 / 11.9 µm (paper HL: — / 0.59 / 8.5 µm).
- Record checks: final claims (magic angle + 1/L², all-wavelength cancellation) NOT_TOUCHED / NOT_TOUCHED. Label: new. Overview items 1–3 added as unconfirmed.
- Next: Q_xy from conveyor-aligned confinement; direct test p₀ ∝ g''; valley/3D effects; expert contact.

## 2026-12-19 extensions
- check.py tilted conveyor / gated curvature prediction / three-dot two noise channels / fourth moment sign reversal each NOT_TOUCHED in both records. Checks estimated seconds each, completed.
- Tests planned at fixed spacing and with rotating confinement, ideal gate perturbations, continuum three-electron CI and direct Fourier minima. Literature restricted to the supplied workspace. Results provisional.
- Modal pilot planned 45 s, check 60 s or completion. Double precision for cancellations.
- Pilot extend.py, 1.73 s worker, J 0.475 µeV. Tilted q positive at 75°, frozen root 78.27°. Known but neat tensor check. Next scan.
- Modal scan planned 120 s, check 60 s or completion. Double precision for cancellations.
- Modal gate planned 90 s, check 45 s or completion. Double precision for cancellations.
- Modal tri0 planned 45 s, check 60 s or completion. Double precision for cancellations.
- scan (104/104) and gate (54/54) completed, no nonfinite fields. code/report.py. Rotating Q roots 73.63–78.29°, diagonal error up to 4.29°. New candidate. Next direct validation.
- gate, 44 orbitals, three slopes vs frozen density roots within 0.012°, two diagonal slopes off by 2.20° for ratio 0.8. New candidate. Test input precision.
- scan, fourth moment sign changes between x4=0 and 0.2 at both cutoffs. Short-wave reversal precedes long-wave reversal. Gaussian marginal curvature model 38% error at x4=0 (44). New candidate. Next refine basis.
- check.py simultaneous projected moments and k^12 stripe power NOT_TOUCHED both.
- tri0 pilot 1.06 s, first two states doublets, 2.16 µeV gap, opposite channel parity. Known but neat. Scan middle gate.
- Modal tri planned 90 s, check 45 s or completion. Double precision for cancellations.
- Modal refine planned 120 s, check 60 s or completion. Double precision for cancellations.
- tri stopped by spin assertion after two saves, failed ordering now logged with eigenvalues and excluded. Noise until converged. Retry from checkpoint.
- Modal tri planned 90 s, check 45 s or completion. Double precision for cancellations.
- refine (34/34) roots confirmed at 32 and 44, frozen direction mismatch below 0.05°. 52 and 60 orbitals both bracket M4 zero at 0.03–0.04 meV. New candidate. Spline predicts ~0.0344–0.0348. Test directly plus fixed 14 nm pitch.
- tri (30/30) two quartet-first cases at 12 orbitals, both recovered at 18 and 24. Mirror symmetry separates splitting and mixing, dipole lifts mixing away from axial. New candidate. Next middle-gate scan at spacing 35.
- Modal tri2 planned 120 s, check 60 s or completion. Double precision for cancellations.
- Modal tuned planned 90 s, check 45 s or completion. Double precision for cancellations.
- tuned 33/33. M4 residual <3e-6 nm⁴, sixth moment varies strongly. At pitch 14 nm roots at half spacing 37.34 and 27.68 nm, none sampled at ratio 1.3. New candidate. 
- tri2 24/24. Signed dipole crosses near −1.8 meV for 35 nm spacing. New candidate. Check mesh and orbital convergence.
- diagnose.py, old F integrated. Nonzero λ, crossover 0.32–19 mm. Known but neat asymptotic correction. Old 10 µm values recovered within 0.1%.
- Modal tri3 planned 90 s, check 45 s or completion. Double precision for cancellations.
- tri3 22/22. Dipole bracket maintained with h=2 and up to 42 orbitals, splitting angle ~70.7°. New candidate. Prediction finite Gaussian noise optimum dipole ≈0.00068 nm at 300 nm, ≈0.0061 at 100 nm. Test at Q angle.
- check.py middle gate simultaneous suppression / pitch misses root / three-slope calibration / crossover each NOT_TOUCHED both records.
- Modal tri4 planned 90 s, check 45 s or completion. Double precision for cancellations.
- Modal pitch planned 80 s, check 40 s or completion. Double precision for cancellations.
- tri4 22/22. PM minimized on sampled grid at D = 0.000680 and 0.00596 nm for 300 and 100 nm. At 300 nm the residual fraction was 0.40059. New candidate. Next test spatial anisotropy.
- pitch 12/12. Both earlier brackets retained with 44 orbitals, positive q for all six repeats at u=1.3. New candidate. Device electrostatics outstanding.
- check.py finite-length-scale shift of the mixing minimum / Gaussian residual fractions 2/5 and 2/7 each NOT_TOUCHED both records.
- code/calibrate.py saved-slope example, definite and deficient-rank controls passed. Known but neat inversion. Gate profiles and frequency sensitivity in findings/5_calibration.md.
- Provisional extensions 4–7 recorded. No new outside papers accessed. Only catalog and local literature context available under workspace boundary. Previous all-wavelength and asymptotic claims narrowed in items 1–3 and knowledge.md.
- Final saved-data checks (seconds), code/verify.py and calibrate.py. All 337 stage records accounted for, two spin exclusions. Mass, occupation, power fractions, angle calibration, pitch signs, tuning and sampled optima passed.
