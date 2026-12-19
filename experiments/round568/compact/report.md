# R568 · Predicting the response at a new separation

At separation 280, the geometry-specific projected calculation recovered both hidden amplitudes and the held-out timing for all five pairs. Its worst amplitude error was .00662 and worst rate error .00128 ppm. **Neither unchanged D260 method passed any of the same five cases.** Part of the small timing error comes from cancellation between the model's rate error and the error in amplitude recovery.

## What was held out

At D280 the GPU experiment used five fresh independent amplitude pairs, outer k1 variation as in R550, one known translation j=0, fixed x=0 positive k2 internal carrier convention, h2 dt=.05. A remote OS-random draw generated the labels with a nonce before launch. GPU outputs for the both-zero and uniform control, timing data, source amplitudes and centroid were withheld. Only after checking the six CPU template and method hashes did we release blind.npz containing the complex spatial ratios W₁/W₀ and W₂/W₀ on fixed spheres r20 and r40, t400–1080. The CPU solver generated templates for this geometry without any observed D280 calibrations. It used separate B source histories, nonlinear angular response around A and finite matching radius 140.

Forecast digests were checked before retrieving data. Verification checks the commitment, replays the measurements, and compares inferred and true input forecasts. The maximum discrepancy between replay and released ratios was below 4×10⁻¹⁸. The measured both-zero R88 j0 rate residual was +.24889489 ppm, vs +.24960217 ppm projected. Both-zero denotes the prescribed exterior intervention. The core and other modes remain present.

## Scores

Pass criteria per case were both complex errors below .02, and absolute errors below .025 ppm in the rate and the baseline-corrected result. Corrected error equals the discrepancy between predicted and observed nuisance shifts in magnitude. The measured timing window is 900–1100 at R88. The geometry-specific CPU estimates use the same D280 projected calibration. Their success is correlated.

| Inversion | Max amplitude error | Max rate error ppm | Max corrected error ppm | Passes |
|---|---:|---:|---:|---:|
| D280 CPU, frequency band | .00662 | .001275 | .000608 | 5/5 |
| D280 CPU, real part of complex ratios | .00657 | .001091 | .000911 | 5/5 |
| D280 CPU, full first differences | .00829 | .001304 | .000890 | 5/5 |
| D280 CPU, first 16 frames differenced | .00754 | .001901 | .001194 | 5/5 |
| D260 CPU, frequency band | .54690 | .436683 | .296272 | 0/5 |
| D260 measured calibration, frequency band | .54951 | .428962 | .295035 | 0/5 |
| D280 CPU, actual input after reveal | 0 | .009684 | .008977 | 5/5 |

The temporal band method uses a Hann window at angular frequencies strictly inside (−.50,−.25). The separate direct first-difference method fits the real and imaginary components of S=(L+R)/2 and D=(R−L)/2 on both complex ratios. The real-part control still assumes access to complex projections and normalization. These results motivate a test with an actual single labeled real counter.

## Cancellation and scope

Feeding the true inputs to the projected quadratic timing function after reveal produced five positive errors averaging +.005569 ppm. The blind estimated common and differential components had complex gains approximately 1.00788+.00011i and 1.00516−.00185i relative to truth. The changed power terms contributed −.004524 ppm on average and the linear terms −.000157 ppm, leaving +.000889 ppm. The excellent end-to-end rate accuracy should be read together with the larger underlying model error.

The measured zero-exterior control changes from .25214 ppm at R80 to .24570 at R96. One unknown pair changes from −.00961 ppm at R80 to −.06956 at R96. Altering quadrature or shell differentiation at R88 changes rates by under .000012 ppm. These tests assess prediction in a specified geometry and measurement convention. They assume the profiles, spatial and temporal origins, orientation, carrier, aperture and separation are given. Nothing here identifies them from arbitrary observations.

Run verify.py and cancellation.py from this directory using the round417 relational environment. See scores.csv, verification.txt, cancellation.txt, the frozen digests, and ../projection for template generation and reconstruction.
