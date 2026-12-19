# R522 — Changing the wave while holding the source core fixed

A clock can remember the radiation present in its initial environment. For A (.394591845) and C (.38798), B (.407) supplies the external wave. All profiles evolve in the original 25-component sector, D220 h2 dt=.1, t=900–1100. The five internal translations shift the carrier and its harmonics. R510 established that tapering only the k=±1 tail changed the late slopes.

## Independent wave translations

Hold B's interior at translation j. Beyond radius 160 translate the outgoing k=±1 component by l instead, interpolating over radii 100–160. Leave the mean and carrier untouched. The additive prediction uses the uncut and tapered R510 timing residuals U and T expressed in ppm of A's rest rate.

    prediction(j,l) = T(j) + U(l) − T(l)

The 20 off-diagonal AB cases have RMS error .198 ppm and maximum .359 ppm. RMS error is 1.55% of the original phase spread. All five original diagonal values entered the prediction. One unchanged diagonal was repeated as a pipeline check. For C the 20 held-out cases give .167 ppm RMS, maximum .2585 ppm, and .68% of the original spread. Both meet the registered thresholds.

## One clock with the exterior wave alone

Replace B by a uniform background at the leading scalar amplitude at the receiver. Keep only its initial k=±1 exterior field and momentum with the same smooth 100–160 ramp. Compare the phase-dependent part of the resulting isolated slope across five shifts to the measured U−T. Remove the mean in both experiments. For A the correlation is .99955 and RMS error 1.06 ppm against a 12.91 ppm signal. For C it is .99924 with RMS error 1.01 ppm against 25.48 ppm. At half time step the A correlation is .99980 with 1.07 ppm RMS error. Maximum measured speeds are below .00014. This test uses the same initial wave, while dispensing with subsequent emission and motion of the companion. It explains most of the response to the removed radiation. The absolute phase-independent offsets and the phase signal left after tapering require separate explanations.

See protocol.md for the fixed test, score.txt for the intervention matrix, and replay.txt for the single-clock test. Run sh collect.sh and sh replay.sh against /public-tools/r522 on cloudml2.

## Amplitude control

At A the original, reversed-sign, half and double incoming wave yield phase-dependent standard deviations of 13.900, 13.900, 6.951 and 27.792 ppm. The residual SD against signed linear scaling stays below .18 ppm. The translation-averaged shifts relative to no wave are −1.906, −1.906, −.477 and −7.625 ppm, consistent with quadratic scaling. Thus the signed phase pattern and the average effect respond differently. See linearity.txt.

C confirms the sign and amplitude control. Its original and sign-reversed phase SDs are 25.634 ppm, with 12.817 at half and 51.264 at double. The corresponding mean shifts are −1.965, −1.965, −.491 and −7.861 ppm. The maximum centered discrepancy from linear scaling is .088 ppm RMS.
