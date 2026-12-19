# R518 — A slower clock carried by a moving object

## Initial test on R503

Measure the period of the local counter amplitude independently of the rapid carrier phase. On each 125-component cylindrical run, fit a sinusoid plus linear drift to the log ratio of moving and resting central amplitudes, scanning periods from 100 to 4000. The rest divisor removes common preparation drift but can mix in its own oscillations. Compare to the rest periods registered by R513 using stationary radial perturbations. A second readout uses the oscillation of the phase rate after subtracting motion. Only the amplitude fit is independent of the velocity prediction. The estimates use t=100…2050, h=1.5 dt=.05.

| Profile | Motion | Speed | R513 predicted period | Amplitude period | Fit R² | Period × √(1−v²) |
|---|---|---:|---:|---:|---:|---:|
| Uniform | Small kick | .09620 | 730.73 | 730.74 | .456 | 727.36 |
| Uniform | Strong kick | .43470 | 807.79 | 809.88 | .992 | 729.36 |
| Mixed | Small kick | .09623 | 714.03 | 713.73 | .543 | 710.42 |
| Mixed | Strong kick | .43490 | 789.32 | 788.76 | .997 | 710.26 |

The uniform and mixed stationary estimates are 727.36 and 710.73 over the initial R513 interval. Extending the rest histories gives 731.79 and 707.23. The third weak profile spans less than one cycle here. Its 2051 estimate misses the two-cycle criterion. The first two profiles provide about 2.4–2.7 cycles. Fits at the smaller speed explain only about half the variation. Initial R503 minima were known before the independent radial calculation. These results motivate the matched disturbance trial and should not be treated as a blind confirmation.

The uncorrected slope of the carrier along a moving track is sensitive to the instantaneous speed. In exploratory analysis of the first 1500-unit mixed run, the raw phase-rate fit at t≥100 returned 1123 on peak tracking and 733 on centroid tracking. Removing the predicted motion contribution using 101-sample linear slopes brings these periods to 787 and 787. This second readout explicitly assumes the kinematic timing law. The amplitude fit does not need this correction.

## Matched perturbation

The 12 GPU jobs following R503 measure the difference between ±.005 internal perturbations around rest and prepared v=.5 boosts, with an additional mixed pilot on cloudml3. They are in progress. Use sh traces.sh and the R408 Python environment to run fit.py. The local trace archives contain both carrier readouts and both position estimates. Larger raw files remain on the three respective hosts.

## Independent checks and pilot

The distinct readout in R521 finds window sensitivity, especially for the unperturbed boosted control. Its moving-only amplitude produces an inferred speed near 1.002, while dividing by an evolving rest amplitude can bias the inferred speed to 1.244. We therefore use the simultaneous ± launches at the same velocity to isolate an imposed internal perturbation. R513 finds that an independently predicted amplitude oscillation at the proper period explains much of the detrended clock error in the kick runs. Its frequency and the motion-corrected phase rate are not independent velocity measurements.

The mixed h2 dt=.1 pilot measured a 709.03 resting amplitude period and 810.60 moving at .49904. The inferred rest period from the latter is 702.45. The phase-rate periods are 708.86 and 802.44. The pilot resolves a substantial slowing, with a discrepancy around 1–2% in period, before refinement. See fits.txt and refresh.sh.

## Matched results at half speed

![Measured slow oscillations in lab and motion-corrected time](breathing.svg)

Both .39459 profiles at h=1.5 dt=.05 span at least two slow periods over t=200–2050. Each slow rate is the ratio of the rest to moving period of the log amplitude difference. Each fast rate averages the two signed carrier slope ratios to their corresponding isolated reference. The prediction averages √(1−v²) using speeds from peak positions, separate for each sign. Ratios below are dimensionless.

| Orientation | Rest period | Moving period | Slow rate | Fast rate | Predicted |
|---|---:|---:|---:|---:|---:|
| Mixed | 709.36 | 816.88 | .86838 | .86615 | .86621 |
| Uniform | 730.49 | 848.52 | .86090 | .86622 | .86631 |

The slow-rate deviations relative to prediction are +.25% and −.63%. Starting at t=400 changes these to +.53% and −.15%. The later uniform window has only 1.94 moving cycles. The frequency fits use no predicted speed. The two signs change the measured speed by less than .00008. The carrier errors are −58 and −96 ppm of the rest rate. At h2 dt=.1 the mixed carrier missed by −165 ppm. A finite-grid offset remains unresolved. These launches impose the boost and initial amplitude change. The no-contraction comparison is R526.

For local replay use the R408 Python environment for fit.py, ratios.py and plot.py, in this directory. The fitted values in ratios.txt use the two-decimal periods in fits.txt. The graph uses central amplitude differences from the measured trajectories and independent vertical normalization.

At the finer mixed grid h=1.25, dt=.05, measured speed .499863, the two ratios are .866843 (slow) and .866081 (fast) versus .866104. The phase-rate discrepancy falls to −23.6 ppm. The amplitude-period discrepancy falls to +.085% using 200–2050, but is +.351% over 400–2050. Window sensitivity exceeds the smaller offset. No precision claim below that variation is justified.

## Full endpoint check

The shared phase-rate filter above drops 50 samples. The amplitude and linear phase slopes require no filter. Use qualify.py for the planned endpoint 2100, retaining the shorter analysis above for sensitivity. All measurements (`qualification.csv`) include both starts and trackers. At h=1.5 the mixed and uniform .3 preparations pass the duration and spread criteria with initial slow errors −.089% and −.277%. Mixed at .5 passes with +.174%, falling to +.014% at h=1.25. Uniform .5 fails the later cut at 1.998 cycles. At .65 both profiles fail the later duration cut, with initial errors +1.63% and +3.49%. R528 extends those measurements. The .5 precision varies with analysis window.

The remaining h=1.25 pairs finished. At .3 the slow discrepancy is −.108% with −.41 ppm carrier discrepancy. At .65 the errors are +.928% and −181 ppm, down from +1.627% and −382 ppm at h=1.5. The later fine window has only 1.855 cycles. Both high-speed comparisons require R528's longer measurement.
