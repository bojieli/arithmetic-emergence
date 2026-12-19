# Distance, delay and the finite measurement threshold

**A short record explained all two-hop misses and most four-hop misses. It did not explain eight-hop silence within the extended record.** The distinction matters because a detector can remain silent even after a disturbance has arrived.

## Design

Each plate was placed m long graph edges from a receiver at w = 0, with m = 2, 4 or 8. We kept the prepared N400 background, source, finite plate geometry, amplitudes and hidden onset of R103. We evolved all 400³ × 5 field values after the first write. Each distance includes eight phases, each with 25 active pairs modulo five and 11 omission cases. Every active pair includes two actual writes, even when one digit is zero.

All 864 records matched the R103 34-frame prefix bitwise, including both auxiliary gradient channels. The extension to 112 frames gives 95–102 updates after A, compared with 17–24 previously. All monitored updates remained within the force windows. The R103 receiver uses a 500-sample weighted sum per frame, 32-bit readings over width 256, threshold 10⁻⁸, angular tolerance π/20 around one of five unoriented axes, and two consecutive agreements. It is unaware of the onset. All lags count sample ticks after A. They exclude communication and processing.

## Frozen predictions and outcomes

At two hops the original 160 hits rose to 200 of 200. The receiver reached 120 by lag 16 and all 200 by lag 28, exceeding the prediction of 95% by lag 32. The first lag with half the cases recovered was 14. All 200 decisions precede the earliest possible periodic input image.

At four hops the original zero rose to 192 of 200. There were 20 hits by lag 32, 140 by lag 48, 168 by lag 64 and 182 by lag 80. The last hit came at 87. The prediction of at least half by lag 48 held, with the halfway point at lag 43. Path counting guarantees 120 hits precede periodic input images.

At eight hops no detector announcement occurred, consistent with the forecast of less than half by lag 95. The observation window ends before we can estimate a halfway point. No additional successes occurred outside the common 95-tick horizon. Across all three distances, all 264 omissions stayed quiet with no early or incorrect active announcements.

Among detected cases the median lags rose from 14.5 to 43. The estimate m/h is roughly 10, 20 and 41 ticks for the three separations. It does not predict the threshold-crossing time. The graph fixes the earliest possible disturbance, while the readout also depends on coupling strength, phase and measurement precision.

## Why the detector abstained

At four hops all eight misses had isolated qualifying frames but no confirmation on the following tick. Replaying unrounded readings recovered every case. A secondary sweep at 34, 36 and 40 bits recovered all 200 by lag 85 at each precision and kept all controls quiet. The eight-hop readout still abstained on every trial even before rounding.

To isolate mixing offline we projected the four-trajectory difference u(A,B) − u(∅,B) − u(A,∅) + u(∅,∅). This diagnostic requires knowing the inputs and matching four separate runs. Its median peak fell from 1.39 × 10⁻⁷ at two hops to 4.28 × 10⁻⁸ at four and 3.36 × 10⁻⁹ at eight. The largest eight-hop mixed peak was 8.01 × 10⁻⁹ or less, below the 10⁻⁸ threshold. The largest unrounded omission projection there was 2.24 × 10⁻¹⁰ or less. That gap motivated the lower-threshold experiment in R105. A separation of peak magnitudes alone does not guarantee correct product phases.

A supplementary R102 gradient check used the eight-frame mean of the local radial difference at radius 20 ending on each correct decision. We retained unrounded tensor averages. Because each tensor average is convex, rounding all inputs at b bits can change the difference by at most 2^(8−b). We added 10⁻¹⁰ for summation and multiplied by 4π × 1.01 × 400/.4 to bound the extra relative discrepancy. On all primary hits the combined discrepancy was below .35%. This tests one local derivative in the same driven background.

## What the periodicity test excludes

The earliest omitted periodic image of B has to travel at least 220 sites laterally and another 5m normally, or travel 400 − 5m normally. The two images cannot arrive before 44 + m and 80 − m updates from B, respectively. This is a bound on dependence, not a detectability threshold.

We then repeated all 36 phase-zero trials per distance on a doubled covering torus with 800³ × 5 field values. Its source and background are identical periodic copies of N400. Only the central plates are written. The extra periodic inputs cannot reach a receiver in this larger torus during the measurement window. All 6,048,000 raw receiver samples matched the corresponding N400 records bitwise. No declaration or lag changed. These 108 paired runs directly test extra input copies at one phase. They leave periodicity of the source and background untouched.

A separate comparison argument in `bound.md` gives an all-phase upper bound of 5.26 × 10⁻¹³ per raw reading on the influence of input images in exact arithmetic, conditional on the two fields remaining in the stipulated force windows. This cannot guarantee agreement after rounding or control floating-point integration errors. Those are reasons to retain the direct comparison.

## Reproduction

Run `sh replay.sh` with the R103 raw binaries in their original directory. The R104 binary layout is phase, a, b, 112 frames and 502 little-endian doubles. The last two values are auxiliary gradient measurements. For new acquisition use `sh launch.sh d side` with d in 10, 20, 40 and side 400 or 800. The 800 runs use phase zero only. The protocol, diagnostics and precision forecasts have separate hashes because the secondary decisions were made at different times.

## Why one threshold fails across distances

This diagnostic followed the primary results. For each pair of consecutive projections qualifying on the same angular axis, let its score be the lesser absolute real component on that axis. A record triggers if and only if its maximum pair score strictly exceeds the cutoff. Computing every increase in this running maximum also determines which label the detector announces for every possible nonnegative cutoff.

At 40 bits a cutoff of 10⁻⁹ recovered all 600 active cases, including all 200 eight-hop records. It also generated 15 false alarms at two hops and five at four. No fixed cutoff solves this conflict in this detector family. The strongest two-hop omission requires a cutoff of at least 2.2883 × 10⁻⁹ while the weakest eight-hop active case requires a cutoff below 1.0149 × 10⁻⁹. The maximum number of correct products with no wrong or false announcements was 455 of 600 at either 32 or 40 bits. This is a property of the observed records and the specific two-frame detector. Other observables or decisions may distinguish the records.

Run `python3 cutoffs.py` to replay the interval sweep. The bounds of perfect intervals in `cutoffs.json` include the lower endpoint and exclude the upper endpoint.
