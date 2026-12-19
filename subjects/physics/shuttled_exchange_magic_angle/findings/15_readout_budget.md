# A stronger probe relaxes the exchange readout requirement

Own, unconfirmed. New candidate within both check.py records (NOT_TOUCHED). The experimental data below are benchmarks. The proposed lock has not been demonstrated.

## Measurement budget

[Hamonic et al., Nature Electronics, Fig. 3c](https://www.nature.com/articles/s41928-026-01654-9) report 68 MHz exchange, 80.7% visibility and 100 µs readout integration. A decay time of 419 ns with exponent 1.3 is given in the caption and 423 ns in the main text. The caption parameters were used for the main estimate. A Gaussian approximation at 423 ns was also tested. The nominal simulated 15 nm device has about 159 MHz exchange, so these parameters cannot be assumed to transfer.

For binary measurements of an exchange fringe at quadrature with visibility V and contrast C = V exp[−(t/T₂*)^α], the ideal small-signal standard deviation of the half-difference (f₊−f₋)/2 is 1/(2πt C √N), with N total shots divided equally between signs. This follows from Bernoulli variance 1/4 at the midpoint and slope πtC. With readout overhead dominant, t = T₂* α^(−1/α) maximizes sensitivity per shot. For unknown phase, sampling both sine and cosine quadratures costs approximately twice as many shots near low contrast.

- Caption model, t = 342 ns. At 0.5 kHz rms, 6.18 million ideal known-phase shots would require 618 s of readout alone. The Gaussian approximation gives 473 s. The previous millisecond timing inference is withdrawn.
- [Connors et al., Nature Communications, Methods](https://www.nature.com/articles/s41467-022-28519-x) used 6–10 µs integration at >95.6% average readout fidelity in Si/SiGe. Individual exchange oscillation traces were collected approximately once per second. A faster detector helps, but detector fidelity alone gives no equivalent exchange precision. The parameters of these two systems were not combined.
- With a 40-fold slope, the same angular precision tolerates 20 kHz rms. The nominal dual-quadrature estimate is 0.77 s of integration per update under the caption model. Preparation, pulse settling, reset and analysis add time. The 6000-shot test below uses 0.6 s of integration and need not reach exactly 20 kHz.

## Simulated response and tracking

In the homogeneous electrostatics model of item 10, ±5 to ±400 µV probe patterns were applied to the two-electron Hamiltonian. At the linear probe zero and ±0.25° the exchange half-difference was calculated by rediagonalization in the same basis. The zero shift was estimated by local intercept and slope. This calibration is for the no-oxide model, independent of item 14.

- At ±200 µV the slope at nominal 15 nm pitch was 394 kHz/° versus 9.84 kHz/° at ±5 µV. The largest estimated extra zero shift was 0.00419° over 15 and 20 nm pitches, gain 0.9, 1, 1.1 and 60/72 orbitals. At ±400 µV it reached 0.01673°. Tile bias remains separate.
- At each update, two signs and two analysis phases were simulated with 1500 binary shots per setting. The argument of the product of one complex fringe with the conjugate of the other removed a shared random phase. The half-difference estimate was divided by the nominal slope. Nominal tile and probe offsets were corrected. Feedback gain 0.4 was used with 0.5° maximum step. No acquisition from a remote initial angle was assumed.
- The item 10 gain drift was retained for 512 trajectories of 800 updates, discarding the first 30. A 200-update sinusoidal period implies at least 120 s for the 6000-shot case. The simulated drift is indexed by updates, not measured in a laboratory. Results for different shot budgets do not hold drift per second fixed.

| Probe amplitude | RMS angle error | With extra 0.5 MHz jitter | With extra 1 MHz jitter |
|---|---:|---:|---:|
| Fixed | 0.291° | 0.291° | 0.291° |
| 100 µV | 0.063° | 0.107° | 0.587° |
| 200 µV | 0.040° | 0.059° | 0.581° |
| 400 µV | 0.031° | 0.038° | 1.216° |

Extra independent Gaussian frequency jitter σ was modeled as a contrast factor exp[−(2πtσ)²/2], in addition to the measured envelope. No such added jitter is claimed for either experiment. The 200 µV lock at zero added jitter gave 0.065° with a 20 kHz systematic half-difference offset. Shuffled readings and a single unreferenced quadrature both lost lock. The 5 µV lock also failed at 6000 shots. Failed-lock magnitudes are illustrative because the response model was linearized locally. Relative phase drift between signs, correlated shot noise and actuator bandwidth are unresolved.

A bench test would interleave both signs and phases, measure the half-difference scatter versus averaging time, and compare the probe zero at several amplitudes. A useful target is below 20 kHz rms at 200 µV before substantial drift. A fixed operating point and an amplitude sweep are needed to distinguish gain from systematic shift.

Reproduction in code/fourth.py and fourth_modal.py, stages gainfull, shotfull (Gaussian), envelope (caption and jitter). Files in data/data_*.jsonl and data/pass4_report.txt.
