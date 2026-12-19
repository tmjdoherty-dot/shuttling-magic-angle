# A sinusoidal gate probe can lock the quiet angle under drift, if readout noise is below ~0.5 kHz

Own, unconfirmed. New candidate within the checked record (feedback idea MIXED own / NOT_TOUCHED papers; single-sinusoid servo and alias compensation NOT_TOUCHED both).

## Signal

- Apply a gate-tile pattern approximating cos(k₀z), z normal to the motion, k₀ = √5/ℓ, as ±5 µV swings. The half-difference of J is ∝ ∫W cos(k₀z). It vanishes where the stripe spectrum has a node near the optimum. The tile probe was the exact half-space Laplace harmonic sum of the sampled grid (pitch 15 or 20 nm, gap 3 nm).
- At the designed point (60 orbitals, Laplace-synthesized well, item 11) the slopes were 9.84 kHz/° (pitch 15, 30 nm probe), 2.18 kHz/° (pitch 15, 100 nm), 5.42 and 1.89 kHz/° (pitch 20). The nonlinear central difference of the actual CI J at the predicted lock was zero to < 0.0005° equivalent.
- Tile aliasing offsets the probe zero from the power optimum by 0.008° (pitch 15) and 0.066° (pitch 20) at 30 nm. The offset is nearly constant over gain 0.9–1.1, so a lookup subtraction works.

## Drift sensitivity

- Transverse gain ±10% moved the optimum by about ±0.7°. Depth ±1 nm moved it by ~0.7° and changed J by ~2× (0.34 and 1.18 µeV vs 0.66). Gap ±1 nm moved it by only 0.01°.
- The cancellation is sharp. At gain 0.9 the stripe power at the frozen angle was 0.012 of axial, against 4×10⁻⁷ at the re-optimized angle.

## Closed loop

- 512 simulated devices, 800 steps, gain drift = 6% sinusoid + AR(1) walk, gain 0.4 integral update, clipped. RMS angle error after the first 30 steps:

| probe | readout noise | open loop | closed | bias-corrected | shuffled-readout control |
|---|---:|---:|---:|---:|---:|
| 15 nm pitch, 30 nm | 0.05 kHz | 0.291° | 0.029° | 0.028° | 1.58° |
| 15 nm pitch, 30 nm | 0.5 kHz | 0.291° | 0.039° | 0.038° | 1.58° |
| 15 nm pitch, 30 nm | 2 kHz | 0.291° | 0.106° | 0.106° | 1.58° |
| 15 nm pitch, 100 nm | 2 kHz | 0.293° | 0.414° | 0.414° | 1.58° |
| 20 nm pitch, 30 nm | 0.05 kHz | 0.294° | 0.071° | 0.029° | 1.57° |

- With a quadratic penalty, 0.291° → 0.038° lowers mean stripe power ~60×. The 100 nm probe has a ~4.5× weaker slope and makes things worse than open loop at 2 kHz. Pitch 20 needs the alias correction. Shuffling readouts between devices destroys the lock, confirming that the signal carries the information.
- Timing correction in item 15. Hundreds of seconds of readout alone were estimated for the original probe under one experimental benchmark. Given item 8, the lock matters for long-path shuttling.

Reproduction: next_modal.py stages lock0, lock1, servo. Code tracking.py, servo.py. Data data/data_{lock0,lock1,servo}.jsonl.

## Follow-up, 2026-12-19

Item 15 separates detector integration from exchange precision. The 0.5 kHz figure depends on probe amplitude. Increased amplitude was tested against probe bias.
