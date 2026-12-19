# Do the two local corrections give the same elapsed time?

For each [R1206 launch](../../round1206/local/protocol.md), compare two different harmonics at the **same pair of endpoints**. Each phase gives an age by inversion of its own resting calibration. Define a differential error as the second elapsed age minus the first, divided by the reference proper interval. We also require each age separately to agree with the reference. The 500 ppm tolerance is an experimental benchmark. These comparisons reanalyze existing data.

| Preparation | First maximum | Second maximum | Pair maximum | Intervals failing any test |
|---|---:|---:|---:|---:|
| Rigid shape | 1900.58 | 586.47 | 2077.25 | 23393 |
| Correct both resting and moving velocities | 411.81 | 45.34 | 382.79 | 0 |
| Correct moving velocity only | 1838.32 | 509.84 | 2121.45 | 22606 |
| Local expansion with original rest calibration | 349.86 | 94.82 | 370.76 | 0 |

These maxima are absolute ppm at h=1/32, width 12 and peak amplitude .00920815. All 45,753 overlapping intervals cover at least 20 units of proper time through laboratory time 60. In the rigid case 3,180 intervals fail only the pair test. Maxima occur at different endpoints. The independent R1203 rigid simulation differs in pair peak by less than .000003 ppm on this grid. Switching the inverse interpolation to ordinary cubic splines changed interval differences by at most .067 ppm here.

At h=1/16 both successful methods also pass at widths 18 and 24 and at 1/64 amplitude with width 12. At width 8 their pair maxima rise to 1,421 and 1,153 ppm respectively. At four times the amplitude with width 12, the corresponding values are 981 and 932 ppm. These failures involve the first harmonic at small width and the second at large amplitude. The moving-only correction can change the initial sense of an error without ensuring agreement.

The local launch still specifies speed, phase, frequency, profile derivatives and the path of the observer. The second method preserves the original rest calibration but uses the transformed rest time at each location analytically. Neither provides a physical acceleration mechanism.

Run ../../round408/clocks/.venv/bin/python compare.py here after R1206. [Protocol](protocol.md) · All results (`pairs.csv`) · [Scoring](compare.py).
