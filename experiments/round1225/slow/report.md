# Does a slower collision make the readings more accurate?

**The relative errors decrease while an absolute time offset remains visible.** A longer encounter at fixed field contrast improves both weak clocks in this family. Raising and depressing the field produce quite different progress. None of these tests decrease the incoming pulse amplitude.

## What changes with scale

Starting from [R1222](../../round1222/collision/report.md), multiply all lengths and durations of the external profile by L. Choose the initial clock width 12√L, so the free dispersion time and pulse duration change in proportion. The physical masses remain fixed. In coordinates divided by L the code multiplies the two masses by L and uses width 12/√L. Each field has a separate unperturbed reference. There is no backreaction in this linear test. The central detector is fixed by reflection symmetry. [Frozen protocol](protocol.md).

Each pulse changes the aligned field by δ at its maximum. At the center the net field reaches 1+2δ. The table gives the largest absolute rate errors over overlapping intervals of at least 32L predicted units, from time zero through 256L. We sample endpoints every .25L and unwrap phases every .25 physical units. The last two columns are elapsed time excesses in physical units at time 240L relative to the integral of the central field.

| δ | L | First ppm | Second ppm | Pair ppm | First excess | Second excess |
|---:|---:|---:|---:|---:|---:|---:|
| +.2 | 1 | 3492 | 2367 | 1212 | .320 | .230 |
| +.2 | 2 | 1657 | 1207 | 485 | .329 | .238 |
| +.2 | 4 | 817 | 636 | 208 | .321 | .242 |
| +.2 | 8 | 409 | 337 | 85 | .307 | .240 |
| +.2 | 16 | 206 | 179 | 32 | .286 | .234 |
| −.2 | 1 | 11244 | 8870 | 3005 | .615 | .530 |
| −.2 | 2 | 7408 | 5663 | 2107 | .932 | .765 |
| −.2 | 4 | 4575 | 3610 | 1226 | 1.282 | 1.039 |
| −.2 | 8 | 2865 | 2382 | 644 | 1.684 | 1.384 |
| −.2 | 16 | 1881 | 1625 | 324 | 2.205 | 1.809 |

At L=16 with negative pulses the pair meets the 500 ppm criterion even as the individual readings miss it. Only the positive pulses pass all three checks at L=8 and 16. The matched separable controls passed at every L. At the largest L the two meshes differ by under 3.63 ppm for the three peak statistics. Halving the coarse time step for the positive additive pulse changes them by less than .001 ppm. Scores including post-collision checks (`scores.csv`).

## Interpretation

The product of L and the first positive-pulse peak lies between 3267 and 3492 ppm. The negative-pulse sequence does not support the same quantitative fit at these scales. The pulse profiles agree locally at the center of the additive and separable controls, yet the off-center field changes how an extended packet disperses. The frozen power prediction remains unverified for negative pulses.

A [formal envelope expansion](envelope.md) after the early observations predicts limiting physical excesses .227 and .218 for positive pulses and 3.139 and 1.881 for negative pulses. At L=16 the negative first-mode excess is still 30% below that prediction. The numerical data neither establish convergence to the predicted values nor justify using the approximation for accurate forecasts at these scales.

Run sh replay.sh here. [Time integrator](slow.cpp) · [Scoring](score.py) · Envelope estimates (`limit.csv`). The script uses cached data when present.
