# Doubling the duration again improves agreement

The six-pair active RMS in microtime falls from 37.106 at width 2880 to 23.209 at 5760 with the fixed .046 rule. Raw disagreement falls from 249.106 to 84.039. Removing the R1052 carrier step estimate changes the latter pair of scores to 22.796 and 83.604 respectively. The previous duration used the same onset and incident age gain. The ratio of the new corrected pairwise error to that gain is .00652%.

| Clock | Raw RMS | Corrected RMS | Previous corrected | Corrected odd forecast | Corrected odd measured |
|---|---:|---:|---:|---:|---:|
| W | 37.43 | 14.47 | 27.04 | 13.93 | 14.47 |
| M | 10.41 | 12.75 | 25.24 | 14.14 | 12.74 |
| P | 21.37 | 21.31 | 28.69 | 13.04 | 19.57 |
| Extended .414 | 112.90 | 40.60 | 52.69 | 40.08 | 40.60 |

All four corrected errors fall with duration, but the same-duration correction harms M and contributes very little for P. The secondary forecast including table interpolation predicts P odd 17.93 and even 8.50 against 19.57 and 8.43. Its odd waveform still misses by RMS 7.58. The extended profile's raw late response reverses sign. The late corrected odd mean is +3.90 against +5.13 predicted.

Retrospective pairwise optimization gives .049469 common, RMS 22.504, or 21.860 with four coefficients. This is compatible with a useful shared calibration over these pulses and leaves room for profile dependence. The simulations use radial symmetry, matched isolation, and a fixed propagation law.

[Protocol](protocol.md), scores (`results.log`), secondary forecasts (`forecast.log`), retrospective fits (`pair.log`). Run simulate.py on l, m, p and 414, then score.py and pair.py. Run validate.py from R1052 for forecast diagnostics.
