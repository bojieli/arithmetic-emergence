# Separate local trajectories do not generally restore the two clock rates

The [frozen R1216 phase tracker](../../round1216/field/report.md) passes for both modes when the applied potential is proportional to the original interaction. When the same cyclically symmetric drive weights two distinct internal separations, letting each clock steer its own detector can make the disagreement larger. At 1/16 amplitude and η=.25 the common detector passed on both meshes while the first clock failed on its own path. The two modes already traveled at substantially different measured speeds in that test.

## Transfer without tuning

Use the [R1214 coupling](../../round1214/coupling/protocol.md) in an independent [R1212 RK4 integrator](../../round1212/independent/report.md). Write Uₛ for the sum over the five-cycle of (Xⱼ²−Xⱼ₊ₛ²)²/64. During the linear pulse the onsite potential becomes U₁−g[(1−η)U₁+ηU₂]. Here g is the same tapered x exp(−x²/(2·96²)) sin²(πt/128)/128 on [0,128]. Each experiment uses both waves together, W12, positive signs at full amplitude A=.009208151015845567 or A/16. Run on h=.25 and .125 at a common step .03125. The altered force is the corresponding linear combination of the two graph gradients. Force checks (`trials.log`) use a numerical energy derivative at fixed original edge coordinate. The largest work-balance discrepancy was below 6.9×10⁻⁹ of initial energy.

Each case has three independent detectors initialized at rest. The shared one follows the average of the two measured Bk/ω values, B=.95. The other two follow one each. For all three, read spatial phase slopes across ±.5 and frequency across ±.25 at the same earlier spatial point, then wait four units from the latest sample. Keep the [original filter, derivative compensation and caps](../../round1216/field/local.inc). The [generator](build.py) changes only the selector in the steering rule. At both resolutions, all measurement-to-decision margins at speed √B exceed .446 in distance and neither speed cap engages. Replaying the positions using only the delayed recorded velocity estimates recovers each path within 10⁻⁹. No externally supplied force or path enters steering. The η=0 positive full-amplitude shared path and readings agree with R1216 within 10⁻¹⁰.

For each detector sum the polygonal increments √(Δt²−Δx²/B). Infer age by inverting the undriven phase on the corresponding stationary mixed field. Score each mode on every quarter-unit endpoint pair between 128 and 208 with that detector's proper duration at least 32. At matching endpoints with both durations eligible, the pair error is the second relative error minus the first. Comparing raw ages alone would include different amounts of path time. The original 500 ppm threshold applies to each individual and pair. Require adequate amplitude, phase steps, speed, and at least half the total energy within 24 of each detector as in the [plan](protocol.md). These are global evaluation checks. The detectors do not receive energy information.

## Results

Peak absolute errors in ppm at h=.125. Individual columns allow every interval on that mode's path, including ones too short for the other. Separation is absolute spatial distance between the two independent detectors at 208. Shared and independent readouts use exactly the same underlying field in each row.

| Launch | η | Common first | Common second | Common pair | Own first | Own second | Own pair | Separation |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| A | 0 | 199 | 171 | 102 | 199 | 171 | 102 | .11 |
| A | .1 | 493 | 171 | 520 | 705 | 122 | 637 | 6.63 |
| A | .25 | 1445 | 925 | 1188 | 2463 | 411 | 2137 | 16.61 |
| A | .7 | 7625 | 5964 | 2699 | 6692 | 2279 | 4899 | 45.61 |
| A/16 | 0 | 318 | 266 | 68 | 317 | 267 | 67 | .13 |
| A/16 | .1 | 312 | 139 | 175 | 445 | 235 | 213 | 6.85 |
| A/16 | .25 | 275 | 422 | 307 | 642 | 191 | 456 | 17.14 |
| A/16 | .7 | 4897 | 4316 | 977 | 1175 | 94 | 1111 | 46.36 |

All 32 comparisons (`scores.csv`) give the same pass decisions on both grids. At full amplitude and η=.1, six of 17,955 common intervals on the finer grid violated the pair bound while each clock remained within 500 ppm. The independent case had 506 failing intervals among 17,766 jointly eligible. At one-sixteenth amplitude and η=.25 the independent post-drive speeds were .319 and .199 times √B. Their proper durations differ by up to 33,316 ppm of the mean at common endpoints. The independent first clock fails its own benchmark while the pair of relative errors stays within 500 ppm. At η=.7 the predicted improvement of individual timing at small amplitude occurs for both modes, but only the second passes its timing test. There the second detector speed also falls below .14√B and the first retains under 28% of the whole field energy in its aperture. That last gate penalizes separation itself. Timing alone is sufficient to reject the combined test.

## Is the steering delay enough to explain failure?

As a [retrospective diagnostic](lag.py), compare the detector velocity v and the local Bk/ω estimate w before filtering at the corresponding times, each normalized by √B. For a monochromatic Klein–Gordon mode, ω²−Bk²=m². The ratio between measured phase gain per path time and the rest frequency is cosh(atanh(v)−atanh(w)). At all separate detectors the observed peak interval average of this factor minus one was below 1.78 ppm. [Removing that factor](decompose.py) from each calibrated age increment changes interval errors by less than 1.77 ppm. For example the A/16, η=.25 first-mode peak changes from 641.69 to 641.71 ppm. The pure velocity-mismatch explanation is inadequate. This diagnostic uses the estimated phase gradients themselves. It does not bound frequency shifts from local dispersion, waveform distortion, altered rest evolution or errors in the approximation w=Bk/ω.

These conclusions are limited to two specific operational tracking rules, a shared supplied wave-speed scale, ideal local data and a stationary calibration. They do not exclude another trajectory or clock estimator that restores agreement.

## Reproduction

Run sh replay.sh here to verify [hashes](freeze.sha256), score all saved records and reproduce both diagnostics. Run sh replay.sh full to regenerate the twenty local simulations with C++17 and the project R408 Python environment. The [scoring code](score.py) records joint-endpoint extrema as first and second and independent absolute extrema as own1 and own2. See raw score log (`score.log`), velocity test (`lag.log`) and corrected peaks (`decomposition.log`). Saved-record replay passed locally.
