# Stationary age test after three pulses

Both pooled improvement criteria pass. Five of six corrected late means exceed the absolute tolerance of 100 microtime. No post-pulse alignment was applied. The free point reference is zero after 707 for both polarities. Late means use frames 992–1072 and the same isolated calibration for either sign.

| Clock | Pair raw → corrected | Inverse raw → corrected | Corrected average | Corrected half-difference |
|---|---:|---:|---:|---:|
| W |−140 → −23|151 → 165|71|−94|
| M |628 → 580|1126 → 583|582|−1|
| P |−599 → 814|2474 → 429|621|193|

Signed mean RMS drops from 1168 to 509 microtime and M−W or P−W difference RMS drops from 1337 to 572. The large improvement for P on inverse pulses drives the pooled gain. On W and M alone both halving criteria fail. Fixed and tracked outputs agree within .001 microtime. The peak free excursion is 227832 microtime. The single worst corrected error is .36% of that excursion, or about .79 ppm of elapsed time at the window midpoint.

The pulse has zero free integrated area. These finite bodies can perturb the field they sample. A residual here need not indicate that their response to identical local conditions differs. [Follow-up](../../round979/memory/report.md) separates the late drift and accumulator formula. [Frozen protocol](protocol.md), full output (`latest.log`), [replay](../../round938/triple/replay.sh).
