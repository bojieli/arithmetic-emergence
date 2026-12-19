# The original five-of-seven prediction fails on the coarse grid

At h=1 and dt=.125 the three first nonreference widths all miss the frozen tolerance. That caps the score at four of seven even if all remaining widths pass. Keep every scheduled run and the separate median-error comparison. Each observed peak is closer to the scaling prediction than to the fixed frequency, so the failed tolerance does not establish a width-independent origin.

| Width | Measured late peak | Inverse-square prediction | Absolute error | Tolerance including one bin |
|---|---|---|---|---|
| 1.625 | .005027 | .006692 | .001666 | .001088 |
| 1.75 | .004189 | .005770 | .001581 | .000996 |
| 2 | .003351 | .004418 | .001067 | .000861 |

Sections 6 and 7 allow the concentration and the clock response to evolve. R1442 compares spectra over the same rescaled age range. Its protocol was recorded after seeing the first two widths but before scoring width 2. All three rescaled differential peaks fall in the same .008639 bin. That does not establish collapse of the spectra. The shorter window has coarser frequency resolution and the control has yet to arrive.

## Completed first mesh

All eight widths at h=1 and dt=.125 are now scored. The 1.25 raw hash and 932 numerical control checks match. Only 1.125 of the seven new widths passes the differential frequency tolerance. Median absolute error is .001581 versus .006283 for fixed frequency. At low noise with zero and both .006 signs through 30000, widths 1.375 and 1.5 pass all combined criteria. Minimum fixed retention is .5481 and .5085, versus .8014 and .8276 for scaled retention. Larger widths miss fixed retention. The probe changes with width, so R1456 tests these two candidates using the original disturbance and single changes.
