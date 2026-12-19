# R583 · Conditional distance precision with unknown incident phases

The projected model can identify the approximate source separation from a single internal component in this restricted three-clock configuration. The distance dependence contains some waveform change that cannot be absorbed by varying the incident amplitudes. Errors in the model already compete with a change of one spatial unit in the measurements. A claim of guaranteed one-unit resolution would overstate the evidence.

## Surrogate

The frozen inputs are the R579/R572 projected source and receiver responses at D260,280,290. Each template supplies time-dependent real angular dipole and quadrupole coefficients of internal row zero counter zero. Each spatial shape is modeled with all allowed reflection-symmetric quadratic powers of the four real coordinates of the left and right exterior multipliers. First temporal differences are used at integer t400…1080 on spheres r20,40. For each coefficient f the primary surrogate interpolates D³ f quadratically in log D before dividing by D³. The scaling is motivated by the leading static quadrupolar tide. It is an interpolation hypothesis across the entire response and does not follow for every coefficient from the equations. The alternatives fit quadratics directly in D or straight lines through the two endpoints.

Initialize distance by fitting each unconstrained response column separately and minimizing the residual in the interval 250…305. Jointly refine D and all four amplitude coordinates with unweighted nonlinear least squares. Numerical QR reduction preserves least-squares distances up to a constant independent of the fit. No rounding to a distance grid. The cases entered separately without using other trial observations. The matching D controls were withheld during each inversion. Prior D260 and D290 observations were available during development. R579 is a fresh blind test with actual distances chosen from a finite set even though the inversion treats the parameter as continuous.

## Held-out interpolation and axial controls

D270 is a new CPU run held out of the interpolation anchors. Its 16 known input combinations use the same projected solver as the anchors. It checks physics-model interpolation, without providing independent validation of the solver itself. The D260, D290 and D300 axial controls used observations from R563, R566 and R572. D300 lies beyond the last anchor. The table reports maxima. A distance hit is an absolute error below one unit.

| Test and estimator | D hits | Distance error | Complex amplitude error |
|---|---:|---:|---:|
| D270 CPU primary | 16/16 | .2483 | .00833 |
| D270 CPU unscaled quadratic | 16/16 | .0905 | .02164 |
| D270 CPU endpoint linear | 0/16 | 2.3596 | .14767 |
| D260 axial primary | 10/10 | .6615 | .01358 |
| D290 axial primary | 4/5 | 1.0376 | .02152 |
| D300 axial primary | 0/5 | 1.8756 | .05920 |

The CPU D270 worst timing errors were .02077, .03611 and .17697 ppm respectively. Unscaled quadratic was more accurate for CPU distance itself. For axial D300 extrapolation, the three worst distance errors were 1.876, 2.053 and 4.264. The method gives no reason to assume extrapolation beyond the known range is reliable.

## Independent information and precision criterion

Let T be the joint first-difference waveform, g its derivative with respect to distance, and N the four real nuisance derivatives. The first-order distance information surviving linear adjustment of the nuisance coordinates is the RMS norm of g−N N⁺g. Zero norm would imply local first-order degeneracy. For comparison one may project off only the phase rotations of the two physical inputs L,R, or additionally include a timing-offset tangent given by the temporal derivative of T. The frozen estimator reports phase rotations of the half-sum and half-difference. source_sensitivity.py separately rotates L and R, since those are different two-dimensional subspaces.

Median sensitivities below are in 10⁻⁶ RMS waveform units per unit distance. Residual and half-gap use 10⁻⁶ RMS units.

| D | Raw slope | Removing source phases | Removing all amplitudes | Also timing offset | Fit residual | Half-gap |
|---|---:|---:|---:|---:|---:|---:|
| 260 axial | .4015 | .3873 | .3627 | .3055 | .2190 | .0929 |
| 270 CPU | .3260 | .3155 | .2927 | .2497 | .1211 | .0774 |
| 290 axial | .2517 | .2421 | .2068 | .1765 | .2158 | .0593 |
| 300 axial | .2355 | .2322 | .1917 | .1686 | .2990 | .0615 |

Across these 36 records at least 91.8% of the distance derivative norm remains after removing the independent L,R phase directions. At least 76.3% remains after removing all four real nuisance directions and 65.7% after also allowing a first-order offset. This calculation is local to the selected family and time convention. A model with a free background or additional unknown sources could change the conclusion.

For a conservative global diagnostic, compare the fitted waveform to all alternatives at least one distance unit away. Allow all nonconstant nuisance monomials to vary independently at each rival distance, which only decreases the minimum possible separation. Scan at quarter-unit spacing or finer and refine detected local minima. This numerical search does not prove a global lower bound over the continuum. For an exact minimum gap G, an independently established additive error bound ε below G/2 would rule out simultaneous compatibility between the fitted waveform and a rival by the triangle inequality. Equality or larger uncertainty leaves this certificate inconclusive. The fitted residual is a diagnostic discrepancy, not an external error bound. It exceeds the computed half-gap on 15 of 16 CPU D270 cases. Even accurate point estimates need not imply certified precision.

After reveal the true model discrepancy can be projected onto the Jacobian of all five coordinates. The resulting first-order prediction of signed distance bias differs from the fitted bias by at most .0074 at D260, .00065 at D270, .00993 at D290 and .0515 at D300. These are explanatory calculations using the true unknown parameters. They cannot be applied operationally to a new measurement.

![Distance bias and projected sensitivities](precision.svg)

The left panel offsets points horizontally within each distance group. The lines show the first-order bias predicted from the known inputs after reveal. The tinted region marks underestimates greater than one. The right panel compares the same set of observations as the table.

## Reproduction

Use ../../round408/clocks/.venv/bin/python. The three projected anchors are under R579/distance and R572/dev and projection. The D270 test requires the 16 local template files generated with bash generate.sh and bash receiver.sh. These are present, so regeneration is unnecessary for scoring. All .npy histories were scratch. To reproduce the continuous tests run ranging.py to known.txt, heldout.py to heldout.txt and summary.py to summary.txt. sensitivity.py and source_sensitivity.py produce sensitivity.txt and source_sensitivity.txt, respectively. The source-phase comparison is a separate diagnostic using the physical L,R tangent directions. plot.py creates precision.svg. Check method.sha256 and bias.sha256 for pre-reveal analysis commitments, then forecast.sha256 for each held-out prediction. R579/distance/freeze.sh records the joint forecast process. After reveal run score.py.

## Fresh R579 measurements

All three continuous estimators and a separate empirical calibration were frozen before the five labels were revealed. The input file was the same as R579. The cases use true separations at the training anchors, so they test blind recovery of known separations and unknown amplitudes. They do not independently validate interpolation at a newly drawn off-grid axial separation.

| Case | True D | Primary continuous | With axial bias calibration |
|---|---:|---:|---:|
| 0 | 280 | 279.145 | 279.980 |
| 1 | 290 | 289.071 | 290.052 |
| 2 | 290 | 288.973 | 289.952 |
| 3 | 260 | 259.560 | 260.106 |
| 4 | 260 | 259.360 | 259.903 |

The primary estimator passed all gates in four cases. Worst distance error was 1.027, worst complex error .019985, timing error .012512 ppm and corrected error .010556 ppm. All primary residuals exceeded the conservative half-gap. The unscaled quadratic had worst D error 1.050, and endpoint interpolation 1.158. An additional projected CPU anchor at D270 yielded 1.039. These all passed four complete cases. The signed distance errors were negative on all five primary trials.

A secondary method used external axial calibration from the earlier revealed D260 and D290 trials. Fit an affine mapping from true to inferred D through the two median signed biases −.54451 and −.98003, then invert this mapping and refit both complex amplitudes at that corrected distance. There was no snapping to candidate labels. Maximum D error was .10576 on the five new cases, amplitude error .009232, timing error .009528 ppm, and corrected error .007620 ppm. On the known D300 extrapolation records its worst D error was .7614. This gain requires independent calibration of the simulator discrepancy. The fresh D280 case is interior to the bias calibration interval while also being a numerical template anchor. A further blind test at an off-grid axial distance is needed to establish any practical interpolation precision.
