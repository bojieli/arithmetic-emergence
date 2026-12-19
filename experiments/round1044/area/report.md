# The same integrated shift spread over a longer time

For a nominal gain ±.35611875, the active-window absolute RMS decreases monotonically and by more than half for each corrected clock. The raw phase of the .414 preparation shows the opposite trend. The correction improves that profile only at the greatest width.

| Clock | Raw 360 → 720 → 1440 | Corrected 360 → 720 → 1440 |
|---|---:|---:|
| W | 731 → 691 → 459 | 409 → 250 → 104 |
| M | 1192 → 970 → 417 | 643 → 315 → 140 |
| P | 1511 → 1236 → 619 | 419 → 145 → 32 |
| .414 extended | 62 → 88 → 162 | 189 → 137 → 78 |

Entries in microtime. Both signs pooled. At width 1440, the odd corrected RMS values are 104, 140, 31 and 78. R1042 divided by four gives 104, 140, 29 and 78. The even part is usually much smaller, though for P it contributes 8.4 microtime in the equal-area run. The .414 case has the widest spatial extent and a separate extended taper. No evidence here establishes a common limiting error law for arbitrary waveforms.

[Protocol](protocol.md), results (`results.log`). Run score.py in this folder using the R417 relational environment. Width 360 links to R1042. Widths 720 and 1440 are fresh simulations. The pulse center stays fixed as the start time moves. R1047 examines a later center and longer duration.

Full curve comparison (`compare.log`) reveals a limitation hidden by similar RMS magnitudes. The corrected odd curve at width 1440 differs from scaled R1042 by 11.90 microtime for P, 38% of its RMS. The scaled even discrepancy is 8.97 microtime. R1050 checks the isolated lookup resolution. The other profiles have below 0.5% relative discrepancy in the corrected odd curve.
