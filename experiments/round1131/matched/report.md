# R1131 · A full-run pass hides a failure on nearly half the intervals

**At v=.5 the reduced-amplitude preparation gives +490.89 ppm over the full inverse-age comparison. Its worst error reaches +1830.70 ppm.** Of 11,744,281 overlapping windows spanning at least 1000 proper units, 5,525,518 are above +500 ppm and 111,634 below −500 ppm. The total failure fraction is 47.9991%. The [axial control](../../round1126/axial/report.md) passes every interval.

## Comparison

Keep the R1126 preparation's carrier, advection convention, positive chirality, solver and detector. Instead of reducing longitudinal width, retain the widths and reduce the field peak by 1/√γ. Use h=1, dt=.05 in the R=4800, z=±7000 cylinder with fixed boundaries. The [protocol](protocol.md) was frozen before launch. An initial preflight draft misread the sign from the native rather than the amplitude row of R1114. The positive prediction in the final protocol matches the measured lab sign. The predicted maximum failure and ordering also hold.

The detector at ρ=10, z=.5t compares first-harmonic phase to [R1123 rest](../../round1123/timestep/report.md). Lab fits both slopes over 2000–8000 with the expected dilation removed. Matched resamples rest at t/γ. Inverse maps moving phase through the measured rest calibration. All rate errors in ppm.

| Preparation | Lab | Matched | Whole inverse | Worst ≥1000 | Worst ≥3000 |
|---|---:|---:|---:|---:|---:|
| Reduced amplitude | +630.67 | +473.69 | +490.89 | 1830.70 | 836.38 |
| Reduced width | +163.93 | +7.03 | +4.93 | 35.58 | 14.39 |

Full scores (`reference.log`). The worst intervals for the reduced-amplitude preparation are 6720–7875 and 4130–7874 respectively. Increasing the minimum duration to 3000 leaves 1,447,623 of 3,216,916 intervals above +500 ppm. The maximum absolute age discrepancy is 4.342. Four times the shorter minimum is still substantially shorter than the full 5196-unit interval, so a whole-run average does not settle the window criterion.

## Interpretation and verification

Launch energy divided by γ times rest is .999805 and .999897 respectively. The reduced-amplitude arm retains .80779 inside radius 100 at late times and passes 21 of 21 current readings. Its minimum late fundamental magnitude is 1.289 times launch. It remains localized. Matching total energy to this accuracy is insufficient to match the time history. Early mean-field RMS relative to equal-age rest is .001077 in vacuum units, rising to .004276 in the evaluation window. Late relative complex fundamental RMS is .9735 and the phase difference divided by m has RMS 2.426. See the retarded calculation (`../../round1134/native/early-test.log`) for early predictions using envelope shape.

The measured intensity center (`track.log`) has speed .500530. Updating both position and speed yields +628.62 ppm lab. Quadratic centered smoothing over 201, 501 and 1001 samples followed by proper-time integration yields inverse maxima 1823.02, 1826.67 and 1808.59 ppm. The offline detector uses an aperture centered on a supplied ray. None of these choices rescues the clock.

Run `sh replay.sh` here to verify and rescore. The raw audit (`remote.log`) agrees within 2.8×10⁻¹⁷ on detector channels and 1.16×10⁻¹³ on E100. An independent interval maximizer agrees to within 2×10⁻⁹ ppm. Using the other rest cylinder (`score.log`) changes individual inverse intervals by less than 4×10⁻⁸ ppm. These tests are restricted to the homogeneous five-field sector. The intervals overlap extensively and failure fractions do not estimate a population probability.
