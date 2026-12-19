# R1146 | How far can a common phase calibration go?

**A single monotone phase calibration can fit the wide k=2 rest, .3 and .5 trajectories within 370.097 ppm.** A four-event argument rules out anything below 370.096 ppm. These nearly coincident bounds apply to the measured integer events on the three original nominal paths. The fitting procedure uses the correct elapsed ages at all three speeds. It cannot supply an independent prediction of those same ages.

## Lower bound

A monotone calibration must assign at least as long a duration to a phase interval as to any contained interval. The resting phase at 2075 and 3076 lies inside the .5 moving phase at 2397 and 3552, with positive margins .005999 and .033369 radians. The resting duration is 1001 units. The moving duration is 1155√.75 = 1000.259341 units. Thus an allowed fractional error ε must satisfy

    (1−ε) 1001 ≤ (1+ε) 1155√.75

or ε ≥ 370.09627571 ppm. This cycle (`tables/joint-f370.cycle`) is unchanged in the two-record problem. Adding .3 does not increase the minimum perceptibly. The original data (`../../round1132/speed/results.log`) give a much larger .5 error of 855.604 ppm with direct inverse-rest calibration.

## Upper bounds on the recorded events

The [solver](common.py) aligns phase at launch and uses all 6,001 events from 2000 to 8000 on each nominal path. Each distinct phase has one indicated age. For every within-path pair spanning at least 1,000 units, the indicated difference must fall between 1−ε and 1+ε times the actual duration. Adjacent ordered knots enforce monotonicity. The earlier [R1113 method](../../round1113/shared/report.md) represents these inequalities using running minima and a difference-constraint graph. I modified its suffix construction for [paths with variable increments](repair.md). The issue was detected by a verification failure on the initial centroid fit. Every result reported here uses the repaired graph.

The direct enumeration (`certificate.csv`) covers all 36,515,410 eligible intervals on the joint nominal paths. The near-minimal table (`tables/tight-f.npz`) has worst discrepancy 370.09628572 ppm. Some adjacent slopes are zero and one exceeds 16,000 age units per radian. Requiring slopes between 1.25 and 2.25 gives a four-event lower bound (`tables/joint-s398.cycle`) of 398.38925779 ppm. A strict table (`tables/strict.npz`) stays inside both slope limits and reaches 398.38926780 ppm. Values are numerical bounds for finite floating-point records. Tiny slope roundoff in the original graph output was removed in [strict.py](strict.py) before repeating exhaustive evaluation. The tables have an arbitrary additive origin, since the test concerns elapsed time alone.

|Training set|Lower bound ppm|Verified upper ppm|
|---|---:|---:|
|Rest and nominal .3|143.20287|144.00001|
|Rest and nominal .5|370.09627|371.00001|
|All three nominal|370.09627|370.09629|
|All three with slope limits|398.38925|398.38927|
|Rest and .5 on direct centroid|493.81132|494.00001|
|Rest and .5 on delayed receiver|337.63765|338.00001|

The last two rows each use the corresponding [R1143](../../round1143/recenter/protocol.md) paths and a separate fitted table. They do not assert one table shared across path definitions. All nominal launches use W=70, positive k=2, an axial contraction for moving launches, h=1, dt=.05, and isolated undamped domains, with longer axial extent for .5.

## Simpler constructions

Arithmetic means of full inverse curves use only one averaging rule. Beyond a moving curve's upper phase limit, the extension follows additional rest increments. The rest and .5 average (`base-means.csv`) reaches 427.77, 354.28 and 427.80 ppm on rest, .3 and .5 respectively. The three-way mean (`base-means.csv`) reaches 413.02, 236.19 and 468.09. A calibration built without .5, averaging rest and .3, yields 702.13 ppm on .5. This comparison is retrospective. Many feasible tables exist, sometimes with very different behavior between the fitted knots.

## Spatial refinement

The [spatial transfer and impossibility test](spatial-results.md) is decisive on h=2/3. The moving .5 and rest histories require ≥625.589 ppm from any common monotone conversion. A separate coverage argument preserves the 500 ppm impossibility for every constant phase-origin adjustment within one turn. These are results on that mesh, and the original h=1 table remains feasible on its training histories.

## What was actually withheld?

The original R1128 .3 and R1132 .5 trajectories and their shared stationary reference were **training records**. Their physics and principal rate results were known before registration. The graph table was fitted to all three, including the .5 launch. The rest–.5 arithmetic mean also uses that exact .5 history. Neither result predicts an unseen speed-.5 preparation. The inverse curves in the mean do not use the .3 history directly, but .3 outcomes had already been seen when choosing the mean. Its .3 result is a retrospective check.

The [first transfer protocol](protocol.md) fixed the graph methods before solving. The table hashes (`transfer.sha256`) were saved before examining transferred scores. The [subsequent means protocol](alternative.md) followed the fit, before inspecting any R1140 transfer scores. The four graph tables and four averaging rules were fixed before viewing the R1140 measurements used below. The R1140 jobs were already running. These scores prospectively test numerical resolution transfer to new records at the same speeds and with the same physical preparations. A future physical trajectory with different launch parameters has not been tested. The rest–.5 mean is highlighted after seeing which of the frozen transfer tests succeeded. All alternatives are reported.

### Temporal refinement

The held-out [R1140](../../round1140/wide/protocol.md) reduces the time step from .05 to .025 with h=1. Values are maximum absolute ppm. The two graph tolerances were fixed at the smallest feasible integer and at 500.

|Base calibration|Rest|.3|.5|
|---|---:|---:|---:|
|Graph 371|510.81|479.01|586.25|
|Slope restricted 399|501.58|469.89|498.71|
|Graph 500|639.83|615.04|787.94|
|Slope restricted 500|602.58|570.90|599.39|
|Original rest only|112.78|357.14|772.20|
|Mean of rest and .3|239.16|171.32|754.90|
|Mean of rest and .5|473.15|320.68|433.48|
|Mean of all three|457.06|218.31|551.46|
|New rest reference|0|381.89|785.28|

The last row recalibrates with the new stationary trajectory. Graph tables cover all events except the first .5 event, which falls below their minimum fitted phase. They test 11,739,435 intervals there. All means include every event, including 11,744,281 pairs on .5. The graph scores (`time.csv`) and mean scores (`time-means.csv`) preserve extrema and support. The unrestricted graph missed 500 ppm under temporal transfer as predicted.

## Between-event stress test

After fitting integer events, the [interpolation protocol](interpolate.md) checks two hypothetical continuous extensions of the inverse-phase curves. These are interpolated surrogates. No new sub-step field measurements are assumed. Under monotone cubic interpolation the empirical integer-event optimum does poorly between samples. At quarter-event spacing its largest error reaches 1,075 ppm at rest, and the slope-restricted optimum reaches 569 ppm. Averaging rest and .5 remains below 428 ppm on this grid.

For the cubic surrogate, the .5 nominal phase endpoints 2393 and 3548 span 1,000.259341 units in motion but 1,001.115167 at rest. The same reading applied to both therefore requires at least 427.619 ppm. A numerical upper bound from the arithmetic mean is 427.995 ppm on every continuous interval. Linear interpolation instead gives 427.948 to 428.233 ppm. These bounds condition on the choice of interpolation and on ordinary floating-point calculations.

The [enclosure calculation](surrogate.py) splits at the union of interpolation knots. On each resulting cell the derivative of mean minus true age is quadratic or constant, so endpoint and vertex evaluations bound its magnitude. Each cell is further subdivided into 64 equal phase spans. Bound the range of the error in each span from its left value and the derivative limit. Include every pair of spans whose maximum time separation is at least 1000 and use their minimum separation as denominator. A prefix minimum checks each trial tolerance. The output (`surrogate.log`) also includes a coarser subdivision.

## Reproduction

Run `bash replay.sh` to verify the frozen hashes and the fitted certificates and to reproduce the analyses whose source records are available. Set `SOLVE=1` to regenerate graph tables using a C++17 compiler. The working directory contains the fitted coefficients, witness endpoints, complete interval counts and intermediate calibration diagnostics. The [initial protocol](protocol.md) gives the measurement rules. There is no field evolution in this round.
