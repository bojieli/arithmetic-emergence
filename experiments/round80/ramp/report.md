# Does a fixed slow ramp transfer across sizes?

## Method

The [prospective test](protocol.md) fixes the onset duration to R=1224 ticks. The drive grows as (1−cos(πn/R))/2 and then remains at full amplitude for 8192 ticks. The source is a unit-integral Gaussian with width 1.6 truncated at radius 8. In the balanced variant it includes a compensating density −1/L³, where L=0.2N. The five cube sizes are N=400,500,600,800,1000, with other parameters fixed at the [round 79](../../round79/compensation/report.md) values. Equivalence to an octant follows from reflection symmetry of the counter-independent field and drive. The nonlinear update uses this symmetry and binary64 arithmetic. The detector never subtracts two drives.

Each average over eight consecutive ticks gives a field Φ. For j=1,2,3 we sample rays with j equal nonzero coordinates and step d=0.2√j. The dimensionless error at r=di is

    e(r) = 4π(1.01)r² [Φ(r−d)−Φ(r+d)]/(2d) − 1.

We pool every radial sample in the specified closed interval, weighting each sample equally. The primary score is the maximum spatial RMS over all 256 cycles in the final block of 2048 ticks. Secondary diagnostics include the RMS of the mean profile's errors and the RMS fluctuation about this profile pooled across points and cycles. Their squared sum equals the space-time mean squared error. Each deterministic trajectory counts once. At N=600 the size-adjusted ramp is already 1224, so the unbalanced case ran twice. Replay checks both recorded copies for exact equality and counts one.

## Prediction of the bias

The independently implemented linear inverse uses the [temporal susceptibility](../../round72/green/report.md). It multiplies each nonzero spatial Fourier coefficient of the compensated discrete Gaussian by

    χ(λ) = Z/λ + (1−Z)/(λ−b).

Here b≈51.684 and Z≈0.999997 derive from the tuned period-eight background. The code sums the nonzero modes on the actual periodic cube, folds the signs into cosines and groups the inverse transform by the frequency projected onto each ray. We compare its gradient to the time-averaged gradient, normalized by the same free-space coefficient. The time-dependent measurements never enter the prediction. Direct synthesis on an independent N=90 grid reproduced 18 field values to within 1.3 × 10⁻¹².

## Observations

The fixed rise passed the primary 2% threshold on all five sizes. In order of increasing N the worst late-cycle RMS over 46 samples at radii 8–12 was 1.111%, 0.557%, 0.503%, 0.438% and 0.453%. With 32 ticks of rise the corresponding errors were 68.38%, 50.16%, 39.10%, 28.68% and 16.56%. Doubling the fixed rise to 2448 ticks reduced the errors to 0.866%, 0.519%, 0.400%, 0.393% and 0.406%.

For 92 samples at radii 16–24 the fixed rise gave 8.833%, 4.364%, 3.528%, 1.466% and 1.121%. Only the two largest sizes met 2% in this wider band. Even at N=800 one far sample reached 2.24%. The time-averaged gradient in each band agreed with the periodic linear prediction to better than 0.044% spatial RMS, normalized pointwise by the free-space gradient. The near-band RMS is slightly higher at N=1000 than at N=800, consistent with a fixed lattice spacing and persistent waves.

Compensation kept the absolute mean below 6.70 × 10⁻⁷ at all recorded times in the primary. With the same rise but no compensation the final sampled means ranged from 0.0165 to 0.304, while the change in worst near-band RMS stayed below 0.056 percentage points. These two diagnostics measure different effects. The unconstrained mean can change substantially with little immediate change in the local gradient.

## A size estimate derived after inspection

In a periodic continuum cube of side L the compensating density contributes −4πr³/(3L³) to the integrated source inside radius r. By the flux law this is its fractional correction to the spherical mean of the radial gradient beyond the Gaussian support. The leading isotropic term applies to each ray by cubic symmetry. The pointwise field can also have anisotropic terms. In the effective wave operator the residue differs slightly from one, and the lattice also introduces anisotropy.

We tested this approximation against the difference between the predicted static profiles for each smaller size and N=1000. Subtraction reduces errors that are independent of size. At radii 8–12 the RMS discrepancy in this difference was at most 0.038 percentage points. At radii 16–24 it reached 1.216 percentage points at N=400. This is a diagnostic of the linear inverse. Its extrapolation to an equilibrium in infinite volume has not been tested. A practical estimate for the leading mean correction alone to stay below 1% is L/r > 7.48. It does not bound residual waves or discretization error.

## Replay

Run sh replay.sh with Python 3 and a C++17 compiler. It checks the protocols, all recorded octant ray averages, logs, linear inverses, the independent direct check and both JSON reductions. To recompute the static spectra use sh inverse.sh in a separate copy. To regenerate the nonlinear data use sh launch.sh in a clean directory with no .bin files on a system configured for SSH to cloudml with CUDA GPU 0 available. The files contain eight-tick field averages at indices 0 through 121 on three rays, in order, for each run in the log. The GPU calculation and the time-dependent detector share the original round 79 model. None of these procedures tests whether a physical body couples to this scalar.
