# Is the conserved probe centroid accelerated by the generated scalar field?

R121 found exact harmonic charge conservation in the affine edge law. This gives a natural signed centroid distinct from the intensity centroid used in R119. Use the unforced R121 affine law with γ=.001, the same upper harmonic-1 source, injection at tick 320, and a resting harmonic-2 probe at W = +40, width 5 and amplitude .01. No difference of trajectories enters the primary signal. Run additional positive and negative positions ±32, ±40, ±48. Keep x,y joint inversion only and use N800 by default.

## Exact discrete test

For the harmonic-2 amplitude a, compute the R121 signed charge on each site at half times and the first W moment divided by its global charge Q. Use nearest periodic displacement from the launch point. Compute the independent W flux over positive oriented W edges of lengths one and five, weighted by the end-minus-start W coordinate difference, divided by Q. Call this velocity V at integer times. Require the difference of consecutive centroid readings divided by .2 to agree with V within 10⁻¹⁰ absolute. Use the wrapped coordinate difference across the distant cut, comparing to the ordinary directional length separately. Require Q drift below 10⁻⁹ relative. Record signed-charge cancellation and probe-free harmonic leakage. No velocity is defined in a probe-free record.

The central position X at integer times is the average of neighboring half-time centroids. Measure ΔX at t = 8 and ΔV/8 from injection to t = 8. Also report acceleration per time step and compare the entire velocity trace. This is finite-time evolution following intentional injection into an existing field. A nonzero mean acceleration need not mean constant local acceleration.

## No-fit expectation

Use J₀ from R111 and the R119 launch. Write η = −sign(d) γ J₀/(4π c² d²). A slowly moving point-particle lapse model predicts acceleration c²η. A finite free Gaussian initialized with the carrier's previous slice has a transient response. Use the R122 definitions H and V of the free Fourier solution and its derivative under a linear spatial gradient. With Kₚ = −s² H + c² ∂ωH/ω and f = exp(−s²p²/2), the continuum conserved-current velocity per η is

2c² ∫ p⁴ f² Im[H* (Kₚ−V)] dp / (3m ∫ p² f² dp).

The corresponding first moment per η is −∫ p⁴ f² Im[V* ∂ₜKₚ + Kₚ* ∂ₜV] dp / (3m ∫ p² f² dp). The two terms of the velocity include the perturbation of the wave and the explicit variation of the current weight. In forecast.py the numerical time derivative of the first moment agrees with the velocity within 10⁻⁵ relative at t = 8 for the four widths. For width 5 the velocity prediction at t = 8 is 7.136η and position prediction 27.62η. These yield 88.46% of the point-particle mean acceleration.

Expect sign towards the source, endpoint velocity change and displacement within 20% of the finite-width estimate, and relative L² error below 20% for the velocity trace at distance 40. Predict the same signs and d² times the mean acceleration within 20% of the d40 value at the other distances. Expect agreement of the opposite-position magnitudes within 1%.

## Controls

At distance 40 include a source-off trajectory, zero-coupling run and post-preparation projection to only charged source data. Expect <5% of the primary absolute velocity change. Expect the neutral-only source projection to retain >90% of the primary shift. Under γ reversal and under source sign reversal, expect the full signal to agree within 5%. Halve the source or probe amplitude and expect one quarter and unchanged velocity respectively within 10% relative to those targets. Repeat at N1000, expecting agreement within 1%. Explore widths 3, 7.5 and 10 against their own predictions. Keep the guard at absolute residual one.

As a direct universality challenge, also test a harmonic-2 upper-band probe at the same distance and width. R107's negative band curvature predicts an opposite acceleration under the same lapse gradient. Require a sign reversal if the wave packet follows that reasoning. Check the upper source-free and neutral-only cases. Report the probe charge signs. These are different carriers, and a violation cannot be removed by relabeling the centroid after inspecting the result.
