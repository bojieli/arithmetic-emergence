# A spatial average can recover the predicted time, at a cost

The first tested disk passing both pulses has radius 60 for the inward Gaussian, 96 for the flat Gaussian and 144 for the [radial concentration witnesses](../../round1235/radial/spectra.py). All exceed the energy aperture of 24. For the radial witnesses, all tested circle-only readings failed. There is no evidence here for a local clock passing the pulse test.

| Incoming packet | Point error | Radius 24 disk | Radius 48 disk | First passing disk error | Absolute age error there at 240 |
|---|---:|---:|---:|---:|---:|
| Inward Gaussian | 7239 | 4737 | 986 | 425 | .0191 |
| Flat Gaussian | 2925 | 2594 | 1673 | 76 | .0070 |
| Radial witness | 10995 | 5000 | 1277 | 456 | .0051 |

Rates in ppm take the worst absolute error over two modes, their difference, both pulse signs and all sampled intervals of predicted duration ≥32 through time 256. Each readout has its own stationary phase calibration. The target is 500 ppm. See the [protocol](protocol.md) and [transfer](transfer.md).

For transverse momentum p the normalized disk average multiplies each complex component by 2J₁(pR)/(pR). A uniform circle uses J₀(pR). Take the phase after summing. Wide disks suppress components whose pulse shifts differ most from the plane prediction. Destructive interference means the error need not decrease monotonically. At radius 60 the radial disk is worse than at 48. The last row marked infinity in each group is a separate plane projection at p=0. It is never a circle limit. The [R1228 transfer](../../round1228/transverse/report.md) makes the plane result exact before numerical phase inversion.

The two quadrature orders agree on all reported threshold decisions. The largest change in peak rate is about .19 ppm for the radius 120 inward Gaussian. Point errors reproduce the independent calculations. A prescribed center and simultaneous transverse sampling are strong assumptions. No propagation time to a receiver or detector dynamics enter, and changing a readout cannot improve the packets’ energy retention.

Gaussian scores (`disk.csv`) · Radial scores (`transfer.csv`) · [Replay](replay.sh)

## Transfer to pulses with improved energy retention

The [second radial design](../../round1235/radial/adapted.py) was chosen after seeing the negative-pulse energy loss. Repeating the same tests on this design gives peak errors of 7952 ppm at the center, 5355 ppm at radius 24 and 1194 ppm at 48. The first passing disk is again radius 144, with 397 ppm worst error and .00309 maximum absolute age error. Its area is 36 times that of the intended detector. See all scores (`adapted.csv`). Timing and energy fractions use different spatial integrals. This comparison exposes the cost of that specific readout and gives no lower bound for other detectors.
