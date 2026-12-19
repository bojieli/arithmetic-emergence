# What can one local clock reveal about incident waves?

The sequence tested whether the specific exterior k1 preparation in a three-clock simulation could be measured independently and removed from timing. Here “removed” means extrapolating to the preparation that suppresses the selected exterior component. That baseline retains the source interior and further emission. R550 showed that averaging over phase alone retains the power-dependent timing shift. R554 distinguished changing the launch from deleting a field component at the receiver.

| Blind experiment | Information supplied | Worst timing error, ppm |
|---|---|---:|
| [R554](../../round554/projection/report.md), common source | Five shifts of quadrupole ratios | .000073 |
| [R558](../../round558/projection/report.md), unequal sources | Five shifts of dipole and quadrupole ratios | .000022 |
| [R561](../../round561/projection/report.md), independent pairs | One complex time history at two radii | .000309 |
| [R563](../../round563/projection/report.md), independent pairs | One permutation-invariant scalar time history at two radii | .000190 |
| [R566](report.md), independent pairs | Eight times at one radius, two angular moments of one real counter | .000545 |
| [R566 D300](report.md), new separation | Same estimator applied without recalibration | 4.868 |

These errors describe different blind draws. The first two target translation-averaged timing, while the rest target the actual j0 preparation. Each estimate assumes calibrated source types, orientation, sampling time, and a spherical frame. None uses the hidden target's timing as input to the shape-based estimate. The final one-counter measurement still requires angular sampling of the sphere. Externally prescribed coordinates and timestamps have yet to be replaced by a detector using the same dynamics.

The informative structure was the separation of the two incident waves into an even sum and an odd difference. Odd spatial measurements restore directional information that scalar timing loses by reflection. Quadratic power contamination survives phase averaging. Short measurements additionally depend on allowed odd quadratic products of the sum and difference. These conclusions apply in this family. Even with exact amplitudes supplied, neither a fixed rate correction nor simply changing the zero transfers to a new separation. The next physical question is whether source propagation and receiver dynamics predict the response kernel before calibration in a new geometry.
