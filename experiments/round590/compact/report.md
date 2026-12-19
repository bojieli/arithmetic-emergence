# R590 · Hidden continuous source distance

Five fresh source pairs passed the predeclared joint test for distance, both complex input amplitudes, matched timing and correction. The projected three-anchor model underestimated every distance by 0.57 to 0.90 units. A prior calibration using axial data at 260 and 290 reduced the maximum distance error to 0.1012. A second method using four projected anchors and no axial calibration reached 0.2726.

The receiver's clock was observed on two spheres through a single labeled real counter. This is a controlled inverse problem with known launch design and time alignment. The same counter must be available at many positions, with the source axis, receiver origin, sampling radii and angular convention known. The experiment cannot establish a universal proper-time law or reconstruction from one point.

## Hidden data and scoring

Distances were independent uniform draws from [262,288] excluding the neighborhood within one unit of 280 and any integer. Each side has an independent exterior multiplier with uniform modulus 0.3–1.1 and uniform phase for the k1 Fourier component in both Cauchy fields. All runs share the R579 reflected outer B profiles, central A, j0 common shift, h=2 and dt=.05. Source centers lie at ±D. A nonce protects the labels in the initial SHA256 commitment. Only the uncompressed fixed-length array of raw Legendre degrees 1 and 2 of a single real counter at radii 20 and 40 over t400…1080 was supplied for prediction. All matched flat and zero runs were withheld.

Methods were frozen before blind data release. Both forecasts were hashed before downloading labels. The commitment verified, the archive had fixed metadata, and its array agreed bit for bit with the replay. The controls use the phase rate over t900…1100 after subtracting matched uniform drift, incoming field on R88 and kinematic term. Correction error compares the measured rate after subtracting the predicted exterior contribution to the rate after suppressing both initial exterior k1 components. The zero intervention retains other wave components. The angular observation and timing windows overlap, so the method is an inference from waveforms and has no strict future prediction interpretation.

| Case | D | Primary D estimate | R88 measured ppm | R88 forecast ppm | Worst complex error | Absolute correction error ppm |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 281.5595 | 280.6964 | .193841 | .199410 | .01000 | .001441 |
| 1 | 283.0940 | 282.1946 | .041012 | .043681 | .00776 | .001597 |
| 2 | 282.4754 | 281.6646 | .066274 | .074579 | .01311 | .004403 |
| 3 | 271.4703 | 270.6596 | .144615 | .155309 | .00897 | .006435 |
| 4 | 262.2344 | 261.6636 | −.403003 | −.390125 | .00930 | .004015 |

## Model dependence

The [primary method](../distance/protocol.md) interpolates a constrained angular model and applies joint inversion on temporal differences. The [compact comparison](secondary.md) relaxes the angular response to eight independent coefficients to estimate D, then fits amplitudes in the .68–.92 frequency band with a separate spectral model. Both methods draw from the same projected CPU solution family. Four anchors add 270 to 260,280,290. All errors below are absolute maxima across the same five cases.

| Estimator | Joint passes | Distance | Complex | Timing ppm | Correction ppm |
|---|---:|---:|---:|---:|---:|
| Threshold, strict | | 1 | .02 | .025 | .025 |
| Primary projected | 5 | .8994 | .01311 | .01288 | .00644 |
| Primary plus prior axial calibration | 5 | .1012 | .01414 | .00406 | .00449 |
| Four-anchor primary variant | 5 | .9102 | .01349 | .01825 | .00649 |
| Linear endpoint interpolation | 0 | 1.2633 | .08160 | .02071 | .03846 |
| Four-anchor compact | 5 | .2726 | .01571 | .00322 | .00528 |
| Three-anchor compact | 4 | .1980 | .02880 | .01149 | .01291 |
| Four-anchor compact with 16-frame ranging | 2 | 1.6884 | .04072 | .01863 | .01103 |

Linear interpolation met the timing threshold in every case yet missed the joint goal in all five. Shortening the record for distance estimation alone also caused failures, even though spectral recovery still used all 681 frames. Three of the five draws clustered near 282. Coverage across distances remains limited.

## Numerical checks and limitations

* Source placement (`verifiedpositions.txt`) replays each isolated outer source on a reduced launch grid through both initialization functions. Fields agreed exactly across launchers and with the reflected partner for equal test amplitudes. Odd D=265,275,285 lie midway between grid points. Eight-point peak interpolation recovered these centers to 8e−14 and the hidden distances to 6.3e−6. A three-point parabolic fit on the hidden cases stayed within .0018. Reconstructing omitted r=.25-spaced profile knots from every second knot inside r60 gave a maximum field error of 2.51e−9. This checks launch interpolation only. Finite-resolution evolution remains a possible source of bias.
* Replacing 64 with 32 angular quadrature nodes shifted the R88 score by at most .000094 ppm. Doubling the derivative step changed it by at most .000016 ppm. Shell choice matters more. Case 4 rates at R80,88,96 were −.36216, −.40300, −.44780 ppm. The comparisons use the same specified shell in model and measurement.
* After reveal (`gain.txt`), multiplying all raw angular data by .99 while retaining fixed template scale pushed one compact distance error to 1.045. Allowing the fitted background coefficient to float and dividing the waveform by that coefficient before the spectral fit removes sensitivity to a constant positive common gain by homogeneity. Gains .85,1,1.15 gave identical results to reported precision. Worst distance error was .5881 and worst timing error .00315 ppm. These are repeat analyses of the same waveforms. The test assumes one constant gain across all radii, degrees and times, with no additive noise.

## Replay

Run from this directory with NumPy and SciPy. Run `python verify.py` to check hashes, redaction, timing and scores. Run `python position.py` to check placement and `python fit.py` to replay compact predictions. Run `python gain.py` for the post-reveal control. The primary forecast code lives in [distance](../distance/). See scores.csv (`scores.csv`), verification.txt (`verification.txt`), prereg.sha256 (`prereg.sha256`), secondary.sha256 (`secondary.sha256`), frozen.sha256 (`frozen.sha256`), and projection.sha256 (`projection.sha256`). Only compact observations were retained locally.
