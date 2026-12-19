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

## 2026-12-19, third pass
- check.py simultaneous sixth moment / feedback for drifting quiet point both MIXED own, NOT_TOUCHED papers. Specific mechanisms to be checked.
- check.py finite-time three-dot rotations NOT_TOUCHED both. Electrode double null TOUCHED own, NOT_TOUCHED papers. Electrode implementation as control and extension.
- Plan. Fixed-orbital CI with two independent transverse controls. Test for separate signs of sixth moment on fourth-zero curve. Follow with gate potential control, closed loop and logical propagators.
- Timing file reviewed, Modal profile confirmed. Local record queries and saved-data summaries seconds. Modal pilots estimated 45 s, check by 60 s or completion. Double precision for cancellations, CPU for small matrices.
- Modal thirdpilot estimated 60 s. Check 60 s or completion. Double precision.
- thirdpilot, 2.74 s worker. Gaussian-tapered sixth perturbation nearly collinear with quartic at N=40. Newton step exited search box. Noise. Taper only outside core in third2.
- Modal third2 estimated 110 s. Check 55 s or completion. Double precision.
- Modal pulse0 estimated 60 s. Check 60 s or completion. Double precision.
- third2 16/16, 3.5–29.4 s workers. Sixth bracket at fixed q=m=0 in every truncation, depth and benefit at 30 nm varied. New candidate. Compare finite-wave zeros.
- check.py tapered sixth sign reversal at N=72 NOT_TOUCHED both.
- pulse0 failed Cholesky. Tiny parity leakage in off-diagonal covariance was made antisymmetric without removing even residual. Project onto exact mirror parity before constructing Toeplitz blocks. check.py single sinusoid servo and three Laguerre zeros NOT_TOUCHED both.
- Modal pulse0 estimated 60 s. Check 60 s or completion. Double precision.
- pulse0 retry saved, 3.56 s, local print exception fixed. At 300 nm, 30 nm disorder, Q direction worse than axial for a pi gate. Test longer distances.
- Modal pulse1 estimated 80 s. Check 40 s or completion. Double precision.
- Modal metal1 estimated 85 s. Check 42.5 s or completion. Double precision.
- pulse1 12/12. At 30 nm with temporal noise, mean pi-gate infidelity relative to axial = 1.19 at 300 nm and 0.502 at 1200 nm, back to 1.54 with 11π at 1200 nm. New candidate. Add smooth speed and repeat at fine sampling.
- Modal pulse2 estimated 75 s. Check 37.5 s or completion. Double precision.
- metal1 18/18. All symmetric gap-interpolated Laplace potentials gave simultaneous zeros after tuning. Known in part. Test fixed voltages with geometry errors. Field rms in metal1 records stores mean square.
- pulse2 16/16, 4–5 s. Ramp erased direct gate gain, relative infidelity 1.01 vs 0.49 for constant speed, 30 nm disorder, 1200 nm path. New candidate.
- Modal lock0 estimated 60 s. Check 60 s or completion. Double precision.
- check.py reversal with extra turns and smooth ramps NOT_TOUCHED both. Geometry stability MIXED own, NOT_TOUCHED papers.
- lock0 6.85 s. Updated orbitals with fixed biases shift ideal tilt 0.00027°. Aliases of the segmented sinusoidal probe move it another 0.008°. New candidate. Test nominal offset subtraction.
- Modal lock1 estimated 80 s. Check 40 s or completion. Double precision.
- Modal nodes estimated 100 s. Check 50 s or completion. Double precision.
- lock1 26/26, 6–7 s. Gain sweeps yield smooth shifts. 1 nm extra depth moved J by ~80%. Probe discretization offset 0.008° and 0.065° at nominal 30 nm. Next apply lookup signals in drift test.
- Modal servo estimated 60 s. Check 60 s or completion. Double precision.
- nodes 6/6. Gaussian Laguerre roots v zero moments 1.4–4.8% at 30 nm. One 100 nm ratio was 22.49, Newton failed, total charge roundoff comparable to signal. Retest using sin² identity and enforce zero mass.
- check.py depth perturbation at pitch 15 and probe alias compensation NOT_TOUCHED both. servo 12/12, 0.16–0.30 s. 100 nm probes with 2 kHz noise worse than open loop. New candidate.
- Modal nodes2 estimated 110 s. Check 55 s or completion. Double precision.
- Modal metal2 estimated 110 s. Check 55 s or completion. Double precision.
- nodes2 6/6, 14–49 s. sin² identity removed the 22.49 outlier. Laguerre-node residual / moment-tuned 0.014–0.048 for all (case, ℓ), stable across 60–72 orbitals. New candidate. findings/9.
- metal2 16/16, 5–30 s. All 12 oxide designs triple-tuned. Pitch 20 third control ill-conditioned (sixth moment ~0 at double point). Fixed voltages + unmodeled 4/8 nm oxide: J ×10–15, angle −4 to −6°, m4 −0.2/−0.5. New candidate. findings/11.
- crossover.py (local, 47 s): stripe share of quasistatic variance at Q angle 0.5–12% for 1.2 µm. Asymptotic ratios reached only at 0.1–1 mm. Reproduces pulse1 ratios. pathangle2 (local, ~10 min): finite-path best angle 0.859 vs 0.917 (100 nm, 1.2 µm). New candidate, narrows items 3 and 6. findings/8.
- check.py gate-level limit / Laguerre nodes / dielectric sensitivity each NOT_TOUCHED both.
- findings 8–11 written, overview updated. servo/lock written as findings/10.

## 2026-12-19, pass four
- check.py tapered dwell, Gaussian norm ratio, fixed electrode retuning and differential exchange sensing each NOT_TOUCHED both. Local saved-data checks and record calls estimated seconds each.
- Modal oxpilot estimated 55 s. Double precision for cancellations. Check 60 s or completion.
- oxpilot 28.7 s CPU. Fourth frozen root accurate but rebuilt m6 still -8e-5. Extend to six rebuilds.
- Modal oxrestore estimated 150 s. Double precision for cancellations. Check 75 s or completion.
- Modal edgepilot estimated 55 s. Double precision for cancellations. Check 60 s or completion.
- Modal edge estimated 80 s. Double precision for cancellations. Check 40 s or completion.
- oxrestore 12/12. At halfway 48 and 60 orbital results arriving, final 22–65 s CPU. 60/72 recovered low stripe residuals but J remained 5.93–9.32 µeV. 48 orbital iteration cycled at 4 nm. Test central strip control.
- edgepilot 4.37 s. Positive taper with 4× peak speed cut modeled error to 0.38 at 1200 nm, 30 nm. edge 24/24 fine mesh and counterexamples, checked in flight and at completion. Finite ramps limit gain.
- Modal barpilot estimated 85 s. Double precision for cancellations. Check 42.5 s or completion.
- barpilot 28 s CPU. 9.24 mV equivalent restored J. Start closer to solution.
- Modal barfull estimated 140 s. Double precision for cancellations. Check 70 s or completion.
- Modal gainpilot estimated 55 s. Double precision for cancellations. Check 60 s or completion.
- gainpilot 13.44 s CPU. Bias 0.0042 degrees at 200 microvolts. Check both geometries and orbital counts.
- Modal gainfull estimated 90 s. Double precision for cancellations. Check 45 s or completion.
- barfull, checked in flight. All eight converged to J = 0.66 with m6 below 0.00004. 28�62 s CPU. gainfull slopes and bias sane in flight.
- Modal holdpilot estimated 55 s. Double precision for cancellations. Check 60 s or completion.
- holdpilot 6.46 s. Reproduced 30 nm residual, 60 nm yields 91� worse under incorrect length. Test other bases.
- Modal holdfull estimated 65 s. Double precision for cancellations. Check 32.5 s or completion.
- Modal shotpilot estimated 55 s. Double precision for cancellations. Check 60 s or completion.
- gainfull 12/12. 9�42 s. holdfull 6/6. Mismatch confirmed. shotpilot 1.5 s, weak probe failed tracking.
- Modal shotfull estimated 55 s. Double precision for cancellations. Check 60 s or completion.
- shotfull 20/20. Prediction with 200 µV and interleaved dual phase, 6000 shots, 0.0372 degrees. Scramble fails. Drift within a batch untested.
- check.py tapered finite gates, Gaussian-damped tenth moment, three-node mismatch, center strip and amplified probe each NOT_TOUCHED both.
- Hypothesis: harmonic width broadens effective Gaussian length. Test shifted nodes at 32.74 nm for 30 nm disorder. Existing nodes and hold timings used.
- Modal shift estimated 100 s. Double precision for cancellations. Check 50 s or completion.
- shift 6/6 completed, checked at halfway. Predicted 32.743 nm input lowered 30 nm residual 29–35% in all cases. check.py width correction NOT_TOUCHED both.
- Saved-data pass4_report.py. Gaussian-damped reconstruction gave 0.494% median error at 30 nm, shuffled 96.6%. Old 1.3–540 range incorrect.
- Hamonic et al. Fig. 3c specifies stretched exponent 1.3 and 419 ns, text 423 ns. Test caption model alongside Gaussian, added within-update jitter.
- Modal envelope estimated 55 s. Double precision for cancellations. Check 60 s or completion.
- envelope 20/20. At 6000 shots with the published Fig. 3c decay model, 200 µV gave 0.0398°, extra 1 MHz jitter lost lock. Known but neat shot-noise budget, new candidate response.
- Findings 12–15 provisional. Items 8–11 qualified. Public experimental numbers checked in Hamonic and Connors, entered in knowledge.md. Novelty via check.py only. No independent priority assessment.
- code/pass4_report.py checks saved records, data/pass4_report.txt. All stages in fourth_modal.py with incremental save and restart.
