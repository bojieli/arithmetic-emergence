# Averaging the magnetic translates cancels the leading clock difference

The two clock harmonics agree through order γ² after averaging all five magnetic translations. A much smaller difference survives at order γ⁴. For the prescribed generated field, its leading one-way contribution comes from amplitude leaving the chosen transverse eigenvector and returning. A frozen nonuniform field also splits the group-averaged eigenfrequencies. A uniform field gives no such static split.

The test prescribes the background generated in R208 and varies the probe coupling to that profile. The clocks remain fixed. The test omits changes to the source's own state at higher coupling and any response to the probes. It therefore identifies a mechanism within this conditional model. It cannot predict all effects of that order in a closed simulation.

## Why the first difference cancels

Write p=γ². The first-order change in each resting clock rate is a weighted sum of the five internal scalar values, with the harmonic's normalized link density as weights. A magnetic translation cyclically permutes the scalar values. Averaging the five shifts pairs each scalar value with every weight equally often. The average therefore depends only on the scalar mean, irrespective of harmonic. This calculation assumes that all translates are accessible and equally weighted.

At the next order two applications of the perturbation can couple a clock out of its initial transverse eigenvector and back into it. In an eigenbasis these terms contain other band frequencies and matrix elements. Permuting the background values does not remove this dependence. We separated this return term from propagation inside the original eigenvector and from the explicit nonlinearity of the local scalar response.

## Clock evolution with a prescribed source

Keep the R208 fixed endpoints and ideal elapsed intervals. The observable is the phase of the positive-frequency amplitude divided by the vacuum frequency. The difference reported below is the mean age of the first harmonic minus that of the second. All numbers are in simulation time at γ=.032.

* Over one leg, the difference is +6.509×10⁻¹⁵. The predicted value from the γ⁴ coefficient is +6.510×10⁻¹⁵. The order measured by halving γ is 3.99977.
* For half the round-trip interval the corresponding values are +8.018×10⁻¹⁵ and +8.018×10⁻¹⁵ with order 4.00001.
* For comparison, R208 found a one-way range of 3.06×10⁻⁷ across individual clocks and an average field correction near −8.52×10⁻⁵. The group difference is several orders below both scales. These tiny differences are computed using a cancellation identity. They are not precision readings from the original microscopic solver.

For the one-way interval the coefficient of γ⁴ from the return through other transverse eigenvectors is +6.2541×10⁻⁹, and propagation inside the starting eigenvector contributes −.0456×10⁻⁹. The explicit change of the local response cancels in the group difference at this order. The phase of the averaged amplitude and the mean of individual phases agree through the calculated order because the first projected correction is imaginary. Their finite-γ values differ by less than 2×10⁻²² at .032. Both use the same vacuum calibration.

## Numerical failure and resolution

The initial direct solver passed the common-rate test but failed to resolve the small residual. Its one-way group difference at γ=.032 had the wrong sign. At .064 the relative error against the perturbative prediction exceeded 86%. The first-order integration error after scaling was larger than the effect at .032. Results remain in naive.json. We then used eight time substeps and evolved the remainder after subtracting the exact common first-order term. precision.md gives the equation. The direct refined solver and the remainder solver now agree with the full-field prediction to within .1% at both couplings for both intervals. The common-only one-way control remained below the predeclared 10⁻¹⁴ resolution threshold at both couplings. Its relative error against the small γ⁴ term reached 7.58% at .064.

The two finest radial meshes changed the predicted one-way coefficient by .177% and the two-way coefficient by .009%. A zero field gave an exact null. Constant uniform bias produced finite-time differences from the vacuum initialization, including a one-way difference of +2.02×10⁻¹² at .032. A separate static test distinguishes this from a persistent frequency difference.

## Frozen normal-mode test

With a constant uniform bias the spatial operator scales by a common factor. The ratio of normal-mode frequencies is exactly unchanged. Switching to that operator from a vacuum predecessor can still shift a phase reading over a finite interval. For nonuniform profiles frozen at times 40 and 80, we computed the static lowest eigenvalues separately for every translate using 55-digit decimal arithmetic. A second calculation solves the bordered linear perturbation system in static.md.

At t=40 the γ⁴ coefficient of the difference in fractional frequency changes is 1.82230×10⁻¹⁰. About 96% comes from mixing with other eigenvectors. The split at γ=.032 is 1.911×10⁻¹⁶. At t=80 it is 2.068×10⁻¹⁷. The independent eigenvalue and perturbative results agree within .003% at γ=.032 and .064. The high-precision calculation resolves these differences for the specified profile. It does not establish that the frozen profile is a static solution or that physical clocks can measure this precision.

Run `sh replay.sh` here to verify the records and all comparisons. Reacquire in a separate copy using `sh run.sh` and `sh refine.sh` with Clang and C++17. The R208 profile and comparison data are included.
