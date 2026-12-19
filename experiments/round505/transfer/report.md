# Which profile predicts a departure from the free-fall law?

Combine R496 and R502 at initial separation 220, phase offset zero, aperture 40, t=900–1100, h=2 and dt=.05. Each entry gives the additional observed slowdown after subtracting the retarded scalar prediction, divided by the predicted motion contribution. Rows indicate which object's clock is read. Columns give its partner. A, B, C and D are .394591845, .407, .38798 and .3894. Diagonal cells use one of the two symmetric readouts. These are four profiles in one family, with correlated numerical errors. All predictions share one kinetic operator.

| Clock / source | A | B | C | D |
|---|---:|---:|---:|---:|
| A | .99960 | 1.10929 | 1.00084 | 1.00074 |
| B | .98001 | 1.04486 | .97955 | .97920 |
| C | 1.00083 | 1.18445 | 1.00242 | 1.00228 |
| D | 1.00288 | 1.13352 | 1.00360 | 1.00381 |

The nine pairs without B agree within .39% of the predicted motion contribution. The B source gives the smallest kinematic signal, so it magnifies additive errors. Its influence persists in absolute units. A, C and D next to B have residuals of −22.9, −39.8 and −28.5 ppm of rest rate. All nine pairs without B are within 2.8 ppm. Reversing the readout within a mixed B pair changes the sign of the residual. A clock-specific multiplicative correction alone cannot fit that pattern.

This grouping is exploratory after seeing R496 and R502. Time refinement matters. At dt=.2 the nine compact pairs missed by 2.55–3.42%. The table is a finite-grid result at one phase. R504 tests spatial gradients and phase averaging. See matrix.txt for all steps and absolute values. Run python3 matrix.py with both input tables present.

## Phase test

R504 early.csv compares all five counter shifts at dt=.1. With B as source, the mean ratios become 1.0213, 1.0244 and 1.0289 for A, C and D. Their absolute errors range across both signs. Reading B itself gives .9822, .9813 and .9816 with less variation. Much of the apparent failure with B therefore depends on the chosen relative phase. Averaging removes a signal of real interest to the question of whether individual clocks agree. A per-clock law must also explain the spread.
