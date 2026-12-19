# 2. Broad suppression near the quadrupole angle in the sampled spectra

Status: own, unconfirmed. Label: new (record NOT_TOUCHED).

## Observation
- For the original harmonic CI examples, the λ_nar minimum stays within ≤ 1° of θ* from λc = 10 nm to 300 nm, for both Gaussian and OU disorder, with depth ≤ 10⁻³.
- Random kernels with the same symmetry and the same Q-sign pattern shift by 6–25° at short λc (item 1, Controls).

## Initial hypothesis (near θ = 90°, ε = 90° − θ)
- W̃(k n⊥) ≈ p̃₀(k) − ½ε²k² p̃₂(k), where p₀(x) = ∫W dy and p₂(x) = ∫y²W dy.
- The confinement is separable and the transverse motion is close to a Gaussian ground state.
  - p₀(x) is then the change of a Gaussian marginal under a width change. By the heat-equation identity ∂_{σ²}g = ½∂²_x g, this is ∝ g''(x).
  - p₂(x) ∝ g(x).
- Both terms are therefore ∝ k² g̃(k), and one ε cancels them at every k. The residual comes from non-Gaussian transverse structure, non-separability from Coulomb correlation, and O(ε⁴) terms.

## Test of the mechanism
- An anharmonic transverse term x4·(x/ℓ_x)⁴ makes the transverse profile non-Gaussian. For x4 = 0.2–2 meV:
  - Short-λc depth degrades from 10⁻⁴ to 10⁻².
  - The offset becomes −0.3 to −0.8°, the opposite sign to the harmonic cases (+0.05 to +0.9°).
  - The long-λc minimum stays at θ*.
- Direct test on 2026-12-19 (item 7). The common Gaussian approximation missed 38% of p₀ in relative L² norm for the harmonic case at a = 30 nm. Exact broadband cancellation was not observed.
