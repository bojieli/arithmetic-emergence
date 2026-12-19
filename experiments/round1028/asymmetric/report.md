# An independent pulse passes with profile calibration and fails transfer

Both trajectory and late-bias thresholds in the [protocol](protocol.md) pass on both schedules. The [R1027 detector](../../round1027/rate/report.md), its coefficients and the extension of the isolated tables were frozen before simulating this asymmetric pulse. The observed window contains a nonzero nominal age gain ±.4055796875. The compensating pulse lies outside the continuum observation cone. The numerical wave is compared to the nominal incident target. All six simulations use restored profiles at rest, radial h=1 and dt=.0625. The irregular schedules subsample these same trajectories.

| Schedule | Trajectory RMS raw → corrected | Mean absolute late bias raw → corrected |
|---|---:|---:|
| Unit spacing | 2261 → 209 | 1634 → 130 |
| 20 random schedules | 2263 → 280 | 1628 → 246 |

Values in microtime pooled over signs and W/M/P. Maximum absolute corrected error on individual frames was 699 dense, 1604 random, both P. Prefix and monotonicity checks passed. Scores (`results.log`) reproduced byte for byte after checksum verification.

## Does the detector transfer to unfamiliar matter?

A subsequent diagnostic repeats the dense task with the target profile omitted entirely from training. Keep its independent isolated reference at deployment. Pool training from the two other profiles, retaining the same 54 integrated features. Choose ridge strength by grouped waveform validation on those two profiles only. Transfer (`transfer.log`) increases trajectory error for every exposure.

| Omitted profile | Positive raw → corrected | Negative raw → corrected |
|---|---:|---:|
| W | 1008 → 1817 | 1002 → 1794 |
| M | 2112 → 4924 | 2033 → 4879 |
| P | 3217 → 9369 | 3116 → 9152 |

A clock calibrated against prior exposures can generalize to this unseen waveform. Isolated calibration alone was insufficient for this pooled correction. The comparison tests one regression family and three profiles. It leaves open a physical correction computed from the isolated dynamics.

Run score.py then transfer.py in this folder with the R417 relational Python environment. To regenerate the pulse trajectories run simulate.py for l, m and p.
