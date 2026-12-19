# Projected fourth moments explain the sign reversal and permit a second cancellation

Own, unconfirmed. New candidate within the checked record. Both check.py records returned NOT_TOUCHED. Literature coverage was limited to the workspace and the paper catalog. Independent priority and device validation remain open.

## Prediction

- At fixed inversion-symmetric confinement let z = −x sin θ + y cos θ. Define q = ∫z²W/2, m = ∫z⁴W/24 and b = ∫z⁶W/720. The stripe amplitude is −k²q + k⁴m − k⁶b + O(k⁸). At a simple quadrupole root θ₀ and Gaussian disorder of correlation length ℓ, the optimal shift in radians is

  δθ = 5m/(ℓ² q′) + O(ℓ⁻⁴).

- This follows by minimizing ∫S k⁴(q′δθ − k²m)² dk and using ∫k⁶S/∫k⁴S = 5/ℓ². The derivative is taken per radian. For mirror symmetry, q′ = 2(Qxx−Qyy) sin θ₀ cos θ₀ < 0 in the cases tested. The leading shift therefore reverses with m.
- More generally an amplitude kᵖ(A − Bk²) gives A_opt = (2p+1)B/ℓ² and residual power fraction 2/(2p+3) relative to A = 0. Gaussian even moments obey Iⱼ₊₂ = (j+1)Iⱼ/ℓ², giving 1−I²₂ₚ₊₂/(I₂ₚ I₂ₚ₊₄). The 2/7 and 2/5 fractions apply to the double-dot and triple-dot residuals respectively. This is a weighted least-squares identity. It assumes fixed nonzero leading B in the limit. The Gaussian constants do not apply to a spectrum with a long power-law tail.

## Controlled sign change

- The added potential was α(x/ℓx)⁴, ℓx = √[ℏ/(m*ωx)]. At a = 30 nm, 60 orbitals, grid 2 nm, the fourth moment was resolved into x⁴, 6x²y², y⁴ contributions including angular factors and division by 24. Units are nm⁴.

| α in meV | x⁴ | mixed | y⁴ | m | shift at 10 nm | predicted / measured at 100 nm |
|---|---:|---:|---:|---:|---:|---:|
| 0 | −1.4825 | 1.1855 | 0.2362 | −0.06076 | +0.186° | +0.00539° / +0.00529° |
| 0.2 | −0.5207 | 0.5036 | 0.0636 | +0.04646 | −0.298° | −0.00700° / −0.00691° |

- The negative x⁴ contribution weakened faster than the sum of the positive terms. This explains the reversal in the long-wavelength expansion. Higher moments matter at short wavelengths. At 44 orbitals with α = 0.03 meV the shifts were negative at 10 nm and positive at 30 nm. The small negative 10 nm shift became positive at 52 and 60 orbitals. A precise short-wavelength crossing cannot be inferred from a low cutoff.
- The optimal/fixed-root stripe power at 300 nm was 0.28568 and 0.28585 respectively, close to 2/7. At 10 nm and α = 0.2 the ratio was 0.339.
- The proposed pure Gaussian width-change mechanism was tested without fitting amplitudes. A unit Gaussian g was given the second moment of normalized p₂(x)=∫y²W dy. Relative L² errors were computed for p₂ ≈ 2Qyy g and p₀ = ∫W dy ≈ Qxx g″. At 44 orbitals and α = 0 the errors were 1.6% and 38%. The second error remained 38% at 60 orbitals. The simple common Gaussian profile does not explain an exact zero.

## Tuning the fourth moment away

- At each point θ was first set by q = 0. The sign of m changed between α = 0.03 and 0.04 meV for 52 and 60 orbitals. Cubic interpolation using 0.02, 0.03, 0.04, 0.05 and 0.06 meV was followed by independent CI evaluations at the predicted zeros.

| orbitals | grid nm | α tested in meV | θ₀ | m in nm⁴ | stripe / axial at 30 nm |
|---:|---:|---:|---:|---:|---:|
| 52 | 2 | 0.034742268 | 77.843° | −2.86×10⁻⁶ | 2.00×10⁻⁹ |
| 52 | 1.5 | 0.034389823 | 77.826° | −2.92×10⁻⁶ | 1.62×10⁻⁹ |
| 60 | 2 | 0.034782149 | 77.842° | −2.39×10⁻⁶ | 8.09×10⁻¹⁰ |

- If both moments vanish exactly, stripe power is O(k¹²) rather than the usual k⁸ at a quadrupole zero. In the 60-orbital harmonic control the same 30 nm ratio was 7.55×10⁻⁵. The tiny ratios refer only to the long-path stripe term. The sixth moment changed from 0.051 to 0.0016 nm⁶ between 52 and 60 orbitals at their respective tunings. The precise depth is unresolved. The robust observation is the bracketed sign change.
- Reproduction via code/extend_modal.py stages scan, refine and tuned. Saved data/data_{scan,refine,tuned}.jsonl. code/report.py and refined.py summarize the scans. Gaussian line integration used 251 points up to 10/ℓ with local angular minimization within 4° of the predicted root.
