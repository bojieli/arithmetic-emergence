# Two separate tests of a common free wave law

A matched approximation reduced both the divergence of the radiation source and the relative error in its two outgoing polarizations. In the 24 new moving cases the ratios of medians from n=16 to 32 were 66.70 and 66.52. The leading correction to wave speed had to be removed to see this convergence in fixed units. The price is loss of exact free source conservation. This is a numerical construction with explicit continuum-inspired interactions, not a derivation of gravity.

## Construction

Use the four-tick inverse propagator F=2(cos(Hp₀)−z)/H² for the scalar and the trace-reversed gauge-fixed site tensor propagator with the same denominator. H=.8/n, h=.2/n. κ=.20890894205034952, B=1+κ, k=κ/n². The spatial symbol λ and z(λ) are given in round316/stencil/report.md. The scalar is the neutral counter average. The dispersion law and only the dispersion law is inherited from the earlier stress construction. The new site tensor has no staggered metric. All tensor indices are in the same acoustic coordinates.

Write a=H²p₀², b=H²|cₙp|² with cₙ the acoustic speed. In the code the spatial argument is expressed in units of the limiting speed. Let Q=|cₙp|²−p₀². For smooth momenta the sixth-order spatial stencil gives

    F = Q [1 − (a+b)/12 + (a²+ab+b²)/360] + O(n⁻⁶).

This is a polynomial expansion, not division near a pole. For fourth order drop the quadratic term with remainder O(n⁻⁴). To approximate the bracket's square root use

    Z = 1 − (a+b)/24 + (a²+ab+b²)/720 − (a+b)²/1152.

Again drop both quadratic terms at fourth order. In a and b replace each phase square by u(1+u/12), u=4sin²(phase/2). In vertex derivatives use sin(phase) times [1+u/6+u²/30] divided by step, dropping the last term at fourth order. These are finite translation polynomials. The interaction has temporal reach beyond one sample, and the calculation is perturbative. A causal nonlinear time update has not been established.

Use these derivatives in the continuum stress, its direct metric variation and the cubic gravitational action (round304/ward). Multiply each scalar and tensor leg by its own Z. Each internal line then contributes Z²/F, approximating the continuum inverse away from singularities. The outgoing tensor and all four incident or outgoing scalar legs carry external factors √(Hp₀/sin(Hp₀)), converting the pole residues to those for the same free frequency. This removes the smooth external Z factors to the target order. A common spatial speed ratio s=cₙ/c∞ multiplies every on-shell momentum in acoustic units, so the tree amplitude is homogeneous of degree two and scales by s². Off shell or at a resonance there is no uniform relative error estimate from this expansion.

## Instability and its repair

The nominal fifth-link strength J=B−k gives cₙ²/c∞²=(J+k/25)/B. Changing J to B−k/25 repairs the slope but reaches λ=14.6 at n=4 by continuity along the neutral diagonal from zero to the checkerboard. The directly multiplied four-step transfer has half trace −1.00001191 there, outside the stable interval. A uniform correction is therefore unsuitable even when smooth scattering looks accurate.

Instead use the coefficients of the corrected slope and, in each fifth-link contribution, set

    Jᵢ = B−k + δ[1−(1−vᵢ⁴)³],    vᵢ=cos²(5pᵢ/2),    δ=24k/25.

Here pᵢ is the dimensionless microscopic phase. The adjustment differs from δ by sixth degree near zero, affecting λ only from eighth degree. It vanishes at maximal fifth difference. For n≥1 the revised slope coefficients obey a_sp<.081, l<.031, 4a_sp+16l<.82 and 0≤e≤b_sp with the notation of R316. These follow by using A=B and B−κ/25≤J≤B in those coefficient formulas. They imply 0≤tᵢFᵢ≤4[1−vᵢ(1−.82(1−vᵢ)²)] with tᵢ=4(1−vᵢ). The added contribution is at most 12δvᵢ⁴. Since 3δvᵢ³≤vᵢ≤1−.82(1−vᵢ)² and B−k≥1, the sum per axis is at most 4(B−k). The short Laplacian contributes at most 12k. Hence 0≤λ≤12B. The earlier four-step bound applies throughout this interval. The constant free mode still allows drift. This proof concerns the free spectrum only.

## Experiments and limitations

All 68 configurations per resolution were retained. They include 12 emission directions at momentum .01 on the R335 cyclic collision, 32 opposite pairs at .21, and 24 new unequal-energy pairs at .07. Solve energy balance on each grid and in the continuum along the same outgoing recoil path. The smallest observed absolute internal denominator was .00033487, maximum energy mismatch 8.49 × 10⁻¹⁶. The two polarization components use a fixed spatial transverse basis. The divergence score is the norm of the divergence divided by the derivative norm and the sum of five separate source norms. A second score with the physical transfer shows similar convergence. Vector error divides the norm of the difference by the continuum vector norm. Medians refer to fixed deterministic samples.

At n=32 the median sixth-order capped divergence scores were 1.179 × 10⁻¹⁰, 1.843 × 10⁻¹³ and 4.371 × 10⁻¹³ in that order. Vector errors were 2.872 × 10⁻⁹, 1.545 × 10⁻¹² and 5.165 × 10⁻¹². With the original slope, in fixed units all three vector errors remained near .000162. Dividing by the independently predicted s² restored approximately 64-fold convergence. Omitting filters, filtering only matter, or retaining ordinary centered derivatives generally gave roughly fourfold conservation improvement on refinement. The new sixth-order linear current already has relative divergence 5.79 × 10⁻⁸ on one coarse pair and .000197 at quadruple momentum. The previous exactly conserved free current and the new accurate nonlinear expansion are distinct models. Combining their strengths remains an open task.

## Audit trail

Run sh round340/match/replay.sh in the extracted archive. original.py and raw.txt retain the first protocol, whose cyclic continuum reference used a different recoil direction. Ignore the cyclic amplitude column in initial.txt. stale.py and stale.txt preserve a failed first speed comparison in which the spatial coefficient cache was reused after changing J. Neither error affects the corrected match.py data. validate.py reruns 72 comparison points in a different order and checks 6,000 spatial and transfer symbols by separate formulas. Reordering changed none of the selected results. The largest independent numerical difference was 7.11 × 10⁻¹⁵.

In speed.txt columns are accuracy order, n, family, case, speed rule (0 original, 1 uncapped, 2 capped), energy error, denominator gap, free source divergence, total divergence, physical divergence, two projected components, vector error, continuum divergence, speed-calibrated vector error, s² and two reference components. scores.txt reports medians at n=32 for the five errors and the corresponding ratios of medians at n=16 and 32. Protocol hashes record the hypotheses without an independent timestamp. The separate R336, R338 and R341 archives address detector ambiguity in a different linear experiment. The observer tests do not assume the proposed gravitational coupling.
