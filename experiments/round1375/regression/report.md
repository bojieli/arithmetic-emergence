# Regression improves calibration, smoothing can bias it

All 51 batches completed. Rescoring after R1374 finished matched 1,018 endpoint ages exactly. Values below are counts below .01 in endpoint, regression and smoothed regression order, scored against clean targets.

| Source | Low noise | High noise |
|---|---|---|
| R1354 zero, 6 | 2, 6, 0 | 0, 0, 1 |
| R1354 .006, 48 | 24, 48, 0 | 0, 1, 7 |
| R1373 .006, 48 | 35, 37, 14 | 0, 6, 8 |

Two R1354 .006 high-noise cases abstained. In this group median error fell from .09416 to .02697 with regression and .01589 with averaging as predicted. At low noise averaging raised .00247 to .01188. Section 7 asks for the actual residual shift. Averaging over an evolving phase can shift the target. R1376 instead shortens extrapolation.
