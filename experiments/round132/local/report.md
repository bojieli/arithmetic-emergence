# A stationary stress detector can read the product with a known spatial reference

**Three time samples of local energy and flux at one known position recovered all 75 expected labels on the primary grid.** The reference was a prepared neutral wave. Removing knowledge of its spatial origin reduced accuracy on a separate grid to 312 of 1,500 correlated views. The receiver still requires a measured stress tensor, timing, orientation and sufficient precision.

## From a spatial harmonic to local time samples

Use the [R131 smooth limiting multiplet](../../round131/hidden/report.md), with slow coordinate X on a 2π ring and internal coordinates x,y,W,z modulo five. The initialization is at rest. The first input a writes .1 cos(δz) on x=a,y=0, and b writes .1 cos[δ(z+W)] across y=b. Here δ=2π/5. The neutral reference is μ cos(δW+X). It evolves freely with both writes. The derivative test adds no new field or force.

For a one-dimensional spatial profile, energy density E, energy flux F and longitudinal pressure P obey the continuum equations

    E_t = −F_X,     F_t = −c² P_X.

Hence (−E_tt−i F_t)/c² = −P_XX + i P_X. If P is a constant plus A cos(X−φ), this combination is A exp[i(φ−X)]. At known location X₀, define

    Z = exp(iX₀) [−(E₊−2E₀+E₋)/h² − i(F₊−F₋)/(2h)] / c².

The three times are .8−h, .8, .8+h, with h=.0125 or .05. The speed is fixed by the limiting action in R131. If |Z| exceeds the detection threshold, return three times the nearest fifth-turn of arg(Z²) modulo five. The predicted answer is qab, where q controls the twist. A constant real sign cancels under doubling.

A pressure reading at X=0 alone cannot distinguish opposite phases. The flux derivative supplies a second component. Higher harmonics, time differencing and finite grid spacing all affect the estimate. Conservation in the continuum motivates this approximation. It is not an exact Fourier projection on the grid.

## Detection and false activations

The [primary protocol](point.md) tested two marker amplitudes and two thresholds. In each of the following comparisons the two sampling intervals produced identical decision counts.

* On a 20-point ring with μ=.05 and threshold 10⁻¹⁰, the detector at X=0 recovered all 25 ordinary products, all 25 reversed-twist labels and all 25 zero-twist checks. None of 58 omission and zero-interaction controls activated. The q=1 replication on 40 points passed 25/25 with all 36 controls silent.
* Lowering the threshold to 10⁻¹² kept every active label but admitted 33/58 false detections on the 20-point ring and 11/36 on the 40-point ring. Every missing-write case with γ=.001 activated. The interaction-off controls remained silent.
* With μ=.005 and threshold 10⁻¹² all active labels and all controls passed on both grids. At 10⁻¹⁰ only 45/75 active tests on the primary grid and 15/25 on the refinement were readable. The failures were blanks.

The unwanted response is present even with the marker alone. In that case translation of X by δ is compensated by an internal W shift. This allows spatial harmonics divisible by five, even as it forbids the first. The local estimator weights a harmonic of order n with derivatives scaling as n² and n. In the marker-only run with μ=.05, h=.05 and 40 grid points, the estimated magnitude was 8.979 × 10⁻¹². The two fifth harmonics contributed 8.975 × 10⁻¹² together, with complex residual 4.33 × 10⁻¹⁵ or less. This diagnostic uses the full profile after scoring. The detector itself takes only the energy and flux samples at one position.

## Held-out position and output precision

The [follow-up](hold.md) fixed μ=.05, h=.05 and threshold 10⁻¹⁰ on a new 60-point grid at half the integration step. It used q=1 with all 25 pairs, 11 omissions and 25 interaction-off controls. Every grid site was treated as an alternative stationary sensor. There are 61 trajectories. The 60 views per trajectory share the same field.

With the position factor exp(iX₀), all 1,500 active views and all 2,160 control views passed. Without that factor, only 312 of 1,500 active views returned the intended label. For the prepared reference an unknown origin is a real ambiguity.

For additive errors no larger than η in each of the recorded energy and flux samples, the change in Z is bounded by

    B = η (4/h² + 1/h) / c².

At η=3 × 10⁻¹⁴ this is 4.021 × 10⁻¹¹ or less. The weakest active magnitude exceeded 2.073 × 10⁻¹⁰. The largest control magnitude was below 1.002 × 10⁻¹¹. The threshold therefore still separates them. Adding 2 asin(B/|Z|) to each measured doubled-angle residual gave a worst case below .466 radians, inside the π/5 rounding margin. This bound applies to errors in the output samples only. It does not cover perturbations of the trajectory or the reference phase.

## What counts as local?

The readout uses a time record at one spatial coordinate. The stress values themselves include internal averages and spatial derivatives. In the simulation the energy and flux densities use neighboring scalar values to form those derivatives. The calculation does not show that a pointwise measurement of the scalar amplitude alone, or an observer without a reference wave, would suffice. No gravitational evolution is included.

Run `sh replay.sh` for archived data or `sh replay.sh --fresh` for a C++17 and Python 3 rebuild. Primary binary samples store K,G,V,F per site in the order of point_acquire.py at .75, .7875, .8, .8125, .85. The holdout uses the three times .75, .8 and .85. Arrays are little-endian binary64. alias.py isolates the fifth-harmonic control after acquisition. All recorded checksums passed.
