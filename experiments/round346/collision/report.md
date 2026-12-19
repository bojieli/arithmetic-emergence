# An ordinary impact moves the clock but does not preserve its phase law

Forty-eight full three-dimensional runs compare a stationary charged packet struck by a neutral sheet with matched controls. The stationary packet has even Gaussian Fourier amplitudes and zero initial axial charge motion to numerical precision. No Lorentz transformation, velocity label or contraction prepares it. Feedback and a local potential govern the entire trajectory. The charged clock moves and stays concentrated. **Neither readout gives the predicted delay in any of the 32 coupled collisions.** The remaining 16 stationary or zero-feedback controls give no resolvable motion.

## What is measured

A second-character magnetic wave and a neutral field propagate with the R129 local law used by R209. The initial charged Gaussian has radial spectral width .45, cutoff 2π/5, sum of absolute coefficients .4 and focus time 14.35. This specifies a dispersing and refocusing clock. It does not produce a freely stable bound particle. The incident sheet has Gaussian width 1.4 and starts at W=±8.4 with the signed derivative corresponding to motion toward the origin. It is uniform in the transverse directions and is a finite periodic test, with no point-projectile interpretation. At fixed grid the neutral reaction and its quintic restoring force remain active throughout. A positive pulse modifies the effective local magnetic stiffness through the common nonlinear force. Its influence on clock frequency can persist after momentum transfer. The clock and projectile can overlap through tails of the initial data.

The signed charge centroid X_Q is the argument of the full-volume circular first moment, times period over 2π. Each velocity in the postulated elapsed time is the measured displacement per .1, with no fit. The tested delay is

    D = Σⱼ .1 [1−√(1−vⱼ²/c²)].

The speed c is the continuum parameter of the law. It enters only this comparison. We measure two clocks independently of that hypothesis. The first is the phase of the projected displacement at X_Q. The second is the phase of its inner product with the pulse-off axial profile at equal laboratory time, translated by X_Q, plus the stationary center phase. This latter observable requires a reference time series. The modulus of the normalized inner product measures axial distortion. Transverse distortion can escape this check. The charged projection cancels a purely neutral input, although feedback affects the charged evolution.

Anchor each phase at t=10 and invert subsequent accumulated increments against a matched stationary phase table spanning [8,20]. Read until t=18.5. The measured delay is elapsed laboratory time minus elapsed inferred age. Relative checks compare this with D to ±5% at every positive duration. The centering step uses global information. The aperture and laboratory timing are known. A clock built by an observer with only local data would face additional constraints.

## Results

All 32 nonzero-coupling collisions keep more than .55174 of both intensity and signed charge in the measured radius-four balls for both records throughout. The minimum full axial overlap modulus is .99195. Overlap of this size does not constrain absolute phase. The charge resultant stays above .9202 and negative local charge never exceeds .00262 of the total in magnitude when summed over negative sites. Each directional pair agrees under reflection to within 8.0×10⁻¹⁵ in centroid and delay. All 2,720 positive-duration tests fail for each detector.

Representative positive-direction trials are shown below. The velocity is the mean over the measurement interval. Negative delay means the moving record appears older than the stationary clock.

| d, L | Coupling | Pulse | Mean velocity | D | Center delay | Profile delay |
|---|---:|---:|---:|---:|---:|---:|
| 2, 40 | .032 | .50 | .001199 | .00000655 | −.009582 | −.002895 |
| 2, 60 | .032 | .50 | .001129 | .00000624 | −.009588 | −.002891 |
| 4, 40 | .032 | .50 | .001065 | .00000520 | −.005736 | +.000577 |
| 4, 50 | .032 | .50 | .001024 | .00000506 | −.005740 | +.000588 |
| 2, 40 | .30 | 1.00 | .050506 | .009241 | −.495125 | −.423240 |
| 4, 40 | .30 | 1.00 | .031331 | .003691 | −.315374 | −.235534 |

At d2 L40 in the weak .50 case the first unit of the interval has mean velocity −.000403 and the last +.001267. At the stronger .30 unit-pulse launch those velocities are +.03044 and +.04800. The particle is neither prescribed to be inertial nor observed to be so throughout the interval. The weaker case also changes the sign of the profile delay under refinement. Changes in volume alone are much smaller than this sign effect. The neutral equation includes a mesh-dependent quintic coefficient, so mesh changes need not mean a pure discretization error. Signed charge drift in coupled collisions is below 3.56×10⁻¹⁵ relative. The maximum affine guard quantity is below .519. Every zero-feedback and pulse-off control gives D below 3×10⁻²⁹. Tiny residuals of those controls do not imply a physical timing response.

## Limits and reproduction

This establishes a failure of these specific collisions and phase observers. It cannot rule out a clock sustained by other dynamics. A weak direct phase shift can be first order in the incident field while the kinematic signal is second order in velocity. A separate [coast protocol](coast/protocol.md) tests this by opposite incident amplitudes and by screening the measurement interval for remaining neutral field. The initial pilot in pilot.py is a one-dimensional estimate in an imposed ballistic pulse. It omits transverse evolution and feedback. All results above use the full coupled runs. See [replay.md](replay.md) and results.json for reproduction and time histories. During initial CUDA setup an interface mismatch caused two compilation failures before any evolution. The matching signature was corrected and all 48 cases ran from the corrected source.

## Tests after more separation

[The late coast](coast/report.md) added 150 runs and required a prior passage and small subsequent neutral field norm. Thirty-four ordinary impacts passed the full screening criteria. The two phase measures failed all 1,190 positive durations each. [The earlier sheet](early/report.md) added 60 runs, changed distance and width, reduced the neutral cutoff tenfold, and independently sampled the central transverse site. Twenty passed all screens. Both physical sensors and both phase readings failed every endpoint. A sign-reversal test finds an approximately linear dependence of the odd phase perturbation on pulse amplitude, while the odd part of the kinetic prediction is approximately cubic. The data do not isolate a universal source of that phase change.

Each of the three substudies has a stand-alone portable subset under its own portable directory. The substudies total 258 numerical records and use related initial preparations. They are not independent samples of physical particles.
