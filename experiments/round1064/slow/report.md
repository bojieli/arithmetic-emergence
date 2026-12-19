# Beyond one predicted breathing period

The all-clock pairwise RMS fell from 23.209 at duration 5760 to 13.675 at 11520. R1052 forecast curves give 13.688. Raw disagreement is 65.334. The normalized corrected pairwise value is .00384% of the incident gain of .35611875. The fixed correction worsens the odd RMS for W, M and P individually, while substantially improving extended .414. The pooled improvement is therefore a weak basis for interpreting .046 as a universal coefficient.

| Clock | Raw odd RMS | Corrected odd RMS | Forecast corrected odd RMS | Odd curve mismatch | Late corrected odd |
|---|---:|---:|---:|---:|---:|
| W | 10.32 | 11.32 | 11.95 | .76 | +16.01 |
| M | 9.16 | 10.84 | 12.36 | 1.64 | +15.71 |
| P | 17.73 | 18.86 | 17.26 | 13.33 | +21.80 |
| Extended .414 | 86.44 | 15.89 | 16.03 | .33 | +8.36 |

Values in microtime. P misses the 10 microtime odd curve criterion even though its RMS magnitude is close. All four even tests pass. Numerical time dispersion and the matched isolated lookup remain important. No changes to the deployment rule were made.

[Protocol](protocol.md), measurements (`results.log`), [prior response calculation](../../round1052/adiabatic/report.md).
