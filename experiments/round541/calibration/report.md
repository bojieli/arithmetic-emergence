# R541 — Synchronization with all local rates unknown

Twenty cells supplied 81 ordered observations each, with independent unknown time offsets and rate errors. The observer had no calibrated clock. The prescribed nonlinear acceleration fixes time units. We also hid the coefficient of the linear spatial force, testing 1 and .64. This is the original R515 unpinned model with a controlled coefficient change.

Use the integrated acceleration residuals of [R537](../../round537/async/report.md). Set cell zero's local midpoint to coordinate time two to choose an origin. Evaluate cell i's spline at t−oᵢ−(t−2)bᵢ. Solve for 19 midpoint offsets, all 20 inverse rate corrections and the spatial coefficient. Its Jacobian column is the exact difference of the residual when that coefficient increases by one. Four sets of offsets and noise per start and coefficient use .003 RMS rate perturbations. Observations contain the full cell even though the solver tests only one fifth of the equations. Fit starts at unit rates, zero offsets and unit spatial coefficient.

| State | Spatial coefficient | 95th offset error | 95th inverse rate error | Worst coefficient error |
|---|---:|---:|---:|---:|
| Mixed | .64 | .000491 | 30.44 ppm | .180% |
| Mixed | 1 | .000412 | 29.14 ppm | .113% |
| Wave | .64 | .000698 | 95.27 ppm | .097% |
| Wave | 1 | .000527 | 95.92 ppm | .065% |

Field noise standard deviation .00001. Offsets include the fixed zero in each set. All panels pass the planned thresholds. Clean rate errors were below 1.73 ppm at the 95th percentile. Rank 40 in the final fit of each panel supports local identifiability there. These are repeated observation tests on four trajectories. Uniform ticks per record, an overlapping interval, the graph, the force basis and shared time evolution are supplied. The fit compares records offline. A curved or arbitrary time warp is outside the test.

For any positive g, replacing time by 2+(t−2)/g and the two acceleration coefficients by g² times their values leaves the recorded fields unchanged when the inverse clock slopes also scale by g. With g=2 the normalized integrated residual changes by at most 2.7×10⁻¹⁵. Thus the clock unit is tied to the nonlinear coefficient. An arbitrary choice of units remains even with no external reference clock.

Run sh replay.sh then scale.py using the R408 Python environment. Measurements (`results.txt`) include gradient estimates, last Jacobian rank and condition number. Scale test (`scale.txt`).
