# Signed phase predictions before R1451

All 24 axial inputs arrived. Checks of 144 fractional drift peaks reproduced the original values exactly. Each of the twelve files in forecasts/ holds four rows of 30001 little-endian doubles in order 45°, 225°, 135°, 315°. The files are keyed by radial spacing, time step, direction (0 learned, 1 orthogonal) and external probe. predictions.sha256 records their hashes and the training table. The R1451 jobs are queued. There were no diagonal outputs at forecast time.

At 7500 the unforced learned direction predicts only 225° crosses .001 on all three grids. Its peak .001025–.001031 is close to the threshold. At 15000 all four angles are predicted to exceed .005 on every grid, so correctly classifying all four then would not imply predictive power beyond a constant failure decision. The maximum axial cosine second harmonic divided by the maximum first-harmonic amplitude rises from .026–.027 at 7500 to .202–.207 at 15000. A linear model may describe opposite-phase differences more accurately than individual signals.

The synthetic test recovers the signed first harmonic at all four angles, repeats the calculation without changing forecasts and checks 24 decisions. No real held-out result is included here.
