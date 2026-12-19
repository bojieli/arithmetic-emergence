# R1108 | Clock age along measured paths

**The energy-adjusted .2 and .3 launches keep their 500 ppm agreement on measured paths.** Every tested interval of at least 1,000 proper-time units passes for all four adjusted launches. Every unadjusted interacting launch has failures. The distinction survives a delayed receiver that infers its launch velocity from the observed field. The free control is sensitive to how the observation aperture moves.

## Measurement

The [primary design](protocol.md) follows the [R1103](../../round1103/moving/report.md) intensity centroid of the axial profile at transverse radius ten, using only the present snapshot. Its archived radius-240 aperture follows the grid point nearest the nominal launch trajectory. The underlying data are the same as [R1106](../../round1106/age/report.md). No new field evolution is involved. [Independent extraction](raw.py) from complex field records reproduces the centroid and its phase by Neville interpolation. On both rest and motion records, sum √(1−Δz²) over successive unit intervals of the observed centroid path. Convert accumulated clockwise phase into rest age by monotone cubic inversion of the corresponding rest curve. Subtract the two clock readings and divide by the moving path's elapsed age. The discrepancy from unity in parts per million is the clock error. Launch phase is zeroed, with rotation sign reversed in the chirality control.

The phase converter receives no velocity or sample timing. Both calibration and acquisition still require a regular sampling network. All observed one-step phase increments are positive and even the largest twelve-step increment is less than one full turn. Consequently the scalar phase at retained events is invariant to packet loss after acquisition for all gaps ≤12. The clock may still misreport path age. All results below concern this continuum simulation and the selected intervals.

## Complete comparison

The whole column uses 2000–8000 for the direct centroid. Other columns give the signed error of greatest absolute value among **every pair of integer endpoints** from 2000 through 8000 whose proper separation is at least 1,000. The delayed receiver ends at 7990 to allow for acquisition latency. All columns in ppm.

|Launch|Centroid whole|Nominal worst|Centroid worst|Tapered worst|Delayed worst|
|---|---:|---:|---:|---:|---:|
|.2 original|−489|−1,394|−1,393|−1,393|−1,394|
|.2 adjusted|+51|+340|+338|+338|+338|
|.3 original|−1,115|−3,180|−3,174|−3,175|−3,175|
|.3 adjusted|+109|+398|+393|+393|+392|
|.2 original half step|−493|−1,400|−1,399|−1,399|−1,399|
|.2 adjusted half step|+47|+335|+334|+334|+333|
|.2 original wide|−528|−1,362|−1,360|−1,360|−1,361|
|.2 adjusted wide|+18|−429|−428|−428|−428|
|.2 original fine space|−489|−1,394|−1,393|−1,393|−1,394|
|.2 original symmetric|−423|−1,644|−1,645|−1,645|−1,645|
|.2 linear free|+9,810|+11|+27,927|+11|+11|

The sign-reversed original reproduces its rate to rounding. In the direct centroid comparison, 6,862,347 of 12,402,690 .2 original intervals miss tolerance and 11,848,006 of 12,263,628 .3 original intervals miss. The corresponding adjusted counts are zero. For durations ≥3,000, the worst direct errors at .2 are −781 and +132 ppm, and at .3 are −1,645 and +255. Primary results (`results.csv`) include both halves, all endpoint counts and extreme windows. Secondary results (`more.csv`) cover the taper and initial receiver. Final receiver results (`fixed.csv`) include launch latency.

## What no shared phase calibration can repair

A single nondecreasing function of accumulated phase applied to both rest and motion must assign no greater duration to an inner interval than to a containing one. For true inner age B greater than outer age A, the smallest possible common fractional tolerance is at least (B−A)/(B+A). This argument uses four measured endpoints and no phase interpolation.

|Original launch|Inner moving frames|Outer rest frames|Moving age|Rest age|Bound, ppm|
|---|---|---|---:|---:|---:|
|.2|5793–6861|5673–6718|1046.38177|1044.99997|660.71|
|.3|5808–6864|5534–6538|1007.17336|1004|1577.86|
|.3 long|3640–6864|3468–6538|3075.02423|3070|817.61|

The .2 containment margins are .00555 and .00152 radians. Both are positive. All unadjusted interacting controls have a bound above 500 ppm at the 1,000 cutoff. The corresponding .2 and .3 delayed-receiver bounds are 663.01 and 1552.45 ppm. These are sufficient witnesses. They are not asserted optimal. The obstruction applies to shared monotone phase-only functions with this origin, leaving open additional state variables, separate calibrations and other paths. Direct witnesses (`witnesses.csv`) · Delayed witnesses (`fixedwitness.csv`)

## Why the free-wave prediction failed

The direct finite aperture jumps by a grid point at each update. A diffuse wave places appreciable intensity near its edges. At those jumps the free centroid's mean velocity is .4082, versus .1483 between jumps. Its speed standard deviation is .1274 and peak speed .6551. This path is timelike but repeatedly changes velocity. Between 2000 and 8000 it accumulates 5821.39 units of age against 5878.45 for the straight segment joining its endpoints. The geometric difference alone is 9,801 ppm, almost the entire discrepancy. The actual clock reading tracks the straighter course much more closely.

A [secondary test](causal.md) centers a continuous cosine taper at the nominal path, full to 199 and zero from 239. The free centroid velocity standard deviation falls to .000121. The age penalty falls to .008 ppm and the worst timing error to 11 ppm. The delayed receiver also passes. The failed primary prediction remains a warning about computing path age from a location estimate that jumps even when the wave is smooth. Path diagnostics (`paths.csv`)

## A receiver using only past observations

The second method [starts from rest](launch.md) for two frames so the initial records at ±h can arrive at the origin. It estimates the local spatial phase gradient k and sets velocity k/√(k²+m²) using the known mass and chirality. Its feedback uses the centroid offset measured 320 frames earlier at radius ≤160 around its own past location, tapering over the last 40 units. This runs with no target speed. Archive coordinates use the nominal speed to locate stored grid sites. Every queried window fits within the archive with at least 75.58 units to spare. The launch gradient encodes the prepared motion, so this is not a blind body search.

The receiver obtains each eight-site interpolated phase after a ten-frame delay. Maximum required propagation distances leave at least 63.34 units of slack for centroid data and 2.97 for phase. Both are evaluated against the actual arrival position. The clock reports the age at the sampled event. The smallest relative amplitude after 2000 is .124 and the largest twelve-frame phase advance is 4.999 radians or less. The initial study supplied the launch gradient immediately. Adding the launch wait changed every worst-window error by less than .1 ppm. This assumes synchronized sensors, regular acquisition, stored observations and no sensor noise or backreaction. [Implementation](delayed.py) · Receiver diagnostics (`fixedpaths.csv`)

## Reproduction

Run `bash replay.sh` here. The script checks frozen files, uses the compact local records and reruns all comparisons without GPU access. Verification (`verified.txt`) recomputes 60 strict witnesses from complex streams and independently checks 120 exhaustive scans by prefix extrema. For any proposed upper rate, subtract that rate times path age from the reported age. No eligible endpoint difference can be positive if the rate is a valid upper bound. Compare each endpoint with the minimum over its eligible earlier prefix, and analogously for the lower bound. The optional extraction scripts require the original R1103 raw arrays on cloudml2.
