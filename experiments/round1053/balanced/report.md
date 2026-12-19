# Opposite exposures leave a measurable timing history

The nominal total added age vanishes at the end of the second pulse. Each lobe contributes ±.35611875. Active RMS errors in microtime pool both orders. The .046 correction remains frozen throughout.

| Clock | Corrected 720 | Corrected 1440 | Corrected 2880 | Raw 2880 | Corrected late absolute bias 2880 |
|---|---:|---:|---:|---:|---:|
| W | 563 | 261 | 128 | 656 | 153 |
| M | 764 | 303 | 136 | 407 | 34 |
| P | 476 | 157 | 63 | 691 | 115 |
| Extended .414 | 171 | 161 | 126 | 199 | 66 |

Three profiles meet the halving test. The extended .414 misses, retaining 73% of its shortest-duration error. The pooled late mean absolute bias drops to 17% of the initial value. Individual late biases can rise, including P from 27 to 115 over the last doubling. Corrected RMS range across clocks falls 930 → 483 → 246. At 2880 the [separate response calculation](../../round1052/adiabatic/report.md) predicted all four corrected odd RMS values within 5 microtime. Opposite exposures probe different internal dynamics than one lobe with the same total duration. The observed biases are finite-window effects and do not establish irreversible memory.

[Protocol](protocol.md), results (`results.log`). Run simulate.py on l, m, p and 414 then score.py.
