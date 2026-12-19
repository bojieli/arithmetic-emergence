# R590 · A blind test at noninteger separations

Five axial measurements use unknown continuous D in [262,288], excluding the interval within one unit of 280 and any exact integer. The source pair sits at ±D. The experiment agent positions it by evaluating the radial profile at actual grid-point distances. Each case has new independent complex multipliers. All inputs were committed on the measurement host before launch. No D, timing data, or matched zero was transferred before the forecast. The estimator receives only unnormalized Legendre dipole and quadrupole of one real counter on fixed r20,40 spheres, t400…1080. The hidden input array has timestamps and metadata conventions fixed across the five cases.

## Estimators

R583 supplies the frozen primary method. Use the three independent CPU-projected template sets at D260,280,290. Each fitted angular model is quadratic in half-sum u and half-difference v of the two complex source amplitudes. Reflection permits nine even terms including a constant and six odd terms. Interpolate D³ times each coefficient quadratically in log D before dividing by D³. For matching the angular record, use first temporal differences. Initialize D by relaxing the response monomial constraints, then jointly fit D and four amplitude coordinates in 250…305. Apply the interpolated R88 timing formula to infer the measured timing and the shift due to the specified exterior launch. Distances are never rounded or selected from a list.

Separate secondary methods use the same procedure with a fourth D270 CPU anchor, a direct quadratic in D, or linear interpolation from the endpoints. Another method applies a frozen empirical calibration of the signed D bias using earlier axial D260 and D290 cases. It inverts the affine relation mapping those two distances to their earlier median fitted distances and re-estimates the amplitudes at the corrected D. The external calibration is absent from the primary estimate. Replaying all R583 blind data through the R590 code gave the same forecasts to the saved digits. This check includes the secondary methods.

The joint gate uses absolute errors below one distance unit, .02 in each complex amplitude, .025 ppm in the single j0 timing at R88 and .025 ppm in the reconstructed exterior-zero baseline. The reference intervenes on the initial exterior sector only. The known source and receiver profiles, j0, clock alignment, counter label, axis and sampling surfaces are assumptions.

## Held-out results

Five of five new trials met all primary thresholds. Every primary range estimate was too low. The maximum error .8994 is close to the one-unit gate. This supports conditional off-grid interpolation in the sampled regime, with a systematic discrepancy. The true spacings are fractional in h=2 simulation units. The measured timing is the matched R88 residual at integer times 900…1100 in ppm.

| Case | True D | Primary D | D after prior calibration | Measured timing | Primary timing |
|---|---:|---:|---:|---:|---:|
| 0 | 281.55954 | 280.69643 | 281.55384 | .193841 | .199410 |
| 1 | 283.09398 | 282.19455 | 283.07403 | .041012 | .043681 |
| 2 | 282.47538 | 281.66456 | 282.53624 | .066274 | .074579 |
| 3 | 271.47030 | 270.65955 | 271.36911 | .144615 | .155309 |
| 4 | 262.23435 | 261.66357 | 262.24061 | −.403003 | −.390125 |

The next table compares maxima over cases. Corrected error measures how close measured timing minus predicted exterior contribution comes to the separately simulated zero-exterior timing for that case.

| Calibration | Joint pass | Distance | Amplitude | Timing ppm | Corrected ppm |
|---|---:|---:|---:|---:|---:|
| Projected primary | 5 | .89943 | .01311 | .012877 | .006435 |
| Prior axial D260,290 bias calibration | 5 | .10120 | .01414 | .004058 | .004491 |
| Four projected distances | 5 | .91024 | .01349 | .018246 | .006492 |
| Unscaled quadratic | 5 | .91829 | .01418 | .010925 | .005154 |
| Linear through endpoints | 0 | 1.26332 | .08160 | .020710 | .038464 |
| Independent compact4 direct | 5 | .27258 | .01571 | .003220 | .005281 |

The last row is the separately frozen estimator in ../compact. It uses projected responses only, a relaxed affine fit to raw measurements for distance, and a temporal band for source inference. Its better result here shows the primary geometry bias is not an intrinsic limit on precision. Five extra trials cannot quantify a broad probability of success or rule out aliasing at other distances or times. The primary geometry-only model had distance RMS .79931, timing RMS .008801 ppm and corrected RMS .004039 ppm. The externally calibrated estimator improves distance substantially while slightly increasing the worst amplitude error.

## Post-reveal controls

At the exact revealed D, estimating the incident amplitudes with the projected templates predicts timing within .00312 ppm, compared to .01288 ppm for the full primary inverse problem. Supplying both the exact D and true amplitudes instead gives worst timing error .01895 ppm. This discrepancy again indicates cancellation between angular amplitude recovery and the independently projected timing model. Maxima need not arise in the same trial.

Refitting the measurement at one radius at a time, initialized at the two-radius inferred D, showed a systematic radial dependence. At r20 the primary signed distance errors ranged from −1.213 to −.750. At r40 they ranged from −.404 to −.245. This post hoc observation limits the transfer of the prior two-radius bias correction. The calibration embodies both the model and readout procedure. The observed primary RMS discrepancies exceeded the R583 conservative one-unit half-gap on all five cases. One-unit accuracy in these draws is therefore an observed result without a worst-case safety margin.

The inputs include an externally prepared mirror geometry, a discrete internal label, known centers and time origin for the readout, templates and coordinate spheres. Source centers themselves were hidden, but their common axis and reflection relationship were known. These results establish neither the operational construction of the apparatus nor a universal clock law.

## Replay

Use ../../round408/clocks/.venv/bin/python. Verify method.sha256 and forecast.sha256 with shasum -a 256 -c. Run predict.py to reproduce prediction.txt on the hidden input. Run score.py after reveal. decompose.py and stability.py print the post-reveal diagnostic rows at the end of their outputs. selftest.py followed by verify_replay.py compares the previous R583 trial forecasts when selftest.py output is saved as selftest.txt. The simulator and verification of the OS-generated commitment and raw angular data are in ../compact. True source amplitudes, analytical limits on subgrid placement and the D-specific controls are separate from prediction.
