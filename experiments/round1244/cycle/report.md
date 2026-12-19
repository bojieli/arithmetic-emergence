# Two localized rhythms can agree during a change of vacuum and drift after its return

The [R1241 plateau](../../round1241/scalar/report.md) leaves open whether two clocks agree throughout a complete cycle. Both tested clocks in the envelope preparation passed the 500 parts per million test during the rise, plateau and return examined separately. After the return they accumulated a measurable error. The full-cycle threshold failed for both preparations.

## Complete cycle

Use the [R1242](../../round1242/binding/report.md) nonlinear radial system. An initially distant neutral shell changes the empty central scalar from 1 to 1±.02 over times 112–208, holds it until 368 and restores it over 368–464. The initial displacement and velocity are determined by the free radial wave solution. The driven clock core is initially identical to its stationary reference. The predicted age is the integral of the empty central scalar, giving a final shift of ±5.12. The observation uses the first radial site, field velocity and the fixed vacuum masses, with separate phase inversion against the undriven record. The reference trajectory and integrated background are supplied for validation. The clocks were selected in earlier experiments.

The table gives worst absolute errors in ppm over the two signs, individual readings and their difference. The calculation uses intervals with predicted duration at least 32, sampled every .5. It includes h=1,.5,.25 with dt=h/4 and h=1 with dt=h/8. Intervals overlap.

| Preparation | First ramp | Plateau | Return ramp | After return | Full record | Maximum final age error |
|---|---:|---:|---:|---:|---:|---:|
| Envelope | 239 | 384 | 402 | 681 | 681 | .0895 |
| Gaussian | 250 | 519 | 622 | 645 | 645 | .0183 |

Rates are rounded up. The full record includes intervals crossing window boundaries. On the finest grid the envelope reached 675.4 ppm and Gaussian 637.9 ppm, so refinement preserves both failures. The final Gaussian ages alone pass the .05 offset test. The two envelope readings differ from one another by at most 313.1 ppm even as both depart from the predicted time. The minimum fraction inside radius 24 exceeds .522 for the envelope and .752 for the Gaussian on both nonneutral normalizations. All filtered and raw phases pass the readability checks.

Using raw displacement alone gives worst full errors of 1054 and 1123 ppm. The exploratory [local scalar test](measured.md) integrates the actual field mean and normalizes using the stationary mean. This increases the envelope and Gaussian errors to about 1680 and 3114 ppm. A common change in reference cannot remove a difference between clocks measured on the same intervals.

The cycle tests finite response in spherical symmetry. These observations leave open how the residual scales as the change becomes slower or the clock becomes smaller. No claim of irreversibility follows.

[Protocol](protocol.md) · Scores (`scores.csv`) · Local scalar (`measured.csv`) · [Replay](replay.sh) · Full replay checks (`replay.log`)
