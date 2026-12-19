# Can six calibrated clock readings agree under one incident field?

Yes, for a selected four-pulse history. Each preparation runs separately in the 25-label radial model. Both rhythms are read using the field and its velocity, then calibrated from independent undisturbed records. The [protocol](protocol.md) fixes the thresholds and schedules. The two delays come from [linear response](../../round1257/predict/report.md) at the two extreme amplitudes. Averaging the pulse with a copy delayed by 266 and averaging that result with a copy delayed by 510 produces four equal contributions. The predicted final time shift remains ±5.12.

| Pulse starts | Individual ppm | Pair ppm | Individual age | Pair age |
|---|---:|---:|---:|---:|
| 0, 266 | 361.25 | 580.14 | .06244 | .08148 |
| 0, 360 | 570.50 | 766.61 | .09466 | .09741 |
| 0, 510 | 1761.76 | 1825.89 | .18195 | .22380 |
| 0, 266, 510, 776 | 329.72 | 474.84 | .02702 | .04077 |

Each column takes a separate absolute maximum at h=.5 through 3072 across both signs, using six readings or 15 pairs. At h=1 the four pulses gave 477.61 ppm and .03919 maximum pair age. The minimum radius-24 retained fraction across both grids was .5438 and minimum relative detector amplitude .1201. All double pulses failed the joint criteria on both grids. Full scores (`scores.csv`) include the late window.

After the initial comparison, we halved spatial and time steps together again for the four pulses. At h=.25 the maximum pair error was 473.78 ppm and maximum age difference .04115. The [audit](audit.py) accumulates phase from adjacent complex products and examines every eligible sampled interval, over 18 million overlapping intervals per sign per mesh. At h=.5 it reproduced the shorter secant search within .0001 ppm. Audit rows (`audit.txt`) give mesh, sign, count, individual and pair ppm, individual and pair age. The refinement checks numerical sensitivity along one fixed step ratio.

Two [additional mixtures](../../round1261/transfer/report.md) passed unchanged. [Controls](../../round1262/control/report.md) show sensitivity to pulse placement at equal duration and area, with peak forcing also changing. This gives no guarantee for other species, arbitrary histories, or clocks interacting with each other.

Run `sh replay.sh` to verify saved records. Use `sh replay.sh full` to rerun the new simulations with the original compiler and archived controls from R1255 and R1259.
