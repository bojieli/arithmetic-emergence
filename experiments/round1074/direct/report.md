# R1074 · Center smoothing leaves the site B anomaly in P

**Both tests fail.** Replaying the same arithmetic dynamics with the past-only center moves the odd projected rate residual from +9.776 to +9.336 ppm. The 2 ppm threshold remains out of reach. The projected age fluctuation increases from 3438 to 3769 microtime. The [original R990](../../round990/offset) fixed-site and R36 field vectors agree exactly with the corresponding replay columns at every frame, as do the R36 text records for rest and both signs.

## Matched sampling results

R36 site B P, h=.04, dt=.02, times 480–680 inclusive. Each rate residual is in ppm relative to the laboratory clock ratio, using the velocity fitted to the same smoothed R36 trajectory in all rows. The last column gives pooled RMS after removing an independent intercept and linear slope for each polarity, in millionths of a simulation time unit. Within cells the order is overlap, projected phase, then projected carrier correction +.046.

| Detector | Odd residual | Even residual | Detrended RMS |
|---|---:|---:|---:|
| Original R36 | +11.346 / +9.776 / +9.973 | −3.244 / +5.053 / +4.525 | 3434 / 3438 / 3429 |
| Offline smooth | +10.972 / +9.337 / +9.627 | −3.013 / +5.337 / +4.900 | 3764 / 3767 / 3757 |
| Past-only fit | +10.976 / +9.336 / +9.622 | −3.016 / +5.345 / +4.908 | 3766 / 3769 / 3758 |
| Offline plus .04 | +11.060 / +9.462 / +9.808 | −2.835 / +5.218 / +4.826 | 3759 / 3759 / 3749 |

Allowing only a fitted intercept after removing the laboratory rate gives original → offline → past-only projected RMS 3497 → 3818 → 3820. In the two halves of the window, holding the reference velocity fixed, the offline projected odd residual is +11.447 and +11.736 ppm. Neither is near zero.

## What the center changes

The RMS change in projected age on going from original to offline is 762 microtime. Multiplying the smoothed velocity by the difference of original and new positions predicts a change with correlation .9733 and RMS error 176. The extra sample at +.04 supplies an independent phase-gradient estimate. Using it in place of negative velocity gives RMS error 170. It predicts a −.491 ppm odd slope change versus −.439 measured. The velocity-only approximation predicts −.092. This shows a spatial sampling contribution. Its removal does not explain the large site B residual, and the direction of the jitter change differs from the [uniform return](../../round1073/direct/report.md).

The smooth, past-only and offset 125-component fields are sampled from the original evolving grid by six-point interpolation. Center paths were computed on the earlier R990 records. Offline uses 65 frames and the past-only endpoint a fit to 33 frames through the requested observation. This is a replay of a past-only estimator, with archived paths and a separately evolved rest lookup. It assumes simultaneous axial data. All rates use times supplied to the evaluator.

The rest, positive and negative velocities in wave units are −.00092595, +.00684075 and −.00865591. Subtract 10⁶ times [√((1−v²)/(1−v_rest²))−1] from the corresponding slopes of age minus t. Odd is half the signed difference and even half the sum. Overlap accumulates adjacent k2 angles. Projection uses the angle relative to the launch vector. Both use a cubic inverse on matched rest as in R1025. The carrier correction uses R1038's 16-knot phase lookup and integrated normalized k2 norm change. The fourth column of scores (`score.txt`) is its uncorrected lookup, within .002 ppm of the cubic slopes in the moving rows. The gradient diagnostic uses the R1072 45-frame fourth-degree velocity estimate and subtracts the corresponding rest displacement term.

Run `sh replay.sh` for local validation. The [snapshot script](snapshot.sh) fetches only completed 720-frame-plus-launch outputs from cloudml4. The launch [protocol](protocol.md) fixed the main window and threshold. Jitter definitions, half windows and explanatory controls were added during analysis.
