# Can a clock forecast transfer to a different internal oscillation?

**Without refitting the model, both clock rates passed in 64 of 72 wider writes.** There were 120 total cases. Narrow writes failed the signal checks in all 48 remaining cases. A stricter forecast using no stationary readings of the new clock passed 62 of the 72 wider cases.

## Which calibration moved to the new clock?

The [first-harmonic study](../../round58/dispersion/report.md) estimated the wave number consistent with the measured speed of a localized packet. It then predicted the phase rates observed at its center. One calculation used the overlap between the tag profile at neighboring sites of the graph. This test changed the tag and kept the same formula.

There are five internal residues at a site. The earlier tag made one phase turn as the residue index went around the cycle. We launched a new pilot with two turns and copied only that harmonic into the carrier at time 60. This is an independent preparation. A moving pilot, the graph, its known spectrum, a boosted initial state and a controlled write on two frames are supplied resources.

The [primary transfer test](protocol.md) uses the new stationary rate and the exact neighbor overlap implied by this tag's initialized profile. No coefficient is fitted to the moving second-mode results. The overlap changes from 0.741612 to 0.654508. The distinction matters only for the ordinary X hop. A five-site hop leaves the profile unchanged. The [derivation](methods.md) gives the exact five-site eigenpair and the dependence of each model on prior data.

Two stricter predictions replace the new stationary measurement by estimates based on the first study. A simple estimate adds the difference of transverse eigenvalues, scaled by 0.25, to the squared rest frequency. The second estimate linearizes the field equation around the earlier neutral carrier and propagates a small perturbation for each harmonic. The ratio of their phase slopes predicts the frequency change. This tangent calculation gave 1.035447. The observed stationary ratios for wider writes were 1.03508 to 1.03566. The simple frequency shift underestimated the second stationary slopes by about 0.55% to 0.61%.

## What counted as success?

We crossed four nominal speeds (0.20, 0.30, 0.43 and 0.50), three directions (W, X and their diagonal), five writing radii and two signs. This gives 120 records with shared calibrations, including 72 in the planned wider subset with radii six, eight and ten. The same independent neutral trajectories provide the prewrite speed over times 20 to 60. We checked that these trajectories agreed exactly in the repeated simulations. We froze predicted slopes before running moving second-mode writes. The subsequent scores use the full 120 units after each write.

We required usable amplitudes and resolved steps in both moving and stationary phase traces throughout the window. Both predicted slopes had to fall within 0.1% relative of the observed slopes and closer than an unmodified stationary rate. The two estimates using only earlier calibration data still use actual stationary second-harmonic recordings for these evaluation checks. Substituting the complete earlier rest record for the newer one left all 552 stricter predicted slopes unchanged, counting both models, carrier, tag and controls.

All stationary comparisons at radii four and five failed the signal check. The stationary radius-five write lost about a turn relative to its pilot, and its tag magnitude dipped near 0.000032 against a threshold of 0.0002. At radius four the phase count stayed closer to that of the pilot but magnitude dipped below threshold. The width dependence does not follow a simple monotonic law.

## Where the rate prediction worked

All 72 wider records passed the signal checks and retained relative phase counts within a quarter turn of the uninterrupted pilot. At the first three launch settings, the primary forecast passed both rates on all 54 wider records. At nominal speed 0.50 it passed 10 of 18. The carrier alone passed all 72. Every miss involved the tag at radius eight or ten on X or W. These tag rates were 0.122% to 0.182% slower than predicted. Radius six passed in all directions and speeds, so increasing the write radius alone does not guarantee a more accurate rate.

For the wider records the mean absolute rate error was 0.0300% for the carrier and 0.0398% for the tag. The directly measured moving-to-rest rate ratios differed by less than 0.1% in 64 of 72 cases. The largest discrepancy was 0.193%.

Keeping the original overlap in the forecast gave 62 passes. Omitting the overlap correction gave 58. Letting the transverse profile adjust to the lowest linear band gave 64, equal to the primary count. The simple relativistic slowing prescription gave 20. Neither the unmodified stationary rates nor the simple squared-frequency transfer passed any pair. The stricter tangent transfer passed 62. These controls support the overall procedure more strongly than they single out an optimal profile.

## Can a receiver read the sign without the moving reference?

A correct average rate alone leaves the initial phase unspecified. We scored the sign by projecting the observed complex tag against a known phase. This test treats two records with the same settings and opposite signs as one pair. Both sign estimates must be correct and the observed and reference magnitudes must be adequate.

For the 36 wider pairs the moving pilot identified both signs at every tick from +96 through +120 in all 36. Simply replaying the stationary pilot at the kinematic rate did this in 21 pairs. Replaying the stationary positive write at the primary predicted rate did it in nine pairs. Even with accurate late slopes, triggering the write at the same laboratory time leaves the stationary and moving clocks at different internal ages.

An [exploratory receiver](replay_phase.md) instead propagates a second-harmonic tangent oscillation on the earlier neutral history, starting from the known preparation phase. It interpolates that complex solution at elapsed time since launch multiplied by the projected rate factor. It does not use any new stationary or moving tag reference. We devised this decoder after inspecting the lower-speed experiments, so its status differs from the frozen rate predictions.

The exploratory decoder passed every one of the 121 late ticks for all 36 wider pairs. The minimum signed projection onto a unit reference exceeded 0.00078 in field units. The smallest normalized cosine exceeded 0.538. Across all 60 pairs including narrow writes, 51 passed every late tick. Using the first harmonic's overlap instead gave the same 36 wider passes. With kinematic slowing in place of the projected rate, 24 of the 36 passed. These retrospective results call for a new independent test with the decoder fixed in advance.

## What remains supplied

The sign decoder still knows the launch time and phase, the equations, the internal graph mode and the position of the independently measured neutral control. The writer uses an actual moving pilot and sets the perturbation on two consecutive frames. The measurements show transfer within one family of deterministic simulations. They cannot establish spontaneous computation, a universal clock law or fundamental spacetime geometry.

See the [methods](methods.md) and [reproduction instructions](replay.md) for the exact inputs and control checks. An [amendment](amendment.md) before moving trials corrected a comparison between two different Fourier projections of the same neutral field.
