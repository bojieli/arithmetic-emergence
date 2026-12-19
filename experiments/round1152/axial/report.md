# R1152 | Does the speed-dependent clock verdict survive joint refinement?

**At .3 all 12,263,628 tested intervals pass. At .5 the same preparation compared with the same stationary reference misses the 500 ppm tolerance on 63,574 intervals.** The pattern holds across four grids. The threshold test concerns one prepared clock and receiver over a limited range of durations. It does not identify a critical velocity.

| Speed | h | dt | Maximum absolute ppm | Worst lab endpoints | RMS ppm | Maximum ppm at ≥3000 |
|---|---:|---:|---:|---|---:|---:|
| .3 | 1 | .05 | 404.07 | 2174–3256 | 38.23 | 128.26 |
| .3 | 1 | .025 | 381.89 | 2175–3261 | 36.59 | 118.39 |
| .3 | .5 | .05 | 448.75 | 2175–3268 | 47.18 | 157.56 |
| .3 | .5 | .025 | 426.53 | 2176–3273 | 43.78 | 150.39 |
| .5 | .5 | .025 | 1385.53 | 2392–3606 | 137.36 | 493.83 |

The [protocol](protocol.md) pairs an additional W70 second-harmonic launch at nominal .3 with [R1150](../../round1150/wide/report.md) rest and .5 on the same cylindrical grid and ±7000 axial domain. The [source](overtone.cu) is identical. We checked launch energy (`check_launch.log`) against the discrete stencil to 2 × 10⁻¹² relative error. The other .3 rows use [R1128](../../round1128/width/protocol.md), [R1140](../../round1140/wide/report.md) and [R1138](../../round1138/spatial/protocol.md), with ±6000 walls. The R1150 stationary wall check at dt=.05 found no timing difference between the two wall positions. It does not separately test moving-wall sensitivity.

The receiver follows z=vt at ρ=10. We use the inverse rest phase to infer moving age and compare elapsed age to (j−i)√(1−v²) over all integer endpoints (`intervals.csv`) within 2000…8000 at least 1000 nominal proper-time units apart. Each maximum is positive. Intervals overlap. Raising the minimum to 3000 gives a pass at both speeds on the joint mesh. Whole-window endpoint errors (`pairs.csv`) are +30.67 and +63.46 ppm, and matched-age slope errors +21.15 and +70.30 ppm.

Both clocks and the rest reference (`trajectories.csv`) pass phase, amplitude, energy retention and chirality tests. All 21 late current samples pass in each. The late median E100 fractions are .59965 at rest, .60858 at .3 and .62555 at .5. At .3 the signed interval changes (`changes.csv`) between the original and jointly refined meshes reach 147.78 ppm. The mixed space-time contrast reaches 11.03 ppm with RMS 1.37 ppm. These are sensitivities, with no certified remaining error.

At .3 and h=.5 the nominal detector lies on a grid point every five laboratory units. Restricting both endpoints to these sites gives a worst discrepancy of 425.67 ppm. Changing from eight to sixteen interpolation points alters any interval (`sampling.csv`) by at most .000023 ppm. All .5 samples lie on exact lattice sites on this grid.

Run `./replay.sh` here with the project Python environment. It verifies the source against R1150, checks the compact archive (`returned.sha256`), and reproduces the comparison tables. The monitor (`monitor.log`) records completion on cloudml2 GPU 3.
