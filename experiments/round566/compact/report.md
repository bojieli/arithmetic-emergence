# R566 · Absolute phase alignment and source geometry constrain transfer

A nonlinear response model recovered all five new hidden pairs at D260 using only the raw dipole and quadrupole of one labeled internal counter at a known time. At D300, **every transferred estimator failed all five new pairs**. The successful D260 reconstruction needs a calibration matched to geometry and clock phase.

## Blind protocol

Eleven known R563 calibration records fit a quadratic response at each measurement time and radius using reflection symmetry. Write S=(L+R)/2 and D=(R−L)/2. The even polynomial uses nine real basis functions, a constant, two S components and all six quadratic terms internal to S or D. The odd polynomial uses both D components and all four products of S and D components. R563 waveforms provide the calibration, including its five previously hidden sources. New D260 and D300 pairs were independent, with a fresh OS-random nonce commitment at each separation.

Blind input consists of real angular moments at j=0. No rate, motion or target labels enter either forecast. The direct least-squares method fits undifferenced observations. The independent geometry agent's primary method uses first differences at r20 over t800–807. Predictions use R561's j0 timing formula. Gates are maximum complex error below .02 and absolute timing error below .025 ppm for each case. Both sets of forecasts and measured data are retained, with SHA256 digests and independent replay.

## D260, matched template

| Estimator for raw counter 0 | Maximum amplitude error | Maximum timing error ppm | Passes |
|---|---:|---:|---:|
| Direct t400, r20 and r40 | .000536 | .000304 | 5/5 |
| Direct t400–401, r20 and r40 | .000590 | .000275 | 5/5 |
| Direct t400–401, r20 alone | .001378 | .000760 | 5/5 |
| Differenced t800–807, r20 | .000872 | .000545 | 5/5 |
| Differenced t1050–1057, r20 | .001158 | .000593 | 5/5 |
| Direct t800, r20 and r40 | .018335 | .006390 | 5/5 |
| Direct t400–415 template, actual start t401 | 1.38769 | 1.15703 | 0/5 |
| Extrapolated template t800–807, r20 | .37004 | .18098 | 0/5 |

A single time at both radii supplies four angular coefficients for four real unknowns. Its apparent success on these five inputs does not establish global uniqueness. Each harmonic requires a spherical readout. This setup also assumes a labeled row, known counter, source types, orientation, timing and spatial center. With a one-frame alignment error the old response can lead the solver outside the known prior. The extrapolated template used a separate autoregression on earlier calibration history. Details are in ../projection.

## D300, unchanged D260 template

The new [D300 trial](far/protocol.md) released only single-preparation scalar angular records. It supplied no new waveform calibration. A 40-unit observation delay tested the light-travel-time difference. Scaling the differenced measurements by 300/260 additionally tested inverse distance. An archived D300 zero-exterior timing control was available for a separate baseline adjustment.

| Estimator | Maximum amplitude error | Timing RMS error ppm | Passes |
|---|---:|---:|---:|
| Raw t400–401, direct | 2.791 | 3.757 | 0/5 |
| Raw t800–807, r20 differenced | 2.658 | 4.445 | 0/5 |
| Same template, 40-unit delay and amplitude scaling | 8.219 | 51.101 | 0/5 |
| Variance t800–807, r20 differenced | 1.709 | .682 | 0/5 |
| Intensity t800–807, r20 differenced | 1.531 | .421 | 0/5 |

The raw r20 primary inferred at least one amplitude outside its [.3,1.1] modulus support for each case. Large errors are diagnostics of unconstrained inversion outside its calibration regime. No combination of the 90 recorded settings passed both amplitude and timing gates jointly in any of the five cases. The settings are highly dependent. Post hoc clipping did not repair the selected primary raw estimate. Even supplying the true amplitudes and substituting the D300 zero-exterior timing baseline for the D260 baseline leaves the old response off by −.184 to −.692 ppm. Transfer fails in the timing model as well as the inferred inputs. This test cannot tell whether a geometry-specific wave solver would succeed without new observed templates.

## Checks and limitations

Both blind payloads replay exactly. The initial D300 protocol was subsequently extended before blind retrieval to enumerate the control variants. far/protocol.initial.md reproduces the earlier digest in ../projection/far_method.sha256, and far/protocol.md matches the forecast-stage digest. The projection code was unchanged. Run verify.py from this directory or far/ with the round417 relational Python environment. Each produces the full per-case scores.csv and verification.txt. The R88 aperture affects comparisons. For example, case 3 at D260 changes sign between shells 88 and 96. This work concerns transfer of a particular measurement model on a known grid, not a universal theory of time.
