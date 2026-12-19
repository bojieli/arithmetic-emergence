# A conditional dimension test from binding at arbitrarily small action

Choose the static energy of the [four-dimensional study](../dimension/report.md), replacing φ⁴/4 by φ⁶/6. Ask for two properties in an infinite integer dimension. First require finite exterior gradient energy with strictly positive limiting flux for an isolated object. Second require a negative constrained minimum at **every sufficiently small positive wave action**. Together they select d=3 for this energy. Requiring binding at one arbitrary action is insufficient. Nothing in the graph forces us to impose the stronger criterion.

## Reason

A nonzero limiting flux forces an exterior energy bounded below by a constant times the integral of r^(1−d), by Cauchy's inequality on spheres. Thus d>2. The [independent threshold proof](../variational/report.md) excludes arbitrarily weak negative minima at d≥4 for p=5, where p is the power in the field equation.

In d=3 put M=∫|ψ|². Fix smooth compact shapes of unit wave mass with nonzero positive overlap. Scale ψ=√M R^(−3/2) f(x/R), φ=a M R⁻¹ g(x/R). Then

    E = A M/R² + (B a² − C a) M²/R + D a⁶ M⁶/R³,

with positive constants. Choose a small enough for the middle term to be negative, and then take R large. This proves negative energy for every M>0. The bound ∫φ|ψ|² ≤ const ‖∇φ‖₂ M^(3/4) ‖∇ψ‖₂^(1/2) controls minimizing sequences. Rearranging both fields to radial decreasing functions lowers the energy. Bounded radial H¹ sequences of ψ converge strongly along a subsequence in L^(12/5) by local compactness and radial tail decay. The fields converge weakly in L⁶. Thus the interaction converges. A weak limit with missing mass and negative energy could be improved by increasing ψ alone, an impossibility. A minimizer exists.

For the positive radial minimizer let F=−r²φ′. The field equation gives F′=r²(ψ²−φ⁵). Monotonicity gives 0≤F≤M/(4π), hence φ≤M/(4πr) and the exterior sink is integrable. If F tends to zero, K(r)=sup_{s≥r}F(s) satisfies K(r) ≤ K(r)⁵/(2r²) by integrating the sink using φ(s)≤K(r)/s. This forces a vanishing exterior and hence a trivial solution by the equations. The flux is strictly positive. A quartic field has a cubic sink and the same argument fails. In fact a nonzero limiting flux would imply a divergent logarithmic sink.

## Numerical check of the weak branch

Write N=M/(4π), x=Nr and (ψ,φ)=N²(a(x),b(x)). Then ∫x²a²dx=1 and

    −Δa−ba=μa,     −Δb+N⁶ b⁵=a².

The radius grows as 1/N and energy scales as 4πN³ times the scaled energy. The fractional flux loss is N⁶∫x²b⁵dx. At log step .01 and outer log coordinate 30 the measured losses at N=1/4,1/8,1/16 were 2.922×10⁻⁶, 4.565×10⁻⁸, 7.133×10⁻¹⁰. Ratios approach 64. The scaled rms radius at 1/16 was 9.27027 and the scaled energy −.02712862, close to the zero-coefficient reference. The zero entry in the solver represents the rescaled limit with unit radial mass.

With the quartic term at N=1 the apparent flux fraction fell from .268 through .202 to .138 as the outer log coordinate increased from 9 through 15 to 30. The inner energy barely changed. A first stopping test using global absolute field increments lost the required flux balance in that tail. The final solver requires relative convergence at every radius. All 45 runs satisfy the flux balance within 10⁻⁸. This is a summed-equation check. The boundary assumes a harmonic exterior beyond the finite domain.

This is a stationary continuum calculation. It assumes time averaging, quadratic dispersion and slow spatial variation. It does not test time evolution, universal clocks or why matter would need to bind at arbitrarily small wave action. The interaction and preparation are chosen. A finite cube with discrete total action could invalidate the criterion.

Run sh replay.sh. The radial solver is generated from ../dimension/solve.py by create.py. The analytic tests and the two grids share the same numerical method.
