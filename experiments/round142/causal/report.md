# Waiting for the clock data costs more time than the packet stays focused

The original three-window receiver still got the products right after its steering was restricted to signals traveling at speed c. **The answers arrived after the receiver held less than half of the clock packet.** A smaller readout obtained the products in time from the neutral field. The smaller clock-intensity detector failed the same test. The distinction matters because the neutral field can carry the arithmetic signal even when clock intensity gives a late or ambiguous label.

## The two delays

We used the [R141 amplitude-3 launch](../../round141/local/report.md) at ε = 1/8, with 24 passes smoothing the isolated clock, γ = .001, axial radius 18, wave number .1 and the same quadratic phase. The present simulations run through time 40. The detector at the moving receiver still uses the sender phases. We did not change how the field itself evolves.

There are two distinct issues. A receiver has to know **where to go** from earlier charge-flow measurements. It also has to wait until **all samples for a label** arrive. Pointing an externally supplied path at previously recorded data would address only the second issue.

We model an ideal synchronized array. Each lattice site broadcasts a time-stamped record in both axial directions. The five counters at one site are internal variables. To gather the five-by-five periodic transverse tile we allow four short spatial steps of .025, corresponding to the maximum Manhattan distance to a common transverse origin. Signals then travel axially at c, the independently specified limiting speed of the neutral mode. For a snapshot at time s about rounded site Y, radius R, and a receiver at X(t), the full snapshot is available when

    c(t − s) ≥ R + .100 + |X(t) − Y|.

This is a realizable delay budget for the ideal array with unrestricted parallel channels and no processing time. It is a stipulated observation model. The lattice equations have not been shown to implement such sensors, relays or an exact microscopic speed limit. The original window endpoints have zero weight. Counting their full radius is conservative.

At each .025 step the receiver takes the latest complete radius-4 observation centered on its own past location. It advances by the [R140 local current divided by local charge](../../round140/localpath/report.md), using that past observation. Until the first complete snapshot arrives it drifts at the specified emitter speed c²k/Ω. Position and launch velocity are external initial conditions. The code caches deterministic transforms of raw records and gates their use on the inequality above. No current global centroid, future position or phase target steers the path. The current still obeys the original weighted charge continuity test. Time integration of the delayed controller is a choice of tracking algorithm.

## Acquisition and report times

Every .1 units, the three original windows of radius 1, 2 and 4 produce candidate labels using the same contrast floor 10⁻¹², reference projections and angle quantization. A nonblank label requires three consecutive unanimous samples. For scoring we identify the final source sample in that triple and then find the first .1 time at which the moving receiver has all three snapshots. Receipt order is preserved by subluminal motion of consecutive window centers. All scores at delivery use the **receiver's location at delivery**. We measure charge and projected intensity within four units there. The half-enclosure criterion and the 1% maximum cumulative age criterion are unchanged.

The elapsed-age benchmark integrates the special relativistic square root on measured .1 displacements. The calibrated reading inverts a stationary launch's monotone unwrapped angle. The phase at the exact report event is only available later. The most recent available phase is bounded conservatively with radius .025 for interpolation plus .100 transverse distance. We give both the time-stamped phase score and the error from using that slightly stale age as a current estimate, with no forward correction.

For comparison, applying only the reporting delay to archived R141 trajectories gives three first-row reports at 32.9–33.0. The other two would require observations beyond the end of the time-34 archive. In every case half enclosure ended at 29.7. This comparison is an external replay, with the original instantaneous steering.

## Alternatives with the same field dynamics

* Aim the measurement windows ahead by 4 times the launch velocity divided by c. This reduces the distance the trailing edge must cover to reach the advancing receiver. It also changes which part of the packet supplies the phase.
* Replace the three cosine windows by 8, 10 and 12 repeated convolutions of a uniform five-site average. A single average has a Fourier zero at every nontrivial fifth root of unity. Repetition retains those zeros with increasing order, suppressing leakage from smooth backgrounds into a selected period-five component. The resulting radii are .4, .5 and .6. Each kernel is rescaled to the sum of the original window so a uniform field keeps the same nominal normalization. The physically sampled support, spectral response and noise sensitivity do change.

Both tests retain the full delayed radius-4 charge-flow steering. The smaller detector uses a radius-.6 message budget and the same radius-4 enclosure criterion. The packet is not asserted to fit inside .6. The neutral decision uses the projected neutral wave with the same two sender references as the intensity decision. We report these separately.

## What was still concentrated at delivery?

The first five active trials used a = 2. We then extended the unchanged observation algorithms through all 25 products modulo five. The 17 blank trials comprise eleven omissions, five a = 2 zero-coupling pairs, and the stationary reference. Every control stayed silent for both channels under all three receiver choices. All measured active paths stayed subluminal, with speeds between .1769c and .2304c over .1 intervals. All phase records advanced monotonically. Both enclosure fractions stayed above half through the sampled time 29.7, then fell below the joint criterion.

**Full windows.** All 25 first intensity triples were correct. Their source times of 28.1–29.4 met both enclosure conditions. Delivery times of 33.0–34.3 met neither. Only 43.1–44.9% of charge and 43.7–45.1% of intensity remained inside the aperture. The peak amplitude at the receiver was still at least 99.6% of the maximum. Being close to the peak does not imply a confined packet. Even the earlier neutral channel arrived at 31.4–31.6. This failure for the intensity measurement is larger than the assumed transverse cost. The radius-4 axial light travel time alone exceeds the interval between 28.1 and 29.7.

**Forward windows.** All first labels were correct but no reading retained half the packet on delivery. The first arriving neutral reading occurred at 30.4 and the first intensity reading at 31.8.

**Compact windows.** The neutral detector returned all 25 labels with no wrong unanimous samples. It completed its source triples at 26.5–26.7 and delivered them at **27.4–27.6**. At least 53.82% of charge and 53.58% of projected intensity remained within four units. The largest cumulative age score up to the latest available phase sample was .105% or less. That sample was .2 units old. Treating its time-stamped reading as the current age without extrapolation gave an instantaneous error below .682% of elapsed path time at delivery. The independently computed age score using phases at the report times, accessible only afterward, was below .104%.

The compact intensity detector also produced the correct first triple for every product. Two individual unanimous samples were wrong, and only five of the 25 deliveries met both enclosure conditions. Thus the smaller neutral measurement is the successful alternative under these assumptions. The evidence still falls short of a concentrated clock carrying and reporting the product through its own intensity in every case.

## Reproduction

The [protocol](protocol.md) specifies the observation budget and both alternative geometries. The [extension](extension.md) documents the additional pairs. Use `sh replay.sh` to recompute with Python 3 and C++17, or `sh replay.sh --score` to regenerate the solver source and score the stored records. Summary (`summary.json`) includes the archived comparison, delayed trajectories, individual source and delivery metrics and latest available ages. The audit (`audit.log`) summarizes both channels. The source builder changes the observation rule and extends the recording horizon while retaining the R141 launch and field update.
