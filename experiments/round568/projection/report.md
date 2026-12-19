# R568 · A geometry-specific projected template predicts D280

R566 showed that D260 templates failed at D300. This round generated six projected CPU histories at D280 before blind data were supplied, then inferred five new source pairs using fixed-origin complex dipole and quadrupole ratios. It passed all cases. Reusing D260 templates failed all five.

## Projection and inversion

The source and receiver profiles are those used in R550. The CPU solver evolves the two outer B histories, projects their emitted field and compensating force through Legendre degree 8, blends the nonlinear response around r140, and solves the A equation. Templates are generated for exterior multipliers 0, ±1, i, opposite (−1,1), and mixed (i,1). Their scalar zero and timing response are evaluated at D280, then the two complex incident amplitudes are fit from the fixed-origin positive k2 ratios d=W₁/W₀ and s=W₂/W₀ over r20 and r40, t400…1080. The same Hann frequency interval −.50 to −.25 used by R561 is applied. The primary band estimator uses a conjugate-linear complex projection and a quadratic timing response. The separate compact first-difference estimator iterates four times to correct the even shape response. The complete protocol, template hashes and forecast are in this directory.

The projected D280 zero timing was +.24960217 ppm. The measured blind zero supplied independently by the scoring agent was +.24889489 ppm. The measured source timings at R88 were −.48340654, −.03867703, −.35389720, +.07292021 and +.19083740 ppm.

| Template and input | Pass | Worst amplitude error | Worst timing error | Corrected baseline error |
|---|---:|---:|---:|---:|
| D280 projected, both radii | 5/5 | .006621 | .001275 ppm | .000608 ppm |
| D280 projected, r20 only | 5/5 | .006553 | .001316 ppm | .000608 ppm |
| D280 projected, r40 only | 5/5 | .006900 | .001239 ppm | .000913 ppm |
| D280 projected, real part | 5/5 | .006569 | .001091 ppm | .000911 ppm |
| D280 projected, 16 frames, separate first differences | 5/5 | .00754 | .00190 ppm | .001194 ppm |
| D260 projected, all data | 0/5 | .547 | .437 ppm | .296 ppm |
| D260 axial, all data | 0/5 | .550 | .429 ppm | .295 ppm |

The exact hidden amplitudes inserted into the D280 timing equation gave maximum error .009684 ppm. This differs from the fitted prediction because amplitude and timing errors partially cancel. The fitted timing is still a valid blind forecast, while the exact-label computation is a diagnostic after reveal. The D280 predicted zero was off by .000707 ppm. Both errors are far below the .025 ppm gate.

## Interpretation and limits

The transfer requires a CPU model that knows the source profiles, separation, initial fields, axis, receiver profile, field-to-force coupling and boundary blending. These are explicit inserted assumptions. The result shows predictable local response within a model family. It does not demonstrate that a metric, tensor polarization or universal gravitational clock emerges from arithmetic dynamics.

The local measurement also assumes access to complex internal angular ratios. The R563 scalar experiments showed that permutation-invariant variance and k2 intensity can replace complex quadratures at fixed geometry, but R568 used the complex ratios. A same-dynamics detector and operational center, radius and time sampling have not been constructed.

The failure at D300 and success at D280 after model-specific projected recalibration establish geometry dependence. Interpolating D260 and D300 calibration data could be tested next. A stronger result would use a real counter instead of complex field data and test a fresh geometry. A single success at D280 is conditional evidence for a predictive reduced model.

## Replay

With ../../round408/clocks/.venv/bin/python, run reconstruct.py then score.py. Verify method.sha256 and forecast.sha256 with shasum -a 256 -c. The template generator runs bash generate.sh followed by bash receiver.sh. Rebuild in a separate directory preserving relative imports to avoid overwriting the blind hashes. The emit and wave .npy files are reproducible scratch. R561/projection/once.py supplies the band projection and R511/tide provides neutral field utilities. The CPU sources are regular angular Legendre expansions through degree 8, independently evolved outer histories with point-orbit neutral backgrounds, and a Gaussian interaction taper starting at r140. GPU tests are described in ../compact.
