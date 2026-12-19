# Point information and the response of an extended patch can disagree

At the same site, the neutral signal and all four charged quadratures nearly coincide for two prepared backgrounds. Yet the average interaction over a 5×5 patch differs by 1.42×10⁻⁶ to 5.32×10⁻⁶ across the six pairs tested. The point interaction itself agrees to within 3.66×10⁻¹⁷. This is a distinction between local and spatially averaged information.

## Receiver and comparison scales

As in R236, both probe cosines are launched with a common amplitude on every fifth X and Y site, uniformly in W. The undriven neutral field now uses products of even cosines along X, Y and W. Y reflection followed by complex conjugation preserves the probe evolution. At the origin the imaginary returns therefore vanish exactly. The largest measured magnitude was 1.34×10⁻¹⁸. In addition to both real cosine projections, the receiver records the pointwise neutral mean from the previous launch slice through the final observation.

We use 10⁻¹² absolute precision for each neutral reading and √(8/5)×10⁻⁸ for each of the normalized sum and difference of charged projections. These are assumed error scales for separately resolved channels in the infinitesimal-probe description. The test does not establish that such simultaneous precision is physically available. All comparisons below use Euclidean distances after division by the corresponding scales.

## Constructed pairs

The displacement and scaled increment coefficients obey a joint ℓ¹ limit of .003. Each opposite pair was selected from poorly observed directions of the full local Jacobian and then tested in separate nonlinear neutral trajectories. None required the permitted amplitude reductions.

* With zero initial increment, the weighted patch response P differs by 1.423, 3.978 and 4.301 in units of 10⁻⁶ at resolutions d=1,2,3. Joint distances are .00202, .01756 and .01304.
* With unknown initial increment, P differs by 3.971, 4.909 and 5.324 in the same units. Distances are .000962, .003815 and .001777.

Thus no single local estimator can be accurate to substantially less than half each split on both members of a pair when the measurements are allowed to coincide within the specified tolerance. These examples were selected to expose a weakness. Their prevalence under random initial conditions is unknown.

## What remains locally available

For the free neutral equation, the point interaction can be estimated by replacing its spatial Laplacian with the measured second time difference,

    Sₜ = nₜ − [fₜ nₜ − (nₜ₊₁−2nₜ+nₜ₋₁)/h²]/C.

The nonlinear force introduces an omitted correction. On these paired trajectories the measured interaction differences at the origin and this estimate agree in absolute value within 4×10⁻¹⁹. This comparison uses the simulated values before instrument noise. It does not validate the accuracy of numerical second differences on noisy measurements. Spatially separated sensors could sample the patch directly. A separate experiment, R242, asks whether a charged phase clock distinguishes these fields.

Run `sh replay.sh` for the archived checks. With NumPy 2 and `FINITE=1`, the replay also repeats the design and nonlinear propagation. Numerical details of the selected near-null directions may vary with the linear algebra implementation.
