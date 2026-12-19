# R540 · Predicting the effect of a partner's radiation at new separations

In R529, the central A clock between two B sources showed a large translation-dependent shape discrepancy and an unexpected timing shift. Here we test whether the model incorporating the waves emitted by B can predict both observables in new configurations. The predictions and measurements use different solvers. Neither is a model of spontaneous formation.

## Blinding and measurement

At each separation, place B partners symmetrically at ±D, reverse both internal rotations relative to A, and translate the pair together by j=0,…,4. Compare the full preparation with a second set suppressing only k=±1 beyond a smooth 100–160 radial ramp on each B. Use R488 native A=.394591845 and B=.407, and the R512 mirror scales. Keep initial separation as the only change between tests. The GPU evolves all 25 orig fields on the axisymmetric grid, h=2 dt=.05 through t=1100. The unforced symmetry center is stationary.

For each shift, compare the measured central phase slope over 900–1100 to the incoming neutral scalar measured by R511's null derivative at R88. Remove the equivalent residual in a uniform background at the launch scale. Use the unit-vacuum isolated clock slope as normalization. Vary R=80,96 as checks on extended source and receiver contributions. The R540/tide and R540/far models independently evolve the outer sources under estimated orbital forcing, then drive a nonlinear angular evolution of the central receiver. Both truncate at degree 8 and match the prescribed fields to neutral forcing beyond radius 102. The neutral-only comparison retains the same orbit and tidal response. No receiver phase adjustment was estimated from these runs.

Both charged-model predictions, including each translation and both initial preparations, were recorded with SHA-256 hashes before reading any held-out measurement. GPU sampling ran concurrently with the model computation, with only file counts and driver status checked. Forecasts remain under the original overlap convention. Additional sensitivity analyses are separate.

## What was forecast

The neutral model estimates an orbit and the resulting time-dependent angular forcing by the scalar partner field. The extended model also predicts the outer clocks' oscillating fields. It projects these fields onto the central receiver's angular coordinates, then advances the residual after subtracting the independently modeled source forces. This leaves interactions involving A and the two incident fields. It does not infer an amplitude from the observed receiver. See R540/tide for the exact source and matching approximations.

The protocol uses the absolute mean error threshold .25 ppm and a centered RMS error threshold of the larger of .025 ppm and 10% of the observed population SD. Centering subtracts the mean of each five-shift series independently, preserving each shift's label and sign. The fixed .025 floor alone would not test the relative accuracy of an extremely small translation effect. Shape comparisons are parameter-free complex W₂/W₀ over t=400–1080 and radii 20,40. Degree indices denote Legendre coefficients of the k=2 internal carrier. Use the RMS mismatch divided by predicted RMS for the shape, with a 2% threshold. Use the measured RMS as denominator for its translation harmonic 2, with a 5% threshold. The latter is a more discriminating measure of a weak partner-dependent shape superimposed on a large mean. The mirror center has zero velocity by symmetry.

## Results

All registered mean, centered pattern, complex shape and shift-harmonic criteria passed. At R88 the time differences below are ppm of isolated A rate. SD describes the finite translation orbit.

| D | Initial B exterior | Measured mean ± SD | Predicted mean ± SD | Centered RMS | Shape error | Harmonic 2 error |
|---:|---|---:|---:|---:|---:|---:|
| 260 | full | −.76071 ± .28740 | −.65046 ± .26354 | .02502 | .690% | .338% |
| 260 | tapered | +.35204 ± .02202 | +.35750 ± .02159 | .00147 | .688% | .344% |
| 300 | full | −.04540 ± .11110 | −.02773 ± .10381 | .00830 | 1.085% | 1.384% |
| 300 | tapered | +.18799 ± .00320 | +.19066 ± .00259 | .00070 | 1.085% | 1.385% |

The neutral model predicts +.39374 ppm at 260 and +.18554 at 300, independent of the exterior intervention. It captures most of the tapered mean and misses the full mean's sign at both separations. Measured changes are +1.11275 and +.23339 ppm versus +1.00796 and +.21839 predicted. At 260 the full centered error is close to the threshold of .02874 ppm. At 300 the small tapered pattern's centered error is 22% of its observed SD and the absolute tolerance controls the pass. The untapered D300 mean across shell radii ranges from −.022 to −.071 ppm. The model also predicts this radius dependence. These are conditional waveform predictions, not evidence for universal exact rates.

![Signed timing predictions across all five partner translations](transfer.svg)

The neutral shape prediction itself has relative RMS discrepancies of 2.16%, 2.00%, 1.13% and .99% in table order. At D300 it is as accurate as the charged model for total shape. The shift-dependent component is much smaller than the common quadrupole. The neutral model predicts no shift-dependent shape at all, so the harmonic test distinguishes the two calculations. Quadrature sensitivity is below 3e−7 absolute shape RMS. The weakest measured shift harmonic RMS is 9.64e−6.

## Diagnostics and interpretation

After inspecting D260 results, we examined the phase trajectories with the shift mean removed at every sample. In the full D260 case RMS relative error grows from .80% over 0–400 to 6.86% over 800–1100. Over the whole interval the errors are 5.65% full and 2.31% tapered at D260, 6.92% full and 6.98% tapered at D300. Early tapered D300 is an exception, with .059 microradian RMS error on a .013 microradian signal. Late agreement does not certify every early transient.

Enlarging the projected region after D260 scores reduced the D260 full mean error from .110 to .021 ppm at radius 140 and .035 at 180. These are support radii for the projected wave forcing, independent of the R88 measurement shell. The corresponding D300 full mean errors are .0045 and .0051 ppm. The revised D300 predictions were generated independently while measurements were running. Sensitivity to the overlap boundary is material. None of these revised scores replace the original predictions.

## Reproduction

44 GPU evolutions on cloudml2 GPU1, including matched unit and uniform references and separate angular sampling. D260 data here and D300 in far/ use identical solver sources. In a fresh directory use R488 inputs with the build scripts and sweep.sh, first for the files here and then the scripts under far/ with the same binaries. Only compact receiver traces and projections were retained. The independent CPU models and their code are in the sibling directories ../tide and ../far. The prediction manifests contain hashes and R80,88,96 predictions. Use sh check.sh 260 and sh check.sh 300 with the archived host or run score.py, phases.py and neutral.py locally with either distance as argument. Then run sensitivity.py and plot.py. The diagnostic angular_summary.py instead uses predicted norms for both terms. Independent finite-difference integration reproduces all calibrated scores to 6e−12 ppm. Numerical shell controls change the integrated predictions by less than .00012 ppm. Both separations use the same grid, timestep and symmetry, and no continuum-limit assertion follows.
