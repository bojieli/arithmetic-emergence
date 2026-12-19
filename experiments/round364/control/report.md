# The multiplication loop is dispensable for the weak exterior

We changed the north step from adding x to adding one to the counter. In the first graph an east-by-m and north-by-n commutator increments the label by mn modulo five. In the second it increments by zero. The latter rule is exactly equivalent to five disconnected spatial lattices under the relabeling z′ = z − y modulo five. This relabeling is periodic since the box side is 600. It preserves the on-site Hamiltonian and label average. A constant-shift packet becomes a spatial carrier with y momentum shifted by 2π/5 in those coordinates. Its finite frequency near the selected momentum is a property of the preparation and dispersion. There is no global spectral gap on a disconnected copy.

We used the [R363 weak-field method](../../round363/exterior/report.md). All runs keep the same energy, Gaussian momentum weights, counter harmonic, kinetic interaction and spatial box. We selected the lowest band in each graph, so the internal eigenvectors and frequencies can change. Omission of the single zero spatial momentum in all cases ensures no division by zero. This changes the twisted gradient at r=100 from 1.000791 to 0.997549 relative to E/(4πr²), more than the graph difference. We draw no conclusion about small residual differences.

## Primary comparison

The [protocol](protocol.md) specified tests at r=75 and 100 at t centered on 225. At ordinary weight the two gradient ratios were 0.996395 and 0.997549 with the twist, 0.996403 and 0.997412 without. At primitive weight ¼ the corresponding ratios were 0.992246 and 0.999642 with the twist, 0.994383 and 0.998972 without. Every ratio was within 2% of unity, and differences stayed below 0.00214. The quarter weight also obeys the [linear speed bound](../../round363/speed/report.md).

For the disconnected low-frequency preparation with no carrier the respective r=100 results were −0.050870 and −0.050953. An evolving field left behind by a departing packet cannot be treated as a static source. The small negative gradient here does not establish a repulsive interaction. No second body was evolved.

## Why the choice of control matters

After the gradient test we measured the time-averaged free energy within a sphere. We integrated the label-averaged low spatial harmonics of (u′² + u Lu)/2. The site assignment can have either sign, so we separately checked kinetic energy normalized by its whole-box value. At r=100 all four oscillatory cases retained at least 99.66% by the first diagnostic and over 99.65% by the second. The two departing cases retained less than 0.007% and 0.013% respectively. These results are finite-time localization, with no demonstrated binding.

For a frequency pair i,j the energy coefficient divided by the initial energy uses the overlap weight in R363 times

    (1/2 + U/4) C(ωᵢ−ωⱼ) + (1/2 − U/4) C(ωᵢ+ωⱼ)

where U = ωᵢ/ωⱼ + ωⱼ/ωᵢ and C is the window-averaged cosine. The sphere integral multiplies this by 4πr³(sinc x − cos x)/x² with x = |K|r and limiting factor 4πr³/3 at zero. The kinetic column is twice the kinetic energy divided by total initial energy. As an observable check, subtracting the local u²/2 term corresponding to the weak coordinate change q → q − q²/2 changed every r=100 gradient ratio by less than 0.000011.

Run bash remote.sh for all cases on cloudml. scores.txt follows R363. contain.txt columns give case, radius, contained free energy fraction, twice contained kinetic fraction, twice total kinetic fraction, original gradient ratio and transformed gradient ratio. All are deterministic calculations with shared kernels. The control establishes a counterexample to necessity of the multiplication loop for this observable. It does not show that the two models have identical dynamics.
