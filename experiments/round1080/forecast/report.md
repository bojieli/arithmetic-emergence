# R1080 · What changing the edge width should do to a finite clock

**W should cross the 1% path test between widths 80 and 100. M and P should pass on the complete path at every new width. Yet M should keep exceeding the second-half budget with the .046 correction.** The prediction concerns fixed R36 tracking and the uniform medium.

I read only the R1079 protocol before freezing all four widths (`freeze.sha256`), including the extra 140 specified in this assignment. The forecast (`predictions.log`) uses the [R1068](../../round1068/size/report.md) model with angular degrees 1,3,5, h=1 and dt=.0625 on the neutral-stripped R951 receivers. The isolated solution determines the response. No measured center positions or phases enter the forecasts.

## Primary forecast

Corrected means use projected age gain plus .046H over 880–960. Path is the weak unit action on the predicted demodulated trajectory with the R1058 45-sample velocity estimate. Errors are percentages of path. First and second denote corrected excess over half of the R1067 point ceiling before and after 450. All time offsets use microtime, while displacement is in wave-speed-one units for ε=.008.

| Width | Clock | x450 | Projected | Corrected | Path | Error | First | Second |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 80 | W | 1.4669 | 12130 | 11471 | 11326 | +1.284% | −75.5 | −231.1 |
| 80 | M | 1.5322 | 11989 | 11649 | 11599 | +.426% | −145.6 | +16.5 |
| 80 | P | 1.5338 | 12046 | 11657 | 11606 | +.443% | −58.8 | −61.5 |
| 100 | W | 1.4573 | 11728 | 11119 | 11054 | +.582% | −71.9 | −171.6 |
| 100 | M | 1.5180 | 11554 | 11262 | 11253 | +.081% | −146.6 | +46.9 |
| 100 | P | 1.5194 | 11593 | 11264 | 11258 | +.056% | −63.2 | −34.9 |
| 140 | W | 1.4306 | 10889 | 10370 | 10377 | −.061% | −62.5 | −98.0 |
| 140 | M | 1.4826 | 10678 | 10463 | 10488 | −.234% | −131.0 | +63.2 |
| 140 | P | 1.4837 | 10694 | 10457 | 10490 | −.310% | −60.1 | −13.8 |
| 160 | W | 1.4142 | 10460 | 9982 | 10001 | −.197% | −58.3 | −75.4 |
| 160 | M | 1.4625 | 10241 | 10056 | 10088 | −.313% | −122.5 | +63.1 |
| 160 | P | 1.4634 | 10251 | 10049 | 10089 | −.398% | −57.6 | −9.3 |

For width 120, already known, the model gives M second excess +59.20 versus R1067's +58.22. It predicts H₂ at 880 of −3.9 versus the measured +47.8. A near-zero slope in the coefficient test can therefore be unreliable.

## Why a good final reading can fail halfway

Use H₂(T)=H(T)−H(450) and the three terms of the R1068 variation. The instantaneous perturbation of normalized carrier magnitude p/s at matched phase is δp/s−p δs/s²−(p/s)′δA. Integrating these three terms gives the magnitude contribution, the scalar denominator contribution and phase alignment. The trajectory shift is included in p and s. In M the first-half H is negative for all four widths. Its second-half mean passes through zero.

| M width | Raw second excess | Magnitude contribution to H₂ | Denominator | Alignment | Mean H₂ | Corrected second excess |
|---|---:|---:|---:|---:|---:|---:|
| 80 | 112.7 | 1615 | −3349 | −359 | −2093 | 16.5 |
| 100 | 107.9 | 2237 | −3216 | −347 | −1326 | 46.9 |
| 120 | 91.1 | 2721 | −3080 | −335 | −694 | 59.2 |
| 140 | 71.7 | 3082 | −2943 | −323 | −184 | 63.2 |
| 160 | 53.2 | 3335 | −2808 | −311 | +216 | 63.1 |

Component check (`ablate.log`). The raw second excess falls but the correction changes from −96 to +10. Most of the width dependence of H₂ is already present at the end of the third ramp. At widths 80,120,160 it is −596,+717,+1596 there, followed by contributions −1497,−1411,−1380 between clearance and the late mean. Time split (`timing.log`). W differs. Its H₂ stays very negative, mainly because the magnitude term is negative. Its integrated velocity error cost relative to ideal point motion falls from 452 at width 80 to 114 at width 160.

With a general coefficient c, impose the first budget, each second budget at T=880…960 and total mean within 1% of path. Pooling W/M/P gives c in [.06074,.06406] at 80, an empty interval at 100 (lower .10355, upper .05920), and empty intervals at 140 and 160. This tests the split inequalities for endpoints that have cleared the pulse. It does not test all earlier prefixes or reproduce every unrestricted endpoint qualification of R1067. In M at width 140 the weighted pair of late intervals ending at 927 and 895 with weights .49614 and .50386 cancels c and leaves +67.43. At width 160 use 935 and 927 with weights .64130 and .35870 for +72.36. These pairs were selected from frozen predictions. The cancellation weights depend on the measured slopes in any direct test.

## Self-similar doubled trip

Scale the three centers to 480,900,1320, width to 240 and reporting window to 1760–1920. Keep ε, phase calibration procedure, detector widths and actual bodies fixed. The ceiling doubles to 21893.09. For a centered instantaneous average over an even receiver profile with fixed finite second moment, the acceleration drive is a spatial convolution of f′. Under dilation λ the second derivative correction to velocity is O(λ⁻²). The fractional kinetic cost of the velocity discrepancy is then O(λ⁻⁴). A direct quadratic shape correction from rate gradients would instead be O(λ⁻²) fractionally. Neither estimate includes resonant or freely evolving internal state changes.

| Clock | x900 | x1920 | Projected | Corrected | Path | Error | Corrected first | Corrected second |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| W | 3.0274 | .00510 | 22187 | 21838 | 21855 | −.080% | −99 | +44 |
| M | 3.0478 | .00460 | 22233 | 22085 | 21883 | +.920% | −175 | +367 |
| P | 3.0474 | .00145 | 22490 | 22134 | 21883 | +1.146% | −56 | +297 |

Scaling forecast (`scale.log`). From the baseline to doubled trip, the fraction of the ideal gain lost to velocity mismatch falls by factors 11.3,14.1,13.0 in W/M/P. The corrected age discrepancy fails the simple inverse-square expectation. M and P now exceed the total ceiling despite the improving velocity measure. In M, H₂ at the end of the last edge is +1377, and the further contribution through the late mean is +3122. The latter reverses sign compared to the width-120 baseline. The actual body evolves during the increased travel time, so one dilation does not establish an asymptotic power law. The predictions are coefficients at zero drive scaled to .008. The doubled displacement can amplify neglected cubic motion, quartic age and center interpolation effects.

Smaller time step (`checks/control.log`) .04 gives corrected second excesses +36.7, +366.2 and +295.4. The .046 mean relative path errors change by less than .014 percentage point. Halving spatial spacing for M (`fine/fine.log`) instead gives +365.70 second excess and +.901% total path error. Its endpoint offset changes from .00460 to .00635.

## Clearance and reproducibility

The endpoint clearance check (`clearance.log`) applies the 1% total criterion to bound each coefficient and then uses the independent age bound 1.008√(T²−x²). All late endpoints must be within the cleared region for this smaller admissible set. For M this also holds under just the monotone increment range and first budget. The W unrestricted prior can be too loose for the latter argument. The projected trajectory is evaluated only at integer times. Predicted centroid motion is an order-ε derivative and age an order-ε² coefficient. The inferred path uses a smoothed centroid while the phase detector uses the instantaneous one. Neither calculation proves attainment of the ceiling or that every finite-clock readout fails.

Run `sh round1080/forecast/replay.sh` from the root for the frozen checks. The last line invokes [compare.py](compare.py), reading only completed R1079 rows for the new widths after the freeze. Rebuild from this folder with `sh launch.sh`, `sh scale.sh`, `sh control.sh` and `sh grid.sh` in sequence. The compressed records contain, in order, projected gain, H, adjacent overlap gain, path, velocity cost, demodulated displacement and the three terms of H. The time step is .0625 except in the time-step check. Scale 2 doubles the reporting horizon, keeping the same output cadence.

## Measured comparison after nominal recovery

All twelve R1079 measurements (`measured12.log`) give RMS forecast errors of .043965 percentage points on the path error and 1.246814 μtime on the second excess. The weak clock passes 1% at 100 (+.565%) and fails at 80 (+1.280%). Mixed M passes 1% for all four widths while its corrected second excess is positive at each. At width 80 the numerical plane check exceeds that excess. See [R1079](../../round1079/scan/report.md) for sensitivity and the earlier seven rows (`measured.log`) for the interim comparison. Across all twelve the forecast overpredicts corrected gain by 3.42–7.73 μtime. The small second-half RMS partly reflects cancellation with a first-half bias. The extension to twice the trip duration is still a prediction.
