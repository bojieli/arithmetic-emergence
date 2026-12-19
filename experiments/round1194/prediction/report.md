# The two simulated clocks passed together only for the shortened packets

We varied the initial width and the velocity of the Gaussian envelope independently at fixed peak, phase gradient and rotation rate. The two shortened preparations passed all three 500 ppm tests for the shared moving detector. Both wider preparations lost the higher-frequency signal on that path. This compares preparations at fixed peak. Width also changes the total energy.

## Results on the same grid

All launches have m-dependent k=m/2 and ω=m√1.25. The predicted speed v is 1/√5. The transverse width is 70 and the axial width d is either 70 or 70/√1.25. Envelope motion means adding v z/d² times the displacement to the initial time derivative. The axisymmetric simulations use h=2/3 and dt=.05. The [protocol](protocol.md) fixes the existing stationary calibrations and steering rule. The straight path uses the predicted speed. The shared detector updates its path using delayed measurements from the two separate simulations.

| Width | Envelope motion | Straight L peak | Straight pair peak | Shared pair peak |
|---|---|---:|---:|---:|
| Short (`1194.log`) | Omitted | +22.93 | +986.94 | +301.12 |
| Short (`../../round1185/prediction/1185.log`) | Included | +36.43 | +1068.88 | +310.05 |
| Wide (`../../round1185/prediction/1182.log`) | Omitted | −6263.67 | Invalid | Invalid |
| Wide (`1195.log`) | Included | −6265.12 | Invalid | Invalid |

Signed extrema in parts per million of path age over every integer pair on 2000–7986 at least 1000 proper time units apart. Shared L and W individual maxima without envelope motion were 50.61 and 303.96 ppm in absolute value. All 11,855,005 overlapping intervals passed. The pair peak fell to 134.13 ppm when the minimum age was raised to 3000. The predeclared decisions were confirmed. Straight and shared receivers disagree on whether the shortened packets meet the tolerance. No claim of observer independence follows.

For the wide launch with envelope motion, the shared W signal dropped below 5% of its initial value on four samples from 6219 to 6222. Its minimum was 1.59%. The straight W signal reversed twice. Without envelope motion, W fell to 2.03% on the shared path. The signal checks (`amplitudes.log`) prevent timing scores for these pairs. There is no valid four-way estimate of the effect size for the pair.

## What does the light signal alone tell us?

All four lower-frequency signals were usable. On the straight detector (`light.log`), removing envelope motion changed the signed whole-span error by +2.298 ppm for the short packet and −.753 ppm for the wide one. The interaction was 3.051 ppm. Changing width at either flow setting shifted the full-span residual by more than 2,730 ppm. In both wide launches the worst interval was 6162–7281. Peak errors are extrema and need not refer to the same endpoints in the other arms.

The launch velocities show a different sensitivity. Removing envelope motion from a contracted packet increased the standard deviation of the measured intensity-center steps in the first 480 units from .0104 to .1124. The late standard deviation remained near .000467. The [wave interference calculation](../../round1196/advection/report.md) explains the early movement. The primary small correction forecast missed the sign in the short case. A secondary calculation including the change in bulk motion predicted +22.97 and −6265.01 ppm for the two new straight L peaks before their measurements. These are corrections to previously observed controls.

The launch energy calculation (`budget.log`) gives an invariant energy ratio near 1 for the short packets and near 1.118 for the wide ones. In the [amplitude comparison](../../round1185/prediction/report.md), correcting this mismatch alone at full width still left at least 9765 ppm pair disagreement. An independent width effect at identical energy, amplitude and momentum is not established.

For replay verify freeze.sha256 and run light.py 1182 1185 1194 1195 with the R408 Python environment. Use the R1185 prediction scripts score.py and amplitudes.py with the four identifiers for the paired and signal results.
