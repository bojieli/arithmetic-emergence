# R991 · The P clock has two different directional problems

**At the P center, accumulated overlap includes an extra −12.97 ppm on average from changes of internal shape.** Switching to a local phase measurement reduces the even error to +.76 ppm. The opposite launch signs still give −39.45 and −23.11 ppm, an odd drift of −8.17 ppm. None of the tested detectors brings both P metrics below 2 ppm. W passes both with the original readout.

W and P were known when this diagnosis began. M arrived after the initial scoring. The methods (`methods.sha256`) are fixed for replay. All numerical claims concern the archived R969 arithmetic walk at the given spacing and launch.

## Common comparison

Use R36 tracked channels, separately calibrated on the matching rest orbit in the same walk. On 480–680 the measured velocities relative to rest predict P shifts −31.829 and −32.250 ppm. W predictions are −32.577 and −32.556. Each table entry is the even residual / odd drift in ppm. Even is the half sum of signed shifts less the half sum of predictions. Odd is the half difference of measured shifts, as in R969. The speed predictions themselves have odd parts +.211 P and −.011 W.

| Detector | W | M | P |
|---|---:|---:|---:|
| Accumulated neighboring overlap | −1.576 / −.304 | +3.429 / +9.780 | −12.201 / −9.704 |
| Instantaneous match to isolated k2 vector | −1.217 / −.658 | −1.862 / +2.874 | +.759 / −8.173 |
| Launch-axis projection | −1.213 / −.660 | −1.871 / +2.906 | +.765 / −8.202 |
| R941 intrinsic coordinate, raw | −1.213 / −.660 | −1.870 / +2.906 | +.764 / −8.203 |
| R941 species correction | −3.494 / −.278 | −10.182 / −10.113 | +14.082 / −25.047 |
| R961 pooled five features | +1.276 / −3.666 | +2.245 / −3.969 | −3.815 / −.418 |
| R961 pooled three norms | −1.411 / −.377 | −1.371 / +7.458 | −3.118 / +.069 |

The instantaneous match solves for the nearby point on the isolated complex trajectory whose overlap has zero phase. Its search uses the nominal frame as a starting guess and fits shifts below one frame. The launch projection only needs an oriented starting vector, dense winding and the isolated phase inverse. For R941, C is the isolated ellipse-smoothed W coordinate in the same walk. The exposed accumulator uses the existing uniform-medium tangent coefficients and no speed input. Calibrating separately on each rest profile is still necessary. Each slope is evaluated in the external rest frame. This tests detectors at supplied tracked locations.

## Geometric contribution

Normalize each k2 vector and rotate out its phase relative to launch. Call the resulting path u. Up to the checked unwrapping convention, accumulated phase is the launch projection plus the sum of arg⟨uₙ,uₙ₊₁⟩. Apply the same split to rest and subtract. With the rest overlap inverse held fixed, replacing only the shape path by its rest value changes P from −53.944 to −39.476 ppm on the positive launch and from −34.536 to −23.072 ppm on the negative launch. Hence the relative shape contributions are −14.468 and −11.464 ppm. The analogous W terms are −.006 and −.719. In the R945 uniform high-strength P run the term was −.003. This finite-path geometric contribution uses the launch-defined phase convention.

Two exact decompositions help distinguish changes to the path. First write u = u_rest + d at each frame. The cross terms with the resting path contribute +16.13 and +24.35 ppm. The neighboring self-overlap of d contributes −30.60 and −35.81. These are assigned by multiplying each fractional increment by log(1+w)/w, where w is the total fractional change in the resting overlap. Use the secant of the age inverse for the accumulated phase correction. The normalized vector departure RMS is .00531 and .00474 for P, versus .000041 in the uniform run. Decomposition (`geo.txt`)

Second, resolve both full paths into even and odd sectors under inversion of the two remaining five-valued labels. Split each increment by its imaginary overlap times the common angle-to-imaginary-part ratio. The matched P internal even/odd terms are −16.76/+2.30 for positive launch and −8.91/−2.55 for negative launch. The contribution common to the two directions comes almost entirely from the internal even sector. Actually deleting the internal odd sector gives −12.07 ppm even residual and −12.13 ppm odd drift. The sector split is distinct from reversal of the physical velocity. Full paths (`absolute.txt`), sector deletion (`parity.txt`)

## Why the shape adjustment fails

For each feature j with contribution gⱼ to the R941 rate predictor, integrate −gⱼ dC/(1+Σg) by trapezoids, then apply the secant of the isolated inverse. This allocates the actual difference between corrected and raw values, including the common denominator. Feature effects below are contributions to the P rate in ppm.

| Sign | Neutral variation | k2 norm | k1 norm | Circularity | Concentration | Net |
|---|---:|---:|---:|---:|---:|---:|
| Positive | −14.54 | −13.25 | −5.35 | +45.57 | −15.96 | −3.53 |
| Negative | +34.68 | +26.83 | +1.33 | +57.02 | −89.70 | +30.16 |

The k2 norm changes by +119 and −244 parts per million of the absolute feature scale at matched phase. The normalized channel mean has shifts −33 and +50 ppm. These measurements include the object's own field. The large opposing circularity and concentration effects show why transferring the original P coefficients is sensitive. Replacing the two shape features with the pooled norm-only fit reduces the odd component but misses the even tolerance by 1.12 ppm. It also fails the odd test separately on each half-window.

## Controls and scope

- Apertures 28, 36 and 42 give P odd rates −9.692, −9.704 and −9.700 ppm. Even residuals span only .004 ppm. Full channel banks are available only at R36 and the fixed site. The latter gives +62.40 ppm even error for overlap and +196.91 for the R941 corrected P clock.
- The P launch projection's two half-window even errors are −.45 and −1.84 ppm, with odd drifts −2.63 and −4.77. The combined slope need not average the two slopes. The wider 450–712 interval gives +.64 and −7.14. The R941 correction passes only the second half, with +.84 and +.05. See the [window correction](correction.md).
- Densifying the isolated calibration fourfold by degree-15 interpolation changes corrected P rates by less than .005 ppm. This tests interpolation sensitivity with the available data. Density control (`density.txt`)
- As an exploratory check, use the walk cell corrector and approximate the spatial gradient from the motion-induced time tilt. Adding hχv∂tX/c to undo the leading tilt changes P overlap by less than .77 ppm and projected rate by less than .27. The corrected P shifts change by +29 and −19 ppm. This approximation cannot reconstruct actual spatial gradients from the center alone. Cell check (`walk.txt`)

The shape-path contribution explains the main sign-averaged discrepancy in the overlap measure. The remaining directional term has no identified unique cause here. The mixed propagation law, asymmetric launch environment and signal-dependent tracking all remain possible contributors. A detector change alone cannot demonstrate a universal rate.

Run `sh round991/direction/replay.sh` from the project root for combined scores (`combined.txt`) including M. The archive label l denotes W. No model is fit to these outcomes.

## M transfer and a moving reference

The frozen analysis (`combined.txt`) gives M overlap shifts −18.735/−38.294 ppm. The matched shape path contributes +12.185/−1.560 ppm. Launch projection removes most of this asymmetry, giving −30.907/−36.720. None of the M detectors passes the original two 2 ppm tests together.

The supplementary drift check (`drift.txt`) uses velocity in the common laboratory time of both archives. For a moving reference clock at velocity u, predicted rate relative to it is sqrt[(1−v²)/(1−u²)]−1. Using only the velocity difference omits a leading term −u(v−u). For M, u=−.00039827 and laboratory v=+.00758200 and −.00840358. The ratio predicts −28.665/−35.231 ppm versus −31.843/−32.043 from relative velocity alone. Instantaneous integration with demodulated finite differences changes either ratio prediction by less than .002 ppm.

| Clock | Rest drift | Predicted odd from velocity difference | Predicted odd from laboratory ratio | Launch projection odd residual against ratio | Even residual against ratio |
|---|---:|---:|---:|---:|---:|
| W | −.00000276 | −.011 | +.012 | −.672 | −1.213 |
| M | −.00039827 | +.100 | +3.283 | −.377 | −1.866 |
| P | −.00001184 | +.211 | +.305 | −8.508 | +.765 |

This accounts for most of M's projected directional term if the reference drift represents actual motion. The measured slope of the tracked center can include shape migration. The ratio changes the criterion to an odd *residual*. Both M residuals are then within 2 ppm on the primary window, while the individual positive launch misses by −2.243 ppm. The 450–712 window gives −1.569 even and +1.029 odd. The second half 580–680 gives −2.359 and +3.213, failing both. M overlap still misses with +3.434 even and +6.496 odd. P would need rest drift around +.00105 to account for the launch projection's odd term, opposite in sign to the observed drift.
