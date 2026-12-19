# Which features of a three-dimensional clock can an axial model recover?

**A one-dimensional evolution coupled to a sum over transverse modes predicts both phases for a specially prepared moving wave.** All six settings passed the phase and local clock tests. Substituting a slightly different initial envelope caused failures in all six.

![Phase prediction by mode count and initial envelope](modes.png)

## Why the reduction works

The wave packet moves along W. Each point also carries a five-valued cyclic coordinate. We call the common value across those five copies the carrier. A small second Fourier harmonic across copies carries a separate phase. At a chosen time a writer copies a rotated, halved perturbation into a sphere on the moving packet. We ask whether a lower-dimensional computation can predict both oscillations.

The logarithmic force gives an exact algebraic separation away from the numerical floor. If the transverse envelope is a stationary solution on the mesh, the neutral carrier reduces to a nonlinear one-dimensional equation. For the small tag, the twisting of the five copies across the transverse grid enters a fixed Hermitian matrix. Expanding in its modes leaves a set of one-dimensional equations. A spherical write mixes those modes. We use different subspaces before and after the write to represent the changing transverse shape. The [derivation](methods.md) shows which steps need the stationary envelope and which need a weak tag.

The sender still uses a finite nonlinear pilot. The observer predicts one positive reference from the initial state, with no later pilot measurements. It uses that forecast to decode four angles against eight candidate classes. We retained the same three W speeds and two write times as the [full spatial study](../../round64/tangent/report.md). The matched stationary-profile trajectories were new. The earlier Gaussian trajectories were already available. Forecasts (`freeze.sha256`) were fixed before acquiring the new 3D data.

## Separating three errors

**1. Error from keeping finitely many modes.** Compare the axial model against the full three-dimensional first variation with exactly the same initial envelope. With 8, 24, 48 and 96 modes before the write and twice that many after it, the worst phase errors were 0.306, 0.0946, 0.0358 and 0.00198 rad. At the primary 96-mode order, maximum complex tag mismatch divided by target RMS magnitude was 0.00247. Both errors passed the specified 0.01 bounds. The largest center difference was below 4 × 10⁻¹⁴ in model units, with no changes in the discrete axial mask radii. An [exploratory doubling](refinement.md) reduced worst angular discrepancy to 5.13 × 10⁻⁷ rad.

**2. Error from linearizing the weak tag.** Compare the three-dimensional first variation against the actual nonlinear wave using the same stationary envelope. The maximum phase error was 0.02592 rad. This is larger than the projection error. The combined reduced model also had a 0.02592 rad worst error. It decoded all 24 trajectories at all 601 sampled times, and all six settings passed fine phase, accumulated change and both local rate tests. The largest discrepancy of the tag rate on any 20-unit window was 0.0286%, below the 0.1% tolerance. With the original Gaussian, the corresponding full first variation applied to its own target achieved a maximum phase error of 0.01310 rad.

**3. Error from changing the launch.** Matching only the peak amplitude leaves a 1.947% relative Euclidean difference in the initial transverse profiles. Comparing the two full tangent runs directly, the tag phase changed by up to 0.528 rad. The carrier accumulated up to 0.189 rad of relative drift. The two full nonlinear launches also differed by up to 0.527 rad in tag phase. Applying the stationary-profile forecast directly to the original Gaussian targets gave zero of six settings with perfect class recovery, fine phase or local rates. These errors are measured separately and need not add linearly.

A [retrospective initial-state projection](projected.md) multiplied the stationary profile by 1.0148463. This coefficient minimizes the initial field discrepancy without using the subsequent history. The remaining profile difference was 1.285%. The maximum angular error against the earlier nonlinear waves dropped to 0.0835 rad, restoring fine phase and accumulated clock success in all six settings. Every case still missed a local rate tolerance, with worst tag windows from 0.114% to 0.235%. Independent launch conditions would be needed to validate this correction prospectively.

## Cost and limits

The primary approximation uses 96 prewrite and 192 postwrite transverse modes. One postwrite slice has 96,000 complex tag coefficients and 500 real carrier values. The earlier full tangent solver used two fields with 187.5 million real values each. The reduction also stores a common basis of 288 vectors of 75,000 complex elements, about 346 MB. This makes the cost reduction smaller than a count of axial degrees of freedom alone suggests.

On the local CPU, shared basis construction took 1.89 seconds and the six primary forecasts took 2.18 seconds together after that. The individual 3D GPU simulations ran on a different machine with connection and compilation overhead. These timings describe measured workloads on separate systems.

These data test one propagation axis, one family of imposed launches, one tag amplitude and 120 time units of free motion after a known write. They do not validate arbitrary motion, an exact finite-amplitude reduction, or a universal transformation of time. The finite cyclic structure determines the transverse matrix. The axial separation also needs the chosen logarithmic force.

[Protocol](protocol.md) · [Independent checks and replay](replay.md)
