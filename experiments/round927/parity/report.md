# R927 | Even source intervention from the finite-radius monopole tangent

**The finite mask creates a negative monopole response.** At physical radius 24 this outweighs the positive dipole at D200 and predicts the observed sign reversal. At radius 48 the monopole is still large enough to matter. At radius 80 it is below .08 ppm in both windows. A whole-source return calculation misses this behavior.

## Forecast status

R910 and R912 even-intervention forecasts were frozen (`freeze.sha256`) before consulting their production records. Their files were absent locally at that time. The M−W radius extension was frozen (`radius.sha256`) at 04:16:32 local, before the R904 MW and WW summaries appeared locally at 04:16:44 and 04:17:07. The P−W extension (`pure.sha256`) was frozen at 04:16:55 before consulting R905 data. No claim is made about remote completion time. R903 already existed, so the combined M−W radius 48 and 80 comparisons are retrospective. There are no fitted constants. The primary records (`forecast.txt`) use h=1 and dt=.125. These forecasts refer to an artificial intervention, not a measured fundamental force.

| Even intervention | window | scalar | full, localized | full, unrestricted |
|---|---|---:|---:|---:|
| R910 D200 | 480–720 | −1.14967 | −1.15600 | −1.15333 |
| R910 D200 | 600–720 | −2.22128 | −2.23920 | −2.23351 |
| R912 D240 | pre | +.00066 | +.00066 | +.00065 |
| R912 D240 | post | −1.53248 | −1.54492 | −1.54104 |
| R912 D300 | pre | +.00052 | +.00052 | +.00052 |
| R912 D300 | post | −.95753 | −.96062 | −.95784 |

All values are changes in M−W rate in ppm, modified minus unmodified. Pre and post cover −160 to −40 and +40 to +160 relative to 2D/c. Reflection-even includes higher even multipoles. The monopole only approximates that intervention. The measurement comparison (`compare.txt`) uses negative radius labels for the even-only records, updated when they arrive.

## Why the subtraction matters

Use R906 displacement notation, graph mass matrix M, force f, isolated W source S and isolated receiver R. For the source-centered spherical mean B of R and scattered increment Y define V=Df(S)−M. The modified equation is

    (∂tt−Δ+M)Y = −(1−g)V(Y+B).

The physical mask g is the quintic transition from one to zero between the stated radius minus 8 and plus 8. This follows by linearizing the isolated-source split f(S)+f(A−S) about A=S. The modified dynamics replace both the driving and the propagator in the source region. For unmodified solution Y₀ the difference obeys

    ∂tt−Δ+M+(1−g)V (`Y−Y₀`) = g V(Y₀+B).

Only the change in the scattered wave travels back into the linear receiver calculation. The direct one-way term cancels. Graph-null scalar transmission on both legs is primary. The full control transmits each graph coordinate and subtracts MB in the scattered equation as in R906. The localized full control also tapers B at physical radius 80±8. That taper does not truncate Y or modify the receiver. At D200 600–720 the unrestricted full contribution changes from −28.680 to −30.913 ppm. Both contain the large distributed overlap term seen in R906. Their difference is within .006 ppm of the localized full result. This numerical cancellation supports the difference observable without showing that the two absolute terms are meaningful. A central phase clock is used in the prediction and a moving R36 phase clock in the comparison.

## Combined intervention at D200

Add the R923 finite-mask dipole to the R927 scalar monopole for the intervention removing both parities. Predictions and measurements are rate changes in ppm. Each pair lists 480–720 then 600–720.

| Receiver pair | radius | monopole | combined prediction | measured combined |
|---|---:|---:|---:|---:|
| M−W | 24 | −17.201, −39.597 | −15.661, −36.077 | −18.335, −42.665 |
| M−W | 48 | −1.150, −2.221 | +5.316, +8.435 | +5.530, +8.403 |
| M−W | 80 | −.065, −.074 | +6.991, +11.323 | +7.622, +12.094 |
| P−W | 24 | −17.540, −40.343 | −15.970, −36.761 | −18.679, −43.407 |
| P−W | 48 | −1.171, −2.258 | +5.409, +8.555 | +5.611, +8.470 |
| P−W | 80 | −.066, −.073 | +7.114, +11.491 | +7.742, +12.235 |

At radius 24 the predicted magnitudes fall short by about 15%. The two receiver pairs have almost the same residual at each radius, within .058 ppm. The dipole alone would have predicted the wrong sign there. At radius 48 the agreement of the sum cannot individually validate either parity. Both responses can have compensating errors.

## Mechanism and controls

For M−W at D200 over 600–720, changing the incident driving alone gives −2.072 ppm at radius 24 and −.270 at 48. Changing the propagator alone gives −28.920 at 24 and +4.981 at 48. The combined responses are −39.597 and −2.221. Adding the separate changes fails because the finite mask also changes how the forcing propagates. No expansion in mask strength was taken. The integrated scalar at the receiver alone predicts −39.061 and −2.190, so most of this signal is present before detailed receiver readout.

At radius 24 the h=2,dt=.125 and h=1,dt=.0625 scalar values are −39.598 and −39.560 ppm. At 48 they are −2.221 and −2.218. These differences are small compared with the observed radius-24 residual. The calculation omits nonlinear incident response, feedback beyond one return, motion, higher angular modes and differences between the 3D detector and central phase. See R929 for the finite-amplitude control.

Run `bash replay.sh` for all tangent scores (`scores.txt`) and updated measured comparisons (`compare.txt`). Run `bash replay.sh full` to regenerate the CPU trajectories. Code 0 means scalar, code 3 means full, cut 0 means unrestricted and cut 80 localizes the first drive. Control labels 124/148 change driving alone, 224/248 change propagation alone. Score columns W and M are individual shifts, and max_delta is the largest absolute change in differential age in microtime. The cached pure receivers use pure.txt (`pure.txt`).

## R910 parity check after the freeze

**The even-only prediction fails in sign.** Measured M−W shifts are +1.319 and +1.836 ppm at R36, compared with −1.150 and −2.221 predicted. The discrepancy is similar at R28 and R42. The independent parity check (`../../round910/parity/latest.log`) gives odd plus even minus combined differences +1.996 and +3.299 ppm. In particular, the incremental effect of even removal *after* odd removal is −.676 and −1.463 ppm. This differs in sign from even removal on the original pair. A linear combination of separately evolved monopole and dipole tangents cannot represent that interaction. The successful combined prediction does not establish successful decomposition of the real intervention. R929's finite radial correction drives the even-only prediction farther in the wrong direction.
