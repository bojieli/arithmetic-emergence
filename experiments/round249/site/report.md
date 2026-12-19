# What a single point can infer about dimension and arithmetic

**One normalized impulse record identified the number of axes, loop order, axial length and wrap in all 216 candidate cases. Yet the spectral growth test on those same records matched the assigned number of axes only 20 times.** The two tests ask different questions. The first recognizes a specified equation and graph family. The second asks how the local response scales with the width of a time window.

This is a test of the derivative at zero amplitude. A single site is displaced and the same scalar is read over time. The observer knows the unit of time, the launch convention, both link weights and the possible families. No dimension label enters either decoder. The experiment extends the geometry portion of [R227](../../round227/joint/report.md). It does not recover total counter size or an interaction strength from this weak response.

## The four unknowns

The candidate graphs have two, three or four spatial axes. A unit square in two of these directions shifts a counter by one. Its order r is the number of repetitions needed to restore the counter. We tested the six divisors of 12. X has period 24. W has one of six periods from 14 to 30. A W winding either restores the X position or moves it halfway around the X cycle.

In three dimensions the square uses X,Y and the winding uses W. In four dimensions we add an independent cycle of length 12. In two dimensions X and W make the square, so W serves both functions. The weights per axis are multiplied by 3/d, keeping the total weight and alternating background fixed. These modeling choices help the observer recognize d.

## Matching and prediction

Apply the centered-momentum launch with a half first kick. Use ticks 3 through 80 to select a unique candidate with maximum error at most 10⁻¹⁰. Keep ticks 81 through 120 for prediction. We computed candidate histories by magnetic spectral decomposition and generated observations separately by coordinate evolution and a temporal polynomial transformation.

All 72 cases at each dimension were identified correctly. Maximum error on the reserved ticks was below 7×10⁻¹⁵. All 72 omitted-period controls, W=18 or 26, were rejected. These finite examples cannot establish uniqueness against arbitrary geometries. [R232](../../round232/regular/report.md) gives a class of extensions with identical answers to every fixed-position experiment.

The narrowest half-distance between different candidates was 1.162×10⁻⁷ of launch amplitude. It was attained by two four-axis graphs with r=6 and W=28 that differ only in wrap. A nearest-history decoder remains unique for smaller normalized errors. This noise statement concerns nearest-history decisions. The stricter 10⁻¹⁰ acceptance gate would reject many noisy records. Sampling every second or fourth tick at a known phase left the smallest margin unchanged at tick 80. Earlier records were less informative. At the 10⁻⁷ error level only 78 cases separated by tick 20 and 174 by tick 40.

## Why counting axes differs from measuring dimension

The first two readings already reveal the variance of local link strengths. Under the stipulated equal-weight convention this gives the imposed axis count exactly. That information is built into the rule. It cannot establish why a universe would have three extended dimensions.

For a scale-sensitive measurement, use the [R213 temporal filter](../../round213/response/methods.md) on the same scalar record. If a band of modes has the ordinary d-dimensional density of states, the filtered amplitude R(t) should scale as t^(−d/2) over a suitable range. Compare D(t)=log₂[R(t)/R(4t)] at t=1 and t=2. Require both within .45 of the same positive integer. These overlapping windows are a limited test for a plateau.

Of the 216 records, **20 matched the axis count, 35 gave another integer and 161 were unresolved**. The discrepancies were systematic. In ten three-axis examples the test returned five. Twelve four-axis examples returned six.

At d=3, r=12, W=24 and direct wrap, the two estimates were 5.365 and 5.276. Increasing all periods fivefold gave 5.387 and 5.395. At the same larger size, r=1 gave 3.310 and 3.189. The elevated exponent survived this box-size test.

The strongest links advance five sites. A square made of fifth steps shifts the counter by 25, with accessible order r/gcd(r,25). On the enlarged graph, where all periods are divisible by five, r=1 and r=5 give almost the same slopes. So do r=12 and r=60. Removing the unit links makes the paired returns identical at every tick by relabeling the accessible component. Restoring them separates r=12 from r=60 by at most 1.29×10⁻⁸ over 120 ticks. A counter can therefore affect the apparent dimension, and the same apparent dimension can arise from different counters. This is consistent with the [volume-growth calculation](../../round207/growth/methods.md) in which an unsaturated area coordinate contributes two powers of radius. These finite slopes alone do not prove that asymptotic law.

## What changes when the detector sees more than one scalar?

We tested two kinds of pickup, separately. One adds some response from other counter states at the same point. The other adds some response from the X position half a period away. Unknown contamination between zero and .75 can be fitted as an additional parameter. At fractions .25 and .75, all 216 tuples were recovered for either specified pickup type. Allowing either type in the comparison still leaves a conservative numerical half-gap above 1.21×10⁻⁸.

At complete pickup the conclusion changes exactly.

* Summing all counters removes dependence on r. A decoder assuming at most .75 contamination accepted the r=1 interpretation in every case, giving **180 wrong accepted orders**. No longer observation resolves an exact projection.
* Summing the two X locations removes the antisymmetric contribution that carries the wrap. This leaves 108 pairs of identical records. The restricted decoder abstained in all 216 cases.

Location matters in two dimensions for a different reason. Moving the source and detector together one X site preserved 42 of the 72 matches. The other 30 were rejected, exactly when r failed to divide W. A follow-up allowing unknown X position resolved every tuple, although several positions had exactly the same history.

The experiment supports joint identification under a known local measurement protocol. A scale-dependent dimension, a total counter cardinality, and the selection of three spatial axes each require additional evidence.

[Methods and checks](methods.md) · Decisions (`quality.txt`) · Scale results (`operational.txt`) · Aperture tests (`aperture.txt`) · [Replay](replay.sh)
