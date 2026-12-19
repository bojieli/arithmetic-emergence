# Finite launch with the same nonlinear rule used for clock tests

Take H=Σ exp(2 tanh qᵢ)pᵢ²/2+q·Lq/2 with the three-node operator. The launch q(0)=±ε(e₀−e₁), p(0)=0 is at the origin. Read at t=1. We give a conservative infinite-volume bound at ε=2×10⁻⁶; the same proof holds on a periodic grid of side ≥80 divisible by five. No perturbative smallness assumption is needed beyond the stated initial amplitude.

L is nonnegative by the sum of squares identity for each unitary, including irregular counter increments. Its norm is bounded by the absolute row sum 13.44. Energy conservation gives ||q̇||₂≤exp(||q||∞)√26.88 ε. Up to the first time ||q||∞ reaches .001, ||q̇||₂≤5.2ε and hence ||q||₂≤7ε on [0,1]. This excludes any first exit. The same bounds apply to the linear solution.

Write the displacement equation as q̈+Lq=F(q,v) where v=q̇ and products are pointwise.

    F = sech²(q)v² − [exp(2 tanh q)−1]Lq.

Then ||F||₂≤1400 ε² using |exp(2 tanh x)−1|≤2.01|x|. The wave propagators for an applied force have operator norms ≤t and ≤1 on position and velocity. Thus distances to the corresponding linear solutions Q,V are ≤700ε² and ≤1400ε². Subtract the quadratic term F₂(Q,V)=V²−2Q LQ, identical for the two opposite launches. The remaining force is bounded by

    [49·5.2² ε + 10.4·1400 + 3·7³·13.44 + 2·14·700·13.44] ε³ < 300000 ε³.

Here |sech² x−1|≤x² and |exp(2 tanh x)−1−2x|≤3x² in the stated region. The quadratic differences use the 2-norm bounds and ||w||∞≤||w||₂. Integrating once more, the paired difference divided by 2ε differs from the unit linear response by at most 150000 ε² = 6×10⁻⁷. A per-label absolute error ≤5×10⁻¹² on each raw reading adds at most 2.5×10⁻⁶. Together these are below 3.1×10⁻⁶ plus rounding at the bound. The threshold 3.75×10⁻⁶ separates the target from the ≥7.5719×10⁻⁶ alternative bound. The calibration and preparation assumptions in report.md still apply. This is an analytical small-signal certificate, not evidence that hardware attains the precision.

Numerical cross-check on cloudml. Use target and close competitor 01324, paired signs ε=.01,.001,.000002; compare at t=1 on sides 20 and 35 with 64 and 128 RK4 steps. These smaller boxes are a sensitivity test, outside the certified size. No assertion of floating-point interval validation.

## Why the target cancels exactly at both nearby detectors

The target graph has an additional symmetry. For d=+1 or −1 the map (x,y,w,z)↦(dy,dx,w,1+xy−z) is an involution. It exchanges X with Y^d and Y with X^d, leaving W fixed. The stiffness uses each axis and its inverse with equal weights, and the kinetic term is identical at every site. Thus this map is a symmetry of the full nonlinear law. It swaps labels zero and one at the origin, mapping one signed launch to the other. At (d,1,0) it sends k to 1+d−k. The signed difference of the two records is therefore exactly antisymmetric there by uniqueness of evolution, at any amplitude and time where solutions exist. It is the gap from alternatives that requires a small amplitude bound.

All 24 nonlinear numerical checks classified correctly. At side 35 with 128 time steps the target residual was below 3×10⁻¹⁸, and the competitor had residual 7.5718×10⁻⁶ or greater. pairscore.txt columns are side, steps, amplitude, rule, symmetry residual and maximum absolute difference from the infinite-volume linear approximation computed via the periodic Fourier solver. These are replicated settings of the same two rules. Run bash nonlinear.sh after verify.sh.
