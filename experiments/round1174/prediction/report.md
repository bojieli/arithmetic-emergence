# A phase gradient produced motion but the two clocks disagreed

The [launch protocol](protocol.md) changed only the phase of each stationary packet by adding kz, with k=m/2. In particular the rate of rotation at launch remained m. The predicted forward speed was 1/√5=.447214. Each packet evolves in a separate simulation with the same spatial wave operator. One virtual observer samples both along the same path. The ratio of phase gradients to frequencies enters steering. Calibration uses the corresponding stationary simulations.

## Tests fixed before collection

The predicted overestimate greater than .005 at launch held for L (.474464) and failed for W (.449218). This also happened in the linear comparison (`prediction.log`). At 480 we predicted both local ratios on the reference trace would be within .005. L passed (.448259) and W failed (.464185). These ratios are local velocity estimates, sensitive to interference.

The straight reference failed the signal test (`result.log`). W fell to .04663 of its initial amplitude and reversed phase briefly. No valid interval score is assigned to that pair. The sequential script stopped at this assertion. The [independent rerun](separate.py) calls the same predeclared shared steering procedure alone, changing only which path is evaluated.

## Shared path

The [delayed rule](controller.md) kept its entire trajectory within the recorded region and passed the signal and latency checks. Maximum speed .47799, net speed .44871. The smallest moving amplitudes after t=2000 relative to launch were 1.242 and 1.328. Every step advanced both phases by less than π. For each integer endpoint between 2000 and 7986 we inverted the independent stationary phase curves. The duration standard is the sum of √(1−Δx²) along the simulated detector trajectory.

| Signed error in ppm of path duration | Minimum | Maximum | Whole span | Worst for durations ≥3000 |
|---|---:|---:|---:|---:|
| L | −859 | 1194 | 106 | 536 |
| W | 9578 | 20083 | 15974 | 18514 |
| W minus L | 9437 | 19877 | 15867 | 18125 |

All 11,850,232 overlapping integer intervals of path duration ≥1000 exceeded 500 ppm in pair disagreement. The largest was 5526–6647. The final 6000–7986 segment still gave 16203 ppm. These are exhaustive comparisons in one data set. The disagreement survives removing the signal dropout by following a different path. It supplies no statistical independence between intervals.

The prepared .4 comparison (`../../round1169/observer/newmid-holdout.log`) passed at the same spacing and time step. Speeds, phase preparation and steering differ. The present test does not isolate the mechanism of the discrepancy. It gives a counterexample for the specified reading procedure at one resolution. A phase gradient already supplies momentum and the dynamics prescribe the spatial wave operator.

Run the R408 Python environment on separate.py 1174-axial 1174-heavy .4472135954999579 followed by verify.py. See all intervals (`separate.log`) and selected spans (`verify.log`).
