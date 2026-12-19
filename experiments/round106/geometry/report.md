# Can an observer infer dimension from arriving waves without knowing the source?

Four equally spaced receivers classified all 768 new noiseless cases with unknown launch positions, amplitudes and compact nonnegative source profiles. With independent relative readout errors up to 1%, accuracy fell to 51%. The first arrival times alone were identical in different dimensions. The useful measurement was how the wave amplitude changed across the receivers.

![Spatial dimension inferred with and without an estimate of the source position](geometry.svg)

## What the receivers measure

Use the [alternating background](../../round72/topband/report.md) and graph family of the [earlier return experiment](../../round87/dimension/report.md). Every case keeps the twisted XY plane, five counter values, the same total link weight and the same local evolution. The remaining directions can vary. We observe the average over the five counter values, which obeys an ordinary scalar equation at linear order. This channel cannot distinguish the twist from zero. We test differential responses around the tuned background.

Take three systems with two, three or four extended directions and the same link weights along X. Place point receivers at 120, 240 and 480 sites on that axis. After a unit additive acceleration at tick zero, the earliest signals appeared at ticks 25, 49 and 97 in all three systems, with the same amplitude at each respective arrival. At most five sites can be traversed in one tick. The first signal has to use only those forward moves. It never samples an extra direction.

For a more informative measurement, let each receiver add up 700 readings taken four ticks apart, weighting each successive one by exp(−0.08) relative to the last. Denote the result at distance r by Z(r). The [derivation](methods.md) predicts the large-distance form

    Z(r) ≈ A exp(−κr) r^(−α),       α = (d−1)/2.

A depends on the source and gain. κ depends on the temporal weighting and the speed of propagation. Comparing three distances removes both from this approximation.

    d ≈ 1 + 2 log₂[ Z(R)² Z(4R) / Z(2R)³ ].

The [primary test](protocol.md) used R = 120 microscopic sites. The source could have any nonnegative distribution over a box extending five sites from the nominal center along each axis, with independently delayed parts. For the computed kernels a convex-hull bound covered all such mixtures. Across fifteen geometries the estimated ranges were 1.85–1.95, 2.90–3.11 and 4.04–4.44. Rounding identified every dimension. When the last direction of a four-dimensional system had only ten sites, the same estimate was about three.

## What if the launch position is hidden?

Add a fourth sensor at 3R. With four sensors equally spaced along a known ray, take consecutive differences of the logarithm of the readings, then differences of those differences. Their ratio estimates the unknown distance from the launch in units of receiver spacing. One more division then gives the spreading exponent α. The detector needs common timing, relative gain calibration and the order of sensors moving away from the source. It receives no dimension, link weights, source profile, speed or exact location.

We [tested this method](origin.md) on twelve new geometries with a total of 768 seven-part sources. Their centers were displaced by up to fifty sites in either direction along the ray. Assuming the original center gave 502 correct classifications with the three original receivers. Using all four gave 768. The median error in locating the center itself was 6.43 sites. The method identifies a dimension more reliably than it locates the source.

These results use a transformed propagation calculation. A separate [tick-by-tick test](validation.md) launched a distributed pulse in each dimension. The four-receiver estimates were 1.985, 2.993 and 3.982. All twelve weighted signals agreed with the independent calculation to relative error below 6.55 × 10⁻¹¹.

The precision requirements are substantial. In 12,288 random perturbations of the new cases at each level, all classifications passed with up to 0.1% relative error, but only 6,263 passed with up to 1%. Considering every possible pattern of 0.1% errors, only 765 of the 768 cases were guaranteed. For the four-dimensional trials, the median tolerable worst-case additive error per sample was about 3.9 × 10⁻¹⁷ after normalizing the total input acceleration to one.

## What remains ambiguous?

The sign of the source matters. A two-dimensional launch with a positive central pulse and two negative transverse neighbors gave an apparent dimension of 4.26 in the matched-speed test. A genuine four-dimensional point gave 4.27. This has a continuum explanation. The negative transverse second derivative of a radial wave kernel on its axis equals 2π times the point kernel in two more dimensions. The finite lattice only approximates this identity. In the equal-weight two-dimensional test the primary estimate reached 4.53 and rounded to five, missing the prediction of four.

A stronger ambiguity survives perfect point receivers. In the linearized model, allow an extended signed source along an unmarked direction. It can reproduce all the marked-plane signals of a higher-dimensional point source through any chosen finite time. We [constructed such a source](hidden.md) in three dimensions to imitate a four-dimensional point. Its support can extend 14,000 sites. The measured mismatch across 900 counter-specific samples was below 1.53 × 10⁻¹⁶. The proof in the [technical appendix](methods.md) also covers the longer sensor record. The source needs to be chosen for the target and horizon.

**The inference concerns how many directions a specified disturbance can spread into.** It depends on the dynamics, preparation and available measurements. It does not show a mechanism selecting three spatial dimensions.

Run python3 run.py to score archived data. Run sh replay.sh --fresh for a new CPU acquisition with a C++17 compiler and Python 3.
