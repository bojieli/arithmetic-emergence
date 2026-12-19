# A dimension criterion for one rotating counter pair with a static mean

Use the unmodified R372 Hamiltonian in the infinite-volume spatial lattice, averaged over five counter labels. One twisted plane is present. The other d−2 axes commute. Assume a vacuum with S tending to zero, a finite-energy static mean, and a single counter pair r,−r with r=1 or 2. Use

    Q = S + √2 Re(u exp(2πirz/5)),   ρ = |u|²,   Y = 1 + S,   f = S + S²/2.

The static comparison concerns the potential energy V minus m²||u||²/2, with m the bottom free frequency in the chosen sector. For a rigid phase rotation at frequency ω the energy above m times the rotational action ω||u||² adds the nonnegative term (ω−m)²||u||²/2. The free minimizing choice is ω=m. Action is a quantity of this restricted comparison. The full discrete counter model permits transfer to other harmonics.

**Claim.** Among integer d≥2, only d=3 passes both of these necessary tests for arbitrarily weak localization of this kind.

1. The neutral field admits a finite-energy weak static response to a nonzero sufficiently small localized carrier in vacuum.
2. At arbitrarily small positive carrier norm squared there are broad weak trials below the separated free energy.

This claim is about a restricted variational problem. The microscopic equations can excite the doubled pair even when absent initially. A negative trial is not a proof of a stationary solution, dynamical stability, formation, or selection of the graph. Below we give the weak static response argument for d≥3 and the nonlinear obstruction for d=2. See review.md for the higher-dimensional bound and three-dimensional trial.

## Exact decomposition

Orthogonality of 0, ±r, ±2r modulo five gives the exact identity

    2V = ||S||²_G + ||u||²_G + ||f+ρ/2||²_M0
         + ||Yu||²_Mr + ||u²||²_M(2r)/8.

Here ||v||²_A denotes 〈v,Av〉. The weights of the signed stencil still give positive semidefinite M by positive.py. In a nonzero sector M_r≥γ_r I with γ_r>0. To see this directly, M for an axial unitary U dominates c |1−U|⁸ by the polynomial certificate. If unit vectors have vanishing M energy, the spectral power mean inequality gives ||(1−U)u||→0 on both twisted axes. The norm of (UV−VU)u would tend to zero. In this sector it is identically |1−exp(2πir/5)|, a contradiction.

## Two extended directions

Suppose S has finite Dirichlet energy, |S|≤s<1, u is nonzero and square summable, and V is stationary against compactly supported neutral variations. Test with δS=χ_R Y, where χ_R=1 inside radius R, decreases linearly in log radius to zero at R² and is zero beyond. Its nearest-neighbor gradient norm squared is O(1/log R) by summing over shells. For bounded v with square summable gradient, ∇(χ_R v)→∇v in norm by the product rule, boundedness and dominated convergence. The same holds for every finite shift. Thus the limit of stationarity can be taken using the signed link forms. The term with u converges in ℓ². Constants drop out of neutral difference forms.

Since δf approaches Y²=1+2f, the result is

    0 = ||S||²_G + 2||f||²_M0 + 〈ρ,M₀ f〉 + ||Yu||²_Mr
      ≥ γ_r(1−s)² ||u||² − ||M₀|| ||u||⁴ / 8.

The inequality completes the square in f and uses Σ|u|⁴≤||u||⁴. The right side is strictly positive for sufficiently small nonzero norm at fixed s. No radial symmetry or point source approximation is required. Finite energy in the displayed comparison with bounded S implies the required gradient condition as well. Indeed f has finite M₀ energy by subtracting ρ/2. Its G energy is finite by the Lipschitz chain rule for the five-step differences of S. The combined symbol controls the nearest-neighbor gradient of f. The inverse f↦S is Lipschitz for |S|≤s. Equivalently one may take finite Dirichlet energy as the vacuum boundary condition.

## Three or more extended directions

Take the completion of compactly supported neutral fields in the gradient norm. The Fourier Cauchy–Schwarz inequality with ∫1/L finite bounds the supremum norm by this norm. The product rule then gives a bounded bilinear product on this space. The map ρ=|u|² from ℓ² to the gradient space is continuous quadratic since ||ρ||₂≤||u||² and the lattice gradient is bounded on ℓ². Hence V is polynomial in S and the real and imaginary parts of u, with continuous derivatives. Its neutral Hessian at the origin is G+M₀, coercive by the symbol estimate in bound.md. In the corresponding equivalent Hilbert norm its map to the dual is the Riesz isomorphism. The implicit function theorem yields a unique small neutral critical point S(u) near zero and ||S(u)||_gradient=O(||u||²). This point is locally minimizing by continuity of the Hessian. Thus small weak trials in that neighborhood can also be relaxed in S without increasing their energy.

## Limitations

The proof uses a decaying mean in a fixed vacuum. It does not cover compensating sources, compact-only domains, order-one backgrounds approaching S=−1, or an added neutral potential. Requiring binding at arbitrarily small norm is stronger than requiring some durable matter. Neither requirement follows from the multiplication loop.

## Matching the normalization in the independent review

For the rigid-rotation trial the required free excess is A₀=〈u,(Ω²−m²)u〉/2. The positive-frequency trial in review.md uses A=〈u,Ω(Ω−m)u〉. The spectral theorem gives A/2≤A₀≤A, and m||u||²≤N≤||Ω|| ||u||². All static interaction terms are identical, so the proof transfers with changed constants. The three-dimensional trial may be normalized to a specified ||u||² instead by a bounded rescaling before choosing b.

For a general zero-counter-mean χ, the d=2 variation also works. Replace ρ by the counter mean of χ². The extra term from the nonneutral part of χ²/2 in F is 〈χ²,M(Yχ)〉/2. Its magnitude is bounded by C||χ||² ||Yχ|| by the finite counter and boundedness of M. Absorb half of γ||Yχ||² by completing the square. The remaining correction is O(||χ||⁴) and cannot cancel the positive quadratic term at sufficiently small nonzero norm. This assumes the neutral component is stationary for that prescribed carrier, not a time-dependent mean. The charged momentum may be nonzero but does not enter this variation.
