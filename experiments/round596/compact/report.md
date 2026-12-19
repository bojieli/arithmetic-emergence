# R596 · Can a single real counter forecast a later clock reading?

With both sampling origin and gain hidden, the primary projected model passed **2 of 5** fresh cases. All three failures selected a start exactly 16 frames late. A separately frozen method comparing several plausible origins while varying distance recovered all five. A second experiment also hid the fractional sample period. A model using earlier measured waveforms passed that test on the same five launches. Omitting its empirical calibration caused all five to fail.

## What was hidden

The five independently drawn source pairs use the R590 launch with two complex exterior k1 multipliers and mirrored B locations at ±D. Distance D is continuous uniform on [262,288] outside a one-unit neighborhood of 280. All five draws landed below 274, limiting coverage. Internal translation j0, field law, background preparation, grid, time convention, labeled first real counter, spatial origin, source axis and sampling radii 20 and 40 are given. Each forecast gets only the counter's unnormalized dipole and quadrupole on those two spheres over 361 consecutive frames. Gain is constant and positive, uniform on [.8,1.2]. These are spatially distributed observations.

Both studies predict the same later timing score over t900…1100. The residual at shell R88 subtracts the matched uniform reference, incoming field and kinematic term. The score for correction compares the residual after removing the inferred exterior contribution to an actual matched evolution with both initial exterior k1 amplitudes zero. That control retains other waves. Worst shifts from changing angular quadrature or derivative step were .000079 and .000016 ppm. The shell choice still matters, as shown by R80 and R96 in verification.txt (`verification.txt`).

Each case requires distance error below 1, absolute gain error below .02, complex amplitude errors each below .02, and timing and correction errors each below .025 ppm. The first test also requires the exact integer time. The second requires time error below .01 and fractional period error below 20 ppm. These thresholds test reconstruction given the specified waveform family. They do not supply a universal law of clock rates or a self-contained time standard.

## Integer origin

The input starts at an unknown integer t400…520 and ends at or before t880. The [primary estimator](../time/protocol.md) chooses time by matching differences at one projected distance, then estimates distance, gain, source pair and timing. On development crops another candidate was known to yield a near-periodic alias. A [secondary estimator](../time/alias.md) retained five candidate starts and optimized distance and gain at each before selecting the start. Both were frozen before release. The latter matched every start and passed even with a stricter 1% relative gain error limit.

| Case | True start | Primary | Five-candidate | Actual D | Actual ppm | Five-candidate ppm |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 434 | 450 | 434 | 264.0403 | 0.018949 | 0.026797 |
| 1 | 475 | 491 | 475 | 262.3868 | -0.514798 | -0.507193 |
| 2 | 432 | 432 | 432 | 273.0174 | -0.214848 | -0.212733 |
| 3 | 483 | 499 | 483 | 266.7625 | -0.08263 | -0.075508 |
| 4 | 512 | 512 | 512 | 272.748 | -0.07614 | -0.066754 |

Two additional estimators use the [compact protocol](secondary.md). The raw fit uses eight unconstrained response columns plus a background coefficient for gain. It screens 121 starts, profiles five candidates over distance and fits amplitudes in the .68–.92 band. The empirically calibrated version adds a quadratic in distance at each waveform coordinate fitted to residuals between the projected model and 25 prior measurements in R563,566,572,579,590. Its rate coefficients still come from the projected model. All results below are maxima over the same five cases.

| Estimator | Joint passes | D | Gain | Complex | Timing ppm | Correction ppm |
|---|---:|---:|---:|---:|---:|---:|
| Primary projected | 2 | 9.089 | .03869 | .32024 | .20622 | .16788 |
| Five-candidate projected | 5 | .362 | .00111 | .00811 | .00939 | .00335 |
| Compact projected | 0 | .930 | .00696 | .04075 | .02247 | .02456 |
| Compact prior calibration | 5 | .0301 | .00025 | .00833 | .00671 | .00413 |

The compact projected model recovered all five starts and met both timing gates. It failed the joint test on every case because at least one source amplitude was too far off.

## Fractional origin and cadence

The [second panel](secondary_fraction.md) independently drew continuous start, gain and sample period in [.998,1.002] on the same five launches. Cubic resampling used only stored frames t400…899. The latest permitted sampling site was t880.72. The fit allows a stretch of the sampling grid and continuous origin and minimizes waveform error jointly over these variables, gain, D and complex amplitudes. The primary fractional implementation uses the 25-waveform calibration above. Its uncalibrated counterpart keeps the same inversion and drops the added residual. The five cases supply paired contrasts. They do not double the number of independent launches.

| Model | Joint passes | Start | Period ppm | Gain | D | Complex | Timing ppm | Correction ppm |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Prior calibration | 5 | .00149 | 4.59 | .00142 | .1293 | .00824 | .00758 | .00307 |
| Projected alone | 0 | .02377 | 137.94 | .02200 | 1.5603 | .05033 | .02765 | .02186 |

With projected waveforms alone every cadence estimate was too low by 68–138 ppm. The prior empirical correction has substantial leverage over time recovery. The geometry agent's separate exploratory fractional variant was frozen after the blind archive was physically present and before they reported examining it. See [time](../time/) for that variant. The two compact fractional forecasts in this table were both specified before retrieval.

A post-reveal resampling check (`resampling.txt`) altered the observation interpolation only. Fifth- and seventh-order splines kept the worst cadence error below 5.12 ppm. Linear interpolation pushed all cases beyond 53 ppm and the worst to 112 ppm. Native finer-step target measurements remain untested, as do unknown source classes, varying gain, and measurement noise.

## Audit and reproducibility

Both label files were committed with independent nonces before release. All compact forecasts and both integer geometry forecasts were frozen before obtaining labels, matched controls or full observations. The integer blind archive reproduced exactly and fractional replay agreed within 1.1e−19. The GPU run completed after the R595 completion file, process exit and slot checks on cloudml2 GPU1. The R590 executables were reused with identical launch laws. See prereg.sha256 (`prereg.sha256`), secondary.sha256 (`secondary.sha256`), fraction.sha256 (`fraction.sha256`), frozen.sha256 (`frozen.sha256`), fractionforecast.sha256 (`fractionforecast.sha256`) and projection.sha256 (`projection.sha256`).

From this directory run `python clockscore.py` with NumPy and SciPy to verify both panels and regenerate scores.csv (`scores.csv`) and fraction_scores.csv (`fraction_scores.csv`). Reproduce the compact forecasts with `infer.py`, `calibrate.py` and `clockpredict.py`. Run `resampling.py` for the interpolation check. Development checks include checkcal.txt (`checkcal.txt`) and fraction.txt (`fraction.txt`) on the earlier R590 cases with those cases withheld from the calibration.
