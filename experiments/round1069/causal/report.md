# R1069 · An order-only carrier clock under irregular sampling

**On all 15 tracked histories, the .046 clock reproduced its dense readings with at most 3.02 microtime RMS and 5.88 peak error on the primary phase schedules.** No exposed timestamps entered the clock. All twenty primary schedules passed, as did all twenty hidden random dropout schedules. A deterministic alternating schedule failed despite unambiguous phase winding. Stronger control of the sampling gaps gives a deterministic bound on these archives.

## Deployment

[Tick implementation](ticks.py). Supply the previously recorded no-drive R860 or R863 table for the same species and detector, tabulating projected phase, elapsed isolation age and normalized k2 amplitude. For each exposed input row, compute the 25 complex k2 components v and p=‖v‖/(1+mean of the 125 deviations). Retain the launch vector and project onto it. Add the principal phase change since the previous tick to the cumulative unwrapped angle. At this angle, interpolate age A and p₀ from 16 neighboring isolated knots. Let h=p−p₀. The clock outputs

    C_j = A_j + .046 H_j
    H_j = H_(j−1) + (h_j + h_(j−1))(A_j − A_(j−1))/2,    H_0 = 0.

The tick interface accepts one 125-vector. The post-launch state is the launch vector and a few scalars. Every exposure update uses only the present and past. The isolated table is a separate completed calibration that supplies the age unit and reference waveform. No cadence, pulse parameters, velocity, window or simulation step are input to the tick. The clock rejects backward increments and table overflow. This cannot detect all missed cycles.

The R36 input comes from the archived axial tracker, computed by six centroid iterations and six-point spatial interpolation independently at each observation. The detector needs simultaneous spatial data and a way to stay near the body. It assumes the k2 decomposition and launch event. The fixed-site control shows what happens if the sensor stays at launch. Neither sensor experiment demonstrates that the apparatus or the time standard emerges autonomously.

[Protocol](protocol.md). R945 impulse through 720 and R947 return through 960 at .004 and .008, plus R970 .008 coasting through 1072, each on W, M, P. Eight calibration knots remain beyond the last coasting index. No age restarts. The R970 early histories reuse the same experiment as R945 high. Treat the panel as a deterministic test set. All thresholds and comparisons are retrospective on prior dense histories.

For the primary schedule a monitor observes each archived row. After each tick, draw a fresh threshold uniformly in [.45,2.10] radians and retain the first row reaching that phase advance. This is a causal event rule on discrete input frames. The archive's finer sampling is essential for the trigger. A separate hidden dropout test sends only the retained vectors, with independent random gaps of 1–4 archive frames and no monitoring between them. All schedules include launch and a terminal reading requested by the evaluator. Random schedules use seeds 1069–1088.

## Stability at retained events

For each schedule and each exposure compare sparse and dense clocks at the same readings. Compute RMS across all retained ticks from launch and peak absolute difference, both in millionths of the simulation time unit. Passing requires every record to have RMS ≤10 and peak ≤50, valid winding and increasing ages. The randomized family needs 19/20 passes. The unchanged R1027 comparator uses its isolated lookup, scalar, five shape channels, lag features and fitted coefficients. All use their own dense readouts as references.

| Schedule | Largest monitored gap, radians | .046 worst RMS / peak | R1027 worst RMS / peak | Seeds passing .046 / R1027 |
|---|---:|---:|---:|---:|
| Trigger .45–2.10 |2.501|3.01 / 5.88|44.18 / 110.76|20 / 0|
| Hidden gaps 1–4 |1.813|2.51 / 4.61|32.02 / 98.42|20 / 0|
| Trigger 1.80–2.65 |3.038|3.20 / 6.10|31.12 / 81.99|20 / 0|
| Alternate 1, 7 |3.030|19.87 / 39.71|196.18 / 346.84|0 / 0 of 1|
| Every fourth |1.749|9.22 / 19.25|13.42 / 34.57|1 / 0 of 1|
| Every fifth |2.211|0.14 / 0.59|7.39 / 27.82|1 / 1 of 1|

The raw inverse A is invariant at common ticks to displayed precision wherever winding is preserved. For the three random schedule families the streaming audit (`audit.txt`) replayed 222,223 retained readings through Clock.tick. Maximum discrepancy against the vectorized implementation was 3.41×10⁻¹² simulation units. The study checks matched-isolation identity and half-history prefix agreement on the first seed of each unaliased schedule. Under primary thresholds the largest tracked RMS by species was .535 W, 2.282 M, 3.013 P. The worst P case was the .008 return. The fixed-site version failed all twenty primary schedules with worst RMS 486 and peak 1619. Numerical summaries (`scores.txt`) and per-record data (`records.csv`) use codes 0 raw, 1 carrier, 2 R1027 and −1 failed readout.

The number of retained observations alone is insufficient. In the high P return, the alternating pattern samples two of every eight frames repeatedly. A retrospective Fourier diagnostic (`beat.txt`) retains bands within .01 cycles/frame of 1/8, 1/4, 3/8 and 1/2 of the sampling frequency in h. Their sparse quadrature discrepancy has RMS 18.79, against 19.87 total. The remaining discrepancy after subtracting these bands is 1.58. This identifies a sampling interaction. No spectral correction or future samples entered the deployed estimator.

## What can be guaranteed on these histories?

For an admissible edge i→j on a particular dense archive define its local error eᵢⱼ as the single trapezoid on that edge less the sum of dense trapezoids, multiplied by .046×10⁶. With winding resolved, the raw lookup at j is independent of earlier choices. Thus the smallest and largest feasible prefix errors at j are the min and max over allowed i of the corresponding prior extreme plus eᵢⱼ. This dynamic program covers every possible schedule on the finite input grid.

Computed bounds (`bound.txt`) give peak at most 36.633 microtime for gaps 1–4 and 54.863 for gaps 1–7. An offline selected witness (`witness.txt`), subsequently replayed as fixed indices through the actual causal clock, gave 28.18 RMS and terminal −54.862 on the P return at .008. Its maximum phase advance was 2.863 rad. Requiring positive increments less than π prevents this winding ambiguity but leaves quadrature sensitivity. Even a maximum 1.60 rad allowed a P coasting schedule with 15.11 RMS.

For all schedules retaining launch and terminal with gaps 1–2, let bⱼ be the larger absolute prefix extreme. For any proposed RMS bound L, maximize the sum of bⱼ²−L² over a path by the same recurrence. A nonpositive result implies RMS ≤L because the path length is its tick count. The check (`guarantee.txt`) is strictly negative at L=10 for every record. Maximizing the envelope mean square gives a worst upper bound 6.435 RMS and peak 12.738. Every two-frame phase advance is at least .72760 radians. Hence a monitored first-crossing threshold no greater than .70 rad enforces this condition on these records. These are floating-point exhaustive finite-record bounds conditional on their original archive sampling, with no extrapolation to noisy values or arbitrary continuous histories.

At stride 8 all 15 tracked tests encounter nonmonotone phase. At stride 16 or one whole monitored cycle per retained event, all 15 can silently lose 45–67 cycles despite positive sparse phase increments. A separate monitor passing an extra wrap bit per gap removes that ambiguity for these data. Even with the bit, cycle sampling gave worst RMS 16.80. The wrap and averaging control (`mitigate.txt`) includes requested boundary ticks.

## Age readings and window summaries

The following .008 mean shifts C−t are in microtime, with timestamps used only in evaluation. The R947 comparison shows a positive accumulated gain after return. The .046 correction preserves that sign on all tracked records. It gives negative mean shifts for M and P at the fixed sensor even after the same return.

| Record | Window | Tracked W | Tracked M | Tracked P | Worst primary RMS, all high records in row |
|---|---|---:|---:|---:|---:|
| R945 |480–680|−9508.54|−9554.47|−9542.41|1.67|
| R947 |880–960|+10746.38|+10860.96|+10855.96|3.01|
| R970 |900–1072|−22527.40|−22511.95|−22515.15|2.48|

Dense readings (`dense.txt`). The worst primary shift of a late mean at the **same retained ticks** was only 5.04 microtime. Comparing an unweighted sparse mean with a dense window mean produced up to 280.75, of which 280.57 came from changing the set of observations. Requesting both window endpoints reduced the worst discrepancy to 214.71. Weighting by the trapezoidal increments of C reduced it to 45.18 against the corresponding dense trapezoid. Dense readings on those same sparse ticks with evaluator-time weights still differed by up to 44.36. Irregular window summaries mix cadence and clock behavior. A user lacking external timestamps cannot form C−t from this clock alone.

No fit here addresses point-particle accuracy, the existence of a path realizing the measured ages, or agreement between different clock species. Reproducing a dense readout preserves its physical biases. Run `sh replay.sh` here with the R417 environment and the archived local inputs.
