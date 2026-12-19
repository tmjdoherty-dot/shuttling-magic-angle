# 3. At the magic angle, quasistatic narrowing shows a finite 1/L² regime; under 1/f noise the gain over axial shuttling is small

Status: own, unconfirmed. Original inverse-square claim narrowed to a finite-range approximation (record NOT_TOUCHED). The 1/f comparison is a check against arXiv:2612.28659.

## Method
- Projected spectrum F(k∥) = ∫dk⊥/(2π) S_V|W̃|²(k∥ n + k⊥ n⊥), computed on a 361-point k∥ grid (code/sweep2.py, run_C).
- Quasistatic noise ratio: ℛ(L) = ∫F sinc²(k∥L/2) / ∫F.
- 1/f noise ratio: ℛ(v) = ∫F G(v k∥) / [∫F · G(0)], with G(Ω) = ∫dω ω⁻¹[sinc²((ω−Ω)T/2) + sinc²((ω+Ω)T/2)].
  - T = 414 ns, ω from 2π·1 Hz to 2π·10 GHz.
  - L = vT, v = 0.01–100 nm/ns.
- Geometries: a = 25 nm (J = 4.4 µeV, θ* = 73.1°) and a = 35 nm (θ* = 79.8°). Disorder: Gaussian and OU, λc = 30 nm.

## Results (a = 25 nm, Gaussian; the other cases are similar, see logbook)
| θ | qs slope d ln ℛ/d ln L at 1–10 µm | qs ℛ(10 µm) | 1/f ℛ(8 µm) | 1/f L for ℛ = 10⁻² |
|---|---|---|---|---|
| 0° | −1.00 | 8.7×10⁻³ | 1.45×10⁻² | 11.9 µm |
| 45° | −1.00 | — | — | 3.5 µm |
| 60° | −1.03 to −1.25 | — | — | 1.16 µm |
| θ* = 73.1° | **−2.00** | **1.2×10⁻⁵** | 6.2×10⁻⁴ | 0.66 µm |
| 90° | −1.05 to −1.36 | 1.3×10⁻⁴ | 7.5×10⁻⁴ | 0.68 µm |

- Over the sampled micrometre range at θ*, ℛ_qs ≈ (λ₂/L)² with λ₂ ≈ 29–35 nm in all four cases. The 1/L term is suppressed by the depth factor of item 1.
- Under 1/f noise, time-varying fluctuators set a floor that the spatial structure cannot cancel.
  - θ* beats 90° by only 15–20%.
  - θ* beats transverse shuttling (0°) by about 20× in ℛ and 18× in distance.
- Cross-check with arXiv:2612.28659 (Heitler–London, different potential), distance for ℛ = 10⁻²: transverse 8.5 µm (theirs) vs 11.9 µm (here); longitudinal 0.59 µm vs 0.68 µm.

## Practical reading
- In the two-lane lag scheme of arXiv:2612.28659, θ → 90° needs an unbounded lag. θ* = 70–80° implies a finite lag-to-pitch ratio (tan θ* ≈ 2.75–5.67). Reachability depends on spacing and confinement.
- Caveat: in that scheme the dot confinement ellipses follow the conveyor direction, not the interdot axis. The cross term and fixed-pitch condition were tested in item 4.

## Asymptotic correction, 2026-12-19

- From sinc²(qL/2) = 2(1−cos qL)/(qL)², subtract F(0) before expanding. With C = ∫F dq/(2π), the result is ℛ = λ/L + B/L² + o(L⁻²), λ = F(0)/C, B = 2∫[F(q)−F(0)] dq/(2π C q²). The subtracted integrand is integrable for the smooth even spectra tested.
- Every saved quadrupole-angle example has λ > 0. For a = 25, 35 nm the crossover B/λ was estimated at 6.78, 19.4 mm for Gaussian and 0.322, 2.70 mm for OU disorder respectively. Those are model extrapolations. The old 10 µm ratios were reproduced by the two terms to within 0.1% in all four cases.
- code/diagnose.py crossover() integrates data/data_sweep2.jsonl, taking F negligible above the recorded cutoff and retaining the constant subtraction in the tail. Small numerical differences in the residual can move the crossover substantially.
- Label corrected to a finite-range observation. check.py returned NOT_TOUCHED for the crossover claim in both records. The asymptotic decomposition follows directly from the window identity.

## Qualification, 2026-12-19 (third pass)

- The power ratios here are for the infinite-path stripe term. For 0.3–1.2 µm paths the uncancelled finite-path term dominates and gate-error gains are at most ~2× (findings/8_gate_level_limit.md).
