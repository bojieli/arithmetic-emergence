# Source phase changes the late M−W signal in uniform kinetics

Keep separation 240 and cycle only the M source counter. For each phase the measured rate compares M and W receivers against their respective isolated histories. Excess means the full one-way prediction minus this measurement. Scores (`summary.log`) in ppm from [summary.py](summary.py).

| Shift | Late prediction | Late measured | Pre excess | Post excess | Late excess |
|---:|---:|---:|---:|---:|---:|
| 0 | −54.408 | −70.704 | .619 | 14.872 | 16.297 |
| 1 | −30.599 | −59.682 | 1.000 | 7.745 | 29.083 |
| 2 | −44.624 | −73.749 | .730 | 17.358 | 29.125 |
| 3 | −45.634 | −61.977 | .782 | 8.908 | 16.343 |
| 4 | −29.903 | −66.969 | .978 | 12.962 | 37.065 |

All three [criteria](protocol.md) pass. RMS change of pre-return excess relative to shift zero is .280. Late (900–1072) measured span is 14.067, predicted span 24.504 and excess span 20.769. Mean excess 25.583 is within .461 of the coupled point estimate 26.043. The original unshifted error against that estimate was −9.746. In the earlier post-return window the mean excess is 12.369 against 12.426. These results support phase-sensitive contributions to individual measurements and a phase-averaged return interaction. They do not identify the phase-independent term uniquely. This test uses uniform kinetics and is separate from the axial arithmetic walk.

[R968](../../round968/phase/report.md) tests the centered residuals independently of the mean.
