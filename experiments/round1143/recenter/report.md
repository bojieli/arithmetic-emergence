# R1143 | Does following the center rescue the wide clock at speed .5?

**Following the center improves the original worst interval but exposes a larger late failure.** In the [R1132](../../round1132/speed/protocol.md) W=70, k=2 launch at speed .5, the nominal worst error is +856 ppm. Tracking the instantaneous intensity centroid reduces that interval to +518 ppm, yet its worst error becomes +1,017 ppm. The prediction that the overall maximum would shrink failed. A delayed receiver that uses only past observations still reaches +753 ppm. Halving the simulation time step confirms these results.

![Receiver comparisons](comparison.svg)

## What was measured

The [protocol](protocol.md) compares a local complex carrier at radius 10 to the same detector's stationary calibration in R1128. Each path accumulates age by summing √(1−Δz²) over unit sampling intervals. The receiver adds clockwise phase advances and inverts a monotone cubic interpolation of the rest path's phase against its own age. The criterion is a relative interval-age error at most 500 ppm on every pair of integer events between 2000 and 8000 spanning at least 1000 units of moving path age. All measured-path rows below pass the amplitude and monotonicity checks. The second pair of launches uses R1140 at dt=.025 and the corresponding new rest trace. All fields are held fixed while changing the detector.

|Observation path|Original interval at dt=.05|Worst at dt=.05|Worst at dt=.025|
|---|---:|---:|---:|
|Nominal z=.5t|856|856|785|
|Direct intensity centroid|518|1017|1025|
|Continuously tapered aperture|524|1017|1024|
|Hann radius 20|696|885|893|
|Hann radius 40|531|960|963|
|Hann radius 64|522|992|997|
|Centroid offset averaged over past 21|444|977|985|
|Centroid offset averaged over past 101|207|783|790|
|Delayed receiver|215†|753|760|

All entries are ppm. The original interval is 2393–3548. †For the delayed path its true duration is 999.422 and the corresponding score is illustrative only. The primary direct centroid accumulates 1000.225, so that pair qualifies. The same detector's whole-period error is +393 ppm. It fails on 977,060 of 11,745,740 qualifying intervals. At minimum duration 3000 its worst error is +613 ppm, while the delayed detector reaches +345 ppm. Base paths (`base.csv`) · Finer time step (`fine.csv`)

The direct centroid uses the full 480-unit axial aperture centered near the nominal path. We also tested a smooth edge to check for the artifact seen in [R1108](../../round1108/path/report.md). Its effect here is small. The [delayed receiver](delay.md) waits two events to obtain the local carrier gradient, derives an initial velocity using the known mass and chirality, then corrects position from intensity measured within 160 units of its own location 480 samples earlier. The phase at a sampled event comes from eight surrounding sites and is available 14 samples later. The last sample is 7986. The queried sites lie in the assumed past cone with at least 77 units of steering slack and 2.9 units of phase slack. This assumes a regular network, storage, and synchronized communication. The clock reading pertains to the past measurement event.

## Two separate sources of error

**At the first extreme, the detector is off center.** The two nominal endpoints contribute +922.19 and −66.58 ppm. The first age discrepancy is −.92243, corresponding to a phase discrepancy of −.50056 radians. On the comoving slice the center of reflection symmetry of the intensity is displaced by +5.514 units. Sampling the resting field that far off center predicts −.34621 radians. Recentring the moving field on its own symmetry center leaves −.08221 radians. A radius-40 centroid estimates only +3.808 units and predicts −.14192 radians, so the attribution depends on the location estimator. The fine-step symmetry estimate predicts −.32017 radians of the observed −.47157.

This is a retrospective spatial diagnostic. At comoving offset Z and nominal lab event i the moving field is sampled at t=i+vZ/s and z=vi+Z/s with s=√(1−v²). Positive Z uses later samples. The stationary comparison is at t=si and z=Z. The base (`base.log`) and fine (`fine.log`) logs include a change from eight to twelve interpolation nodes in time.

**At the later extreme, the nominal clock itself is already fast.** On 6562–7740 its discrepancy is +758.71 ppm. For any measured path, split the residual into the nominal age discrepancy, the change in phase-derived elapsed age, the change from nominal duration to the straight segment connecting the observed endpoints, and the further reduction in age due to the actual path's speed variations. All terms are normalized by that path's own polygonal age.

|Path|Nominal contribution|Phase change|Displacement|Speed variation|Total ppm|
|---|---:|---:|---:|---:|---:|
|Direct centroid|758.66|327.73|−324.80|255.49|1017.08|
|Delayed receiver|758.85|−189.90|183.76|.36|753.08|

The first-order phase and displacement changes almost cancel. Suppressing the velocity variations removes the centroid's extra penalty, but the late signal still fails. Base decomposition (`base-decomposition.csv`) · Fine decomposition (`fine-decomposition.csv`)

## Matched rest and moving offsets

At fixed comoving Z, compare rest z=Z to moving z=vt+sZ, with the same physical transverse coordinate. Correct the initial moving phase by −mvZ for simultaneity. Also test zeroing each carrier at launch. **None of the 17 offsets from −8 through +8 passes at either time step under either convention.** The smallest maximum error in the corrected base test is +747 ppm at Z=1. Z=−8, −7 and −3 have nonmonotone phase at the base step and are unusable. Negative offsets near a carrier minimum can produce large winding errors. All base measurements (`base-offset.csv`) · All fine measurements (`fine-offset.csv`)

These failures concern the rest-calibrated receiver. Other conversions can behave differently. [R1146](../../round1146/common/shared.md) constructs a monotone table from both known histories, testing retrospective feasibility separately from prediction.

## Reproduction

Run `bash replay.sh` here. The independent checks (`verified.log`) compare initial data against R1128, R1132 and R1140, recover interval extrema using prefix inequalities rather than the original scan, and verify causal slack. Input records are locally archived. Only CPU calculations were performed for this study.
## Spatial refinement reverses the delayed receiver result

The original and time-only conclusions above apply to h=1. On h=.5 at dt=.05 the [predicted failure](spatial.md) of the delayed receiver **did not occur**. The nominal and direct centroid paths still fail. The original extreme at 2393–3548 is now +1402.90 ppm on the nominal path. Its first endpoint is −.65851 radians behind the rest phase. Displacement of +6.519 on the comoving slice accounts for −.53357 radians using the symmetry estimator, with −.04827 radians left upon recentering. This remains a retrospective diagnostic.

|h=.5 detector|Worst ≥1000|Worst ≥3000|On 6562–7740|
|---|---:|---:|---:|
|Nominal|+1503.78|+534.61|+357.84|
|Direct centroid|+776.43|+526.16|+554.25|
|Trailing 101|+401.13|+222.08|+360.51|
|Delayed|+405.47|+184.25|+347.34|

The late pair under the delayed receiver falls from +753.08 to +347.34 ppm. Only +.24 ppm comes from variations in the path's velocity. The new worst delayed interval is earlier at 2393–3615. Its positive error stays below the 500 ppm threshold. Among 17 matched integer offsets under each convention, all fail or are unusable. At Z=+3, the smallest maximum is +508.53 ppm with 44 violations for the aligned origin and +517.89 ppm for a zeroed launch. This finite scan leaves other offsets open. Paths (`half.csv`) · Offsets (`half-offset.csv`) · Late decomposition (`half-decomposition.csv`) · Verification (`half-verified.log`)

## Delayed receiver on multiple meshes

The [same untuned receiver](slow.md) passes at .3 on every available mesh. Each mesh has its own rest calibration. The worst signed errors in ppm are below. Every entry includes all integer event pairs from 2000 through 7986 with polygonal proper duration at least 1000. The archived signals allow exact replay with an independently checked nominal reading and centroid. Only acquisition through 8000 was simulated. Synchronization and sampling are external assumptions.

|h|dt|.3|.5|.5 limiting events|
|---:|---:|---:|---:|---:|
|1|.05|−141.60|+753.15|6561–7740|
|1|.025|−135.38|+759.56|6561–7746|
|2/3|.05|+140.75|+398.26|6596–7752|
|2/3|.025|+133.93|+380.33|6600–7756|
|.5|.05|+144.02|+405.47|2393–3615|
|.5|.025|+137.73|+380.64|2394–3620|

The .5 timing change at higher resolution is large and the maximizer moves. A single maximum cannot establish convergence. The result concerns the delayed observation path and its own elapsed age. The [fixed-path monotone calibration obstruction](../../round1146/common/spatial-results.md) still holds on both finer grids. Full delayed panel (`slow.log`)

On the joint h=.5 dt=.025 refinement, the nominal detector peaks at +1385.53 ppm and the direct centroid at +777.95. The delayed path and trailing average over 101 past observations both pass, with peaks +380.64 and +392.95. The aligned integer offset Z=3 now passes at +474.10. A fractional offset transfers across both time steps, as checked in [R1167](../../round1167/offset/report.md). Joint paths (`both.csv`) · Delayed h=2/3 dt=.025 (`slow-midtime.csv`) · Delayed h=.5 dt=.025 (`slow-both.csv`)
