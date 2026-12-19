# Stronger calibration pulses

All 24 batches matched their targets. All 288 control checks agreed exactly. Both signs at β=.50 passed on all grids at high noise with regression and k=2. Across 48 signed cases per noise level, pass counts below .01 were

| Calibration | Low k=10,4,2 | High k=10,4,2 |
|---|---|---|
| Endpoint | 35, 48, 48 | 0, 2, 44 |
| Regression | 37, 48, 48 | 6, 48, 48 |
| Smoothed regression | 14, 16, 15 | 8, 16, 18 |

High-noise regression median error fell from .02644 to .00415 to .00118. All cases were readable. Section 7's weak expansion trades truncation error against measurement variance. The same sign shares errors across magnitudes. R1481 tests whether fitting a separate bias per sign exploits that dependence and R1482 breaks it.
