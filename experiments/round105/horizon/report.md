# What changes when the receiver waits longer?

**The original eight-hop detector eventually announces zero for every active pair.** Its 72 correct answers out of 200 are precisely those with product zero modulo five. It also announces zero in every one of the 40 B-only controls. These observations invalidate the interpretation that waiting longer always restores the missing product.

## Eight-hop test

We extended the N400 records from 112 to 240 frames while preserving the R104 measurements exactly in the shared prefix. The first write B occurs after a hidden delay of 8–15 updates. A follows two ticks later. The resulting record contains 223–230 updates after A. Each operand is eight long hops from the receiver. The 200 active cases cover all 25 ordered pairs modulo five and eight phases. The 88 omission records comprise 40 A-only, 40 B-only and eight empty records.

At both 32 and 40 bits, the 10⁻⁸ detector made every active announcement between lags 110 and 118 after A. Every label was zero. With 40 bits and a lower threshold of 10⁻⁹, it correctly identified every product at lags 86–95 but falsely announced zero on all 40 B-only trials at lag 107. These later false alarms refute the secondary prediction. Observing only the original short record would miss them. The threshold choice used earlier eight-hop data, so recognition within that prefix is exploratory.

## Can the receiver test whether A is present?

R104 showed that no common magnitude threshold for this detector could correctly classify all active and omitted records across two, four and eight hops. We therefore tested an observable with different symmetry. B begins as a first harmonic across the five counter values and has zero counter mean. A is counter-neutral. The background oscillates with period eight ticks. At each of the 100 spatial points p the receiver computes

Mₜ(p) = [uₜ(p,0) + ⋯ + uₜ(p,4)] / 5.

The first time maxₚ |Mₜ(p) − Mₜ₋₈(p)| exceeds .001, set a persistent flag. Begin the original two-frame angular detector at that frame with a 10⁻⁹ threshold and 40-bit samples. It receives no timing, distance, phase or operand labels. The new decision uses the same sites, eight frames of additional memory and knowledge of the background period. Nonlinearity means neither the B cancellation nor the background cancellation is guaranteed.

The flag set on every active and A-only record and never set on any B-only or empty record. All 200 eight-hop answers were correct, all 88 omission records stayed quiet, and all force-window checks passed. At each correct announcement, the R102 radius-20 gradient test agreed with the reference within .313%, including the R104 rounding allowance. This is one local measurement of a prescribed source.

The gate was designed after examining R104 cutoff conflicts and before scoring the R105 long records. Replaying earlier data gave 200 correct and 88 quiet controls at each of one, two and four hops. The corresponding lags were 3–10, 6–15 and 19–35. The one-hop record has only 34 frames, the two- and four-hop records have 112. The eight-hop prefix is part of the long run, counted once. Changing the flag threshold to .0001 or .01 retained all these product and control verdicts. These secondary checks reuse prepared trajectories.

## Held-out six-hop test

The six-hop separation was unseen when the readouts were defined. The gate gave 200 of 200 correct answers in 43–58 ticks and all 88 controls remained quiet through the full record. The local gradient discrepancy including rounding was below .181%. The two additional flag thresholds also passed. Without the gate, the primary readout produced 151 correct, 49 wrong and 40 false announcements. Raising precision alone gave 152 correct, 48 wrong and 40 false. Lowering the cutoff at 40 bits recovered all 200 answers with 40 false controls. This refutes the expectation of zero false announcements for the ungated readouts.

Across the five separations the same gated detector therefore recovered 1,000 of 1,000 active pairs and rejected 440 omissions. Only six hops was a new held-out separation. This is deterministic interpolation on one prepared periodic background. The observer still knows the sampling period and the spatial projection, and the inputs differ in both counter symmetry and amplitude. The test does not establish a distance-independent detector for general waves.

## Periodic input copies

At eight hops the phase-zero doubled cover matched all N400 declarations and timing despite 1,272,571 different raw receiver values starting 132 updates after B. The largest difference was below 3.86 × 10⁻⁶. In particular, the false zeros appeared before any measured difference. The covering box uses only one pair of finite writes while repeating the same background and source. The R104 comparison argument, now at a minimum axial separation of 620, bounds the effect of further input images in the doubled cover by 7.09 × 10⁻⁷² through 232 steps in exact arithmetic under the same force-window assumption. It does not bound numerical integration error. The six-hop run had no covering comparison.

## Replay

Use `sh replay.sh` with the R103 d = 5 and R104 N400 raw records, plus the R104 eight-hop doubled-cover record, in their neighboring directories. For new data use `sh launch.sh 40 400`, `sh launch.sh 40 800` and `sh launch.sh 30 400`. The R104 binary format now has 240 frames per trial. The primary, secondary gate and near-distance protocols have separate hashes.
