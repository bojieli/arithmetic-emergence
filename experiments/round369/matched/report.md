# Matching the speed did not match the clock rates

We launched three localized packets with different amplitudes in the same three-dimensional field law. For each packet we adjusted a spatial phase gradient until its measured late speed matched the target, then compared the phase accumulated near its moving center with a separate stationary run of the same preparation. The six newly launched packets all matched their assigned speeds within 0.00000027. **At speed 0.18 the clock ratios still differed by 1.30 percentage points.** The result depends partly on how we observe the phase.

![Ratios by preparation at two matched speeds](matched.png)

## Main test

In order of increasing field amplitude (0.8, 1, 1.2 times the original), the measured moving rates divided by the corresponding rest rates were

- At speed 0.14, **0.98433, 0.97822 and 0.97641**. The spread of 0.00792 stayed below the predeclared 0.01 flag. An ideal clock with vacuum speed one would give 0.99015.
- At speed 0.18, **0.97359, 0.96303 and 0.96060**. The spread of 0.01299 crossed the flag. The corresponding ideal value was 0.98367.

Removing the initial spatial gradient inside the moving aperture gave spreads of 0.00804 and 0.01351. Sampling a point at the center gave 0.00557 and 0.00905, both below the flag. The point measurement even reverses the ordering of the two higher amplitudes at 0.18. Thus the large effect at 0.18 holds for both extended readouts. Its magnitude and the detailed ordering depend on how much of the packet is included.

The [protocol](protocol.md) fixed the clock measurement over times 123 through 246 and specified gradient selection by position measurements alone. The 21 initial runs included three stationary controls. All six speed brackets worked without extension. We used six new integrations to evaluate the selected gradients. The calibration uses nearby deterministic trajectories. The reported speed precision describes numerical interpolation on this grid.

## Could acceleration explain the discrepancy?

Speed was only matched on average. Across the six packets the RMS departure of nine local 41-sample speeds from the late mean ranged from 0.00107 to 0.00325. The speed change from the first to second half of the selected interval ranged from −0.00515 to +0.00572. Quadratic fits gave accelerations between −0.0000835 and +0.0000913 in model units. The largest individual local acceleration approached +0.00060.

Among light and heavy packets at target 0.18, 37 pairs of windows agreed in speed to within 0.002. The lower-amplitude packet's aperture ratio exceeded the higher-amplitude one in all 37 by 0.00971 to 0.01764. The 52 corresponding comparisons at 0.14 gave differences of 0.00526 to 0.01052. The windows overlap and can lie at different times. In an exploratory stricter check at 0.18, only one same-time pair also matched acceleration to within 0.00002. At time 203 its speeds were 0.181142 and 0.180784, its accelerations 0.000155 and 0.000164, and the ratio difference 0.01062 for the aperture and 0.00433 for the point.

A secondary [elapsed-time test](methods.md) used the full observed speed history to compute the time an ideal clock would register. We sampled the matching rest phase at those times, allowing the rest frequency itself to drift. For the aperture this changed the mean-speed prediction by at most 0.000144. The observed ratios still fell short by 0.00577 to 0.02293. Ordinary variation of speed in the ideal clock formula is too small to account for these observations. The launches could still alter the shape or internal excitation in a way that depends on acceleration.

## Stability and inference limits

All six runs retained 90.9% to 98.8% of their initial first-harmonic action inside two initial radii at the end. Final RMS radii were 0.724 to 1.307 times their initial values. The smallest aperture amplitude relative to launch exceeded 0.75, and the largest phase step stayed below 0.348 radians. The energy balance error after accounting for the absorbing boundary was below 0.000134, and the largest fractional absorbed energy was 0.00290. The energy centroid speeds differed from the selected action speeds by up to 0.00126. Core centroid speeds differed by up to 0.00394.

The moving initial energies ranged from 15.25 to 36.22, while the measured rest angular rates fell from 0.34765 to 0.31966 as amplitude increased. Matching a speed and dividing by a rest rate leaves these changes in preparation uncontrolled. No external boost was imposed and there was no requirement that these launches produce internally equivalent states in motion.

Applying [previous stationary fits](estimates.md) without retraining gave median absolute point-ratio errors of 0.01112 for the speed-only formula and 0.00538 for the full fit. Dropping the scalar feature from the fitted correction while keeping its analytical contribution gave 0.00086. Dropping the breathing or curvature features instead gave 0.00369 or 0.01507. Repeated stationary point rates agreed within a relative 7 × 10⁻¹¹. The fits use same-window observations, and the strongest variant previously missed its [longer-duration target](../persistence/report.md). These checks therefore support preparation-dependent phase dynamics for this solver and clock definition. They do not determine how ideal clocks behave in nature.

[Replay and checksums](replay.md) · Full measurements (`results.json`) · [Microscopic law](../motion/methods.md) · [Phase decomposition](../phasebudget/report.md)
