# Predicting the quiet direction from exchange slopes

Own, unconfirmed. New candidate within the checked record. Both check.py records returned NOT_TOUCHED. Literature coverage was limited to the workspace and the paper catalog. Independent priority and device validation remain open.

## Measurement protocol

1. At a fixed layout, symmetric operating point and calibrated exchange J, the spatial energy change per gate voltage must be determined independently. For a virtual gate, write δV = δκ (x cos φ + y sin φ)²/2 in the electron plane. A spatially constant contribution drops out. A gradient drops out to first order only if the response dipole vanishes.
2. Exchange is measured at ±δκ. The central slope Sφ = (J₊−J₋)/(2δκ) is estimated. Sign and energy units must be retained. Step halving and a repeated baseline can be used to detect nonlinearity and drift.
3. For mirror symmetry, Qxx = S₀ and Qyy = S₉₀ suffice. With only inversion symmetry, Qxy = S₄₅ − (S₀ + S₉₀)/2 is also needed. The fixed-layout roots follow from item 4. In a rotating layout the measurement must be repeated as the lag changes.
4. An independent check is available using one gate that adds curvature normal to motion. Its slope is q itself. A zero can be bracketed by changing lag and remeasuring this slope, without reconstructing the tensor. At motion angle 75° the test gate is at 165°.
5. For general gates the row mapping (Qxx,Qyy,Qxy) to dJ/dV_gate is (dKxx,dKyy,2dKxy)/dV_gate. A full-rank calibrated mapping is required to infer the tensor. Slopes with unknown gate profiles, barrier changes beyond quadratic order or moving dot centers can give biased answers. An independent fourth profile tests this approximation.

## Simulated check at 75°, a = 30 nm

- The confining potential was perturbed by ±2×10⁻⁵ meV/nm² and the orbitals and CI states were recomputed for each sign. Units of q are nm². All angles below are frozen roots in degrees at 44 orbitals.

| frequency ratio | density | two slopes assuming Qxy = 0 | three slopes | q from density | held-out slope |
|---|---:|---:|---:|---:|---:|
| 0.8 | 75.221 | 77.419 | 75.222 | 0.001857 | 0.001848 |
| 1.0 | 76.989 | 76.999 | 77.000 | 0.011995 | 0.012048 |
| 1.2 | 78.256 | 76.769 | 78.264 | 0.012541 | 0.012559 |

- Three-slope errors were below 0.046° at 32 orbitals. The held-out 0.8 slope at 32 orbitals was 0.00177 versus 0.00217 from the density. A small angular error need not imply high relative accuracy near a zero.
- For independent equal errors σJ per signed mean, σS = σJ/(√2 δκ). At a simple root |dq/dθ| = 2√(−det Q) per radian. With s = sin θ, c = cos θ the noise multiplier for q is the norm of (s²+sc,c²+sc,−2sc) for three independent slopes or (s²,c²) for two with mirror symmetry.
- To reach 0.1° statistical precision, the allowed σJ/h_Planck was estimated as 4.3, 4.1 and 1.9 kHz respectively, using two slopes in the isotropic case. This excludes gate-map errors, drift and truncation. No experimental precision is assumed.

## Reproduction
- code/extend_modal.py stage gate, data/data_gate.jsonl, code/report.py and diagnose.py. code/calibrate.py implements weighted least squares and uncertainty propagation. The example uses simulated slopes. Rank-deficient and positive-definite controls were included.
