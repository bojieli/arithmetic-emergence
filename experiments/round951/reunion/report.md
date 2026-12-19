# R951 | Finite receiver forecast for the R947 reunion

**Predict positive age gains for all three receivers, a small continuing rate change around reunion, and a miss of the 5% reversal-displacement test for W.** These are predictions only. No R947 paired data were read. The forecast (`forecast.txt`) was frozen (`freeze.sha256`) at 04:58:44 local.

## Primary R36 predictions

The first table uses ε=.008. Positions and speeds are in wave-speed-one units. Speed is the least-squares slope of the demodulated position from 800 to 960. Age and rate are the mean and fitted slope over 880–960 in microtime and ppm respectively. The finite estimates retain angular degrees 1 and 3 in the incident and scattered waves at first order.

| Clock | x450 | x960 | speed | age | fixed-origin age | rate |
|---|---:|---:|---:|---:|---:|---:|
| W | 1.443745 | −.005996 | +.00004321 | +11314.82 | +11314.98 | +1.2023 |
| M | 1.500947 | +.004750 | +.00003043 | +11129.13 | +11173.51 | +1.1950 |
| P | 1.502232 | +.003857 | +.00001125 | +11134.60 | +11141.66 | +1.1542 |

At ε=.004 the predicted positions and speeds are half those above. The predicted age gains are +2828.71, +2782.28 and +2783.65 microtime and the rates are +.301, +.299 and +.289 ppm. This scaling follows from perturbation order. The calculation cannot independently test deviations from the scaling.

The R947 point action yields +10943.14 microtime at the larger strength. The finite predictions are higher by 3.40%, 1.70% and 1.75%. The spread is 1.70% of the point prediction. The age criteria therefore pass in this model. The model also predicts displacement below .03 and absolute slope below .00005 for every clock at 960 and across 800–960 respectively. But W at 450 is 5.62% below the point position 1.52977. At R28 it is 1.46045 and passes the tolerance. R42 gives 1.43672. This particular discrepancy depends on how position is read.

## Time dependence

| Clock | t=800 | 840 | 880 | 920 | 960 |
|---|---:|---:|---:|---:|---:|
| W | 11178 | 11218 | 11266 | 11317 | 11366 |
| M | 11036 | 11057 | 11088 | 11130 | 11177 |
| P | 11132 | 11148 | 11115 | 11122 | 11199 |

These are phase-age samples for ε=.008. The point model is nearly flat after the final step. The finite receiver estimates continue to vary. P in particular has a reversal over the late samples. A fitted slope over 81 samples is not a permanent rate prediction.

## Method and controls

Use the [R946 perturbation equations](../../round946/impulse/report.md) with the unit step combination at 240, 450 and 660 with width 120 and weights 1, −2 and 1. Solve on the isolated radially breathing W, M and P profiles with the common neutral launch component removed. The first-order dipole and third harmonic evolve independently. At second order the angular mean force includes their squared terms. The nonzero center phase-age correction includes the second-order monopole, the dipole gradient times displacement, and the isolated radial curvature times half the squared displacement. Use the instantaneous centroid for the phase and the R943 width-65 trend for motion. The position data are truncated to 960 before trend estimation, matching the one-sided final window. The phase reference continues to 1000 for inverse differentiation. The point kinetic penalty alone omits the positive field sampled during reversal.

* The grid and angular checks (`check.txt`) give changes of at most 2.23 microtime in mean age and .00016 in reversal position when dt falls from .0625 to .04 at h=.5. With h=1 and dt=.125 the largest age discrepancy relative to the primary grid is 14.21 microtime.
* Omitting degree 3 at h=1 can change W reversal position by .03185 and M or P mean age by 72 microtime. A degree-5 control added to the dipole at h=1 shifts W reversal position by +.00135 and its mean age by −2.02 microtime. These tests suggest the W reversal miss is insensitive to the first omitted linear angular mode.
* Terms of order ε³ in motion and ε⁴ in age are omitted. The point action itself has a +.002389 endpoint offset at .008 from higher orders. This is comparable to several predicted residual displacements, so the endpoint signs and velocities are less secure than the age sign. The finite model does not bound detector interpolation error, nonlinear internal evolution beyond the retained order, or omitted modes.

Run `bash replay.sh` here for the cached forecast and checks, or `bash replay.sh full` to rebuild the local CPU simulations. Neither command reads any measured R947 trajectory.
