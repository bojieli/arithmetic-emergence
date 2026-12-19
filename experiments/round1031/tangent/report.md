# Calibration using only computed field variations

**Broad pulses can be corrected without measured exposure histories of any species. The same calculation fails on the R1008 waveform.** This is a model-based calibration test on known previous outcomes. It assumes access to the entire unforced initial field and its dynamics, an isolated time standard, four synthetic inputs and the nominal scalar law for training labels. It uses no measured responses in fitting. The choice of features and ridge strength comes from prior work with measured exposures.

## Method

[Protocol](protocol.md). Use R999 forward variations around R1002 restored histories. Generate four prescribed, normalized sums of 16 random compact sin⁶ pulses with widths 90–500 and support contained in 180–2020. Their integrated areas need not vanish. Feed the free scalar and its analytic primitive to the variation solver. Compute the perturbed center vector F+εp+ε²y then map it to the 54 R1027 feature integrals and nominal age error at every prefix. Use a central difference at ε=.00002 to estimate the first and second variations of this complete map. At peak .0031655, sum the linear and quadratic Gram matrices, equivalent to averaging over both signs at second order in the map. Fit ridge 10⁻⁶ after RMS scaling separately per clock. Also fit only the linear part. Calibration includes unit and irregular sampling. Use the original R1027 readout with these coefficients at deployment. Test random seed 1027 uses the same irregular gaps for both signs, one schedule per pulse.

## Results

Dense trajectory RMS and mean absolute late bias, in microtime. The last column is a subsequent numerical repair. Original (`results.log`) and symmetric (`smooth.log`) scores include irregular trials. The R1002 empirical reference uses some of the same measured training histories, so it is an in-sample comparison on that waveform.

| Pulse | Raw | Linear | Quadratic | Empirical R1027 | Symmetric quadratic |
|---|---:|---:|---:|---:|---:|
| R1027 | 2535 / 1535 | 136 / 158 | 133 / 204 | 266 / 188 | 101 / 117 |
| R1028 | 2261 / 1634 | 138 / 125 | 131 / 121 | 209 / 130 | 101 / 73 |
| R1008 | 498 / 543 | 3623 / 4584 | 2284 / 2120 | 247 / 322 | 1005 / 1233 |
| R1002 | 1877 / 1215 | 731 / 1145 | 764 / 876 | 328 / 576 | 356 / 610 |

The linear calibration passes both halving criteria under both schedules on R1027 and R1028. R1008 fails severely. P dominates the failure, with nearly equal negative late errors for both signs. Correcting the linear response alone can amplify even errors.

## Numerical limitation

At exact phase knots the original phase lookup changes interpolation stencil across the two signs. Halving the differentiation step changed quadratic coefficient norms in relative difference by 90%, 44%, 49% for W, M, P. Averaging the two stencils around the same closest calibration knot *during synthetic fitting only* reduces these changes to .88%, 1.36%, .33%. The tests still use the original interpolation. Doubling the step gives up to 5.49% change. The repair improves several errors, but R1008 still fails. Earlier scores remain available for comparison. The synthetic inputs also undersample rapid oscillations compared with cancellation waveforms.

Run sh replay.sh from this directory for the original calculation, then run stability.py and smooth.py with the R417 relational environment. Regenerate compressed derivative fields using generate.py with l, m and p, requiring the R999 forward binary.
