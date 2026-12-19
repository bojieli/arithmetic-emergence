# An isotropic clock from a constrained pair

This is an explicitly modified wave law. Tie two internal labels z₁,z₂ to the same base site. Shift both by x on a Y step. A wave proportional to $\exp(2\pi i j(z_1-z_2)/p)$ acquires opposite phases on the two factors. All base hops then have exactly the ordinary three-dimensional action. The arithmetic action remains detectable with one constituent, but a common rectangle gives the relative phase zero.

Without another interaction every such mode is massless. We add a positive squared difference in one label alone, with stiffness $1/h^4$, alongside ordinary hopping stiffness $1/h^2$. The relative step can be represented by a unit-area commutator acting on one constituent. Using that as an independent term and choosing its energy coefficient are new assumptions. The extra power of h expresses the area step in the chosen length units. In the relative sector the whole modification is mathematically equivalent to giving a scalar wave an extra compact coordinate. Binding is imposed as an exact constraint. The independent finite-binding experiment in pair uses different dynamics.

Keep $p h^2=12$. The second-order normal mode satisfies
$$
\omega^2=m_j^2+4h^{-2}\sum_i\sin^2(k_i h/2),\qquad m_j=2h^{-2}|\sin(\pi j/p)|.
$$
The mass tends to $2\pi |j|/12$ for a fixed harmonic. Given a prescribed velocity vector v, require $k_i=\arcsin(h\omega v_i)/h$ on the low branch. Solve the resulting concave equation for $\omega^2$ up to its maximum. A negative maximum excludes this branch. A finite difference check of the group velocities uses step 0.00001. We compare $(\omega-\mathbf k\cdot\mathbf v)/m_j$ with $\sqrt{1-|v|^2}$.

At speed 0.8 and h = 1, only 20 of 192 cases admit this low branch. At h = 1/8 all six harmonics in 32 directions pass the kinematic threshold, with maximum absolute clock error 0.01540. At h = 1/128 the maximum is 0.00004763. The numerical count includes all three axes, two diagonals and 27 seeded directions. The direct stencil check on 400 random plane waves tests the phase cancellation and extra mass term. In the limit the result for any fixed velocity below one follows directly by taking h to zero in the dispersion relation. This calculation treats free mode phases. It supplies neither a localized body nor a proof that the added coupling follows from the original algebra.
