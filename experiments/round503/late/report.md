# R503 — A transient minimum in the clock residual

The first mixed .394591845 strong-kick pilot rejects extrapolation of the late R494 residual. At h=1 dt=.025 the errors change sign and then turn back toward zero. Compare the phase slope along the carrier peak to the same age stationary clock, subtracting sqrt(1−v²) at the fitted speed. A centroid uses all axial carrier intensity. Both estimates track the reversal. This is consistent with changes in internal state. No periodicity is established.

| Window | Peak residual ppm | Centroid residual ppm | Minimum carrier norm relative to rest, peak |
|---|---:|---:|---:|
| 10–60 | 1246 | 1255 | .911 |
| 50–100 | 218 | 215 | .956 |
| 100–200 | 82 | 81 | .973 |
| 200–300 | −290 | −292 | 1.005 |
| 300–400 | −521 | −523 | 1.030 |
| 400–500 | −439 | −438 | 1.026 |
| 500–600 | −162 | −161 | .995 |

The 125-component axial solver adapted from R496 uses physical cylindrical symmetry. At h=1 dt=.05 the first two windows agree to .01 ppm with R494 Cartesian when both records use integer samples (see ../../round494/moving/integer.txt). Sampling every half unit instead changes the first window by 41 ppm. The integer-sample convention is fixed for this comparison. Mixed pilot from cloudml3 card 6 in /public-tools/r503. See pilot.txt. Independent refinement, box changes and the other two preparations are queued behind R500.

The weak kick changes sign too, with residuals +3.9, −16.7, −22.6, −15.7 and +1.2 ppm in the five successive 100-unit windows starting at t=100. The boosted control stays between −14.4 and −9.0 ppm across all windows. Interpreting small late errors requires a discretization study. T=1500 extension started on cloudml3.

## Longer run

The h=1.5 dt=.05 pilot recurs. Strong-kick errors over windows centered on 350, 750 and 1150 are −542, +296 and −496 ppm. Weak-kick errors at 350, 650 and 1050 are −22.6, +17.4 and −22.2 ppm. The strong-kick minimum is later on the second cycle. This suggests testing a slower internal oscillation as an independent clock. These two kicks differ in excitation and velocity. Their minima alone cannot establish time dilation. See extended.txt.
