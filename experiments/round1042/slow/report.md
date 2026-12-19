# What improves when a pulse is slower?

All four clocks pass the relative-error criterion with the fixed carrier correction. Only M and P pass with raw phase. The numbers below are active-window RMS error divided by the absolute total nominal incident shift, in ppm, pooling both polarities. This shift grows by a factor of four across the table. Mean absolute errors can therefore grow even when this measure improves.

| Profile | Raw 360 → 720 → 1440 | Corrected 360 → 720 → 1440 |
|---|---:|---:|
| W | 2053 → 1941 → 1288 | 1148 → 702 → 291 |
| M | 3346 → 2725 → 1171 | 1806 → 886 → 393 |
| P | 4244 → 3470 → 1739 | 1175 → 408 → 83 |
| .414 extended | 175 → 246 → 456 | 530 → 384 → 219 |

The raw .414 relative error increases at every width. The correction increases that profile's absolute RMS from 62 to 189 microtime at width 360, and reduces it from 650 to 312 at width 1440. W's absolute corrected RMS changes from 409 to 415 between extreme widths. Thus the primary criterion by itself cannot establish suppression of absolute timing errors. The [equal-shift follow-up](../../round1044/area/report.md) separates these effects.

[Protocol](protocol.md), full results (`results.log`). The scalar-restored radial simulations use h=1 dt=.0625 and isolated calibrations from R1002 plus R1027 extensions and R1036. Pulse center 1100, amplitude .0031655. A compensating pulse starts at 2230 outside the observation cone. The target is prescribed incident point age. The earlier R982 drives have zero area and different initial preparations. Neither is a test of freely moving clocks. Run score.py using the R417 environment, or regenerate each profile first with simulate.py and arguments l, m, p and 414 separately.
