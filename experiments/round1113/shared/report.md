# Can one calibration fit both speeds?

**One monotone phase conversion fits all eight records within 343.001 ppm.** An explicit pair of intervals rules out any such conversion below 339.727 ppm. These bounds apply to the same finite data. They measure how closely a clock designer who already knows all the answers could reproduce them.

The inputs are both symmetric-box rest records and the amplitude, isotropic and axial launches at each speed in [R1107](../../round1107/strain/report.md). We align phase at launch. Time labels use the nominal path and the prescribed relativistic rate. For each history we require every pair of integer samples between 2,000 and 8,000 separated by at least 1,000 proper units to give the right elapsed time. This criterion ignores constant offsets in indicated time. Inclusion of the unchanged launch makes even the separate speed tests infeasible at 500 ppm, consistent with [R1106](../../round1106/age/report.md).

## A lower bound independent of calibration software

The moving amplitude-adjusted phase at .3 from 6532 to 7611 contains the entire phase interval at rest in the .2 box from 6232 to 7262. The margins are 0.002943 and 0.000475 radians. A monotone clock must give the outer interval at least as much time. Its true duration is only 1029.300398 units, while the inner interval lasts 1030. The fractional error must reach at least the difference divided by the sum, or 339.7278 ppm. This comparison involves different boundaries. It cannot establish a lower bound for an isolated system.

## How to reproduce the upper bound

Each distinct measured phase has a single time value. At a tolerance ε the adjusted readings y − (1+ε)τ must never increase between eligible endpoints, and y − (1−ε)τ must never decrease. Auxiliary running minima encode the first family of inequalities over earlier endpoints and the second over later endpoints. Adjacent knots impose monotonicity. The [solver](solve.cpp) finds an assignment or a negative cycle. Subtracting a reference curve conditions the calculation. Independent enumeration (`verify.log`) checks every eligible pair directly in the saved tables. The second table limits adjacent slopes to 2–3 time units per radian and achieves 359.001 ppm. Its 351 ppm fit is infeasible. The unrestricted table permits plateaus.

## What happens when a moving record is withheld?

The [first test](joint.md) fit the slope-limited table to a tolerance of 499 ppm. All six omitted launches missed the 500 ppm goal, with worst errors from 503 to 677 ppm. The solution is nonunique. In [secondary comparisons](secondary.md) a tighter 360 ppm fit passed five and a 400 ppm fit passed four. Simply averaging seven inverse curves passed all six with worst errors between 162 and 461 ppm. Averaging just the two rest references also passed all six on their common testable range, with a maximum of 492 ppm. That last method misses the first 42 or 97 events on each moving record. The averages extend individual curves linearly within the union of training supports. None of these methods supplies tracking, phase acquisition or a reason why arbitrary systems would tick alike.

The [prospective test](holdout.md) freezes five methods before opening the larger-domain data. GRAPH uses the slope-limited 359 ppm table. Run `sh replay.sh` with the compact source files available.

## Transfer to the isolated .2 domain

**All five frozen tables failed on every record, including rest.** The [predictions](holdout.md) that the rest average and eight-record mean would pass the adjusted launches were wrong. The two rest references differ, but their largest errors here occur where the two agree. Averaging did not improve the worst case. The full scores (`holdout.log`) include support limits. Direct enumeration (`independent.log`) reproduced the errors to rounding. Including early events with full rest curves made no material difference.

| History | Two rest | Mean of eight | Slope limited | Single symmetric | Primary | Primary corrected | New rest reference |
|---|---:|---:|---:|---:|---:|---:|---:|
| Rest | 1026 | 1126 | 1346 | 1026 | 1475 | 41 | 0 |
| Unchanged | 2112 | 2203 | 2511 | 2112 | 2144 | 1377 | 1410 |
| Amplitude | 878 | 974 | 1279 | 878 | 1388 | 279 | 243 |
| Axial | 1021 | 1117 | 1419 | 1021 | 1470 | 45 | 14 |

Each entry is worst absolute error in ppm. The final two columns use all 6,001 samples. The new rest reference reads itself exactly by construction. The boundary test (`boundary.log`) permits separate fits to pairs of resting records within 500 ppm. Failed prediction does not establish mathematical impossibility.

After the failures on the first three records, we applied the [R1109 scalar prediction](../../round1109/isolation/proxy.md) to the earlier primary rest reference alone. We retained the raw moving phases. This reduces the maximum disagreement with the new reference to 41.1 ppm or less on every history, including axial. Only the very last rest reading needed linear extension. This method uses information about the box, which a clock might lack. It is an exploratory comparison for .2. The same table is [frozen for .3](corrected.md). Compare the original [five forecasts](transfer.md) separately.

## Transfer to the isolated .3 domain

The original five tables (`transfer.log`) again all failed at 500 ppm. In particular the two-rest average missed axial at 1,012 ppm, tied with the single symmetric reference. The eight-record mean missed at 1,107 ppm. Both positive predictions failed. The corrected primary reference (`corrected3.log`) met its separate prospective criterion. It gave 3,057.1 ppm unchanged, 608.5 after reducing amplitude and 55.1 after contracting axial width. The corresponding same-domain results were 3,085.7, 573.5 and 29.4. The largest discrepancy on any interval was below 41.1 ppm in each moving history. The two isolated rest curves are numerically indistinguishable, so the new information comes from changing the moving launches. Run `sh speed3.sh` here.
