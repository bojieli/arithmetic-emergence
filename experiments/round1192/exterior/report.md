# R1192 · Sharp exterior energy speed at fixed exchange rate

For the [R1188 principal lattice](../../round1188/front/report.md) on the infinite line, **the smallest asymptotic exterior energy speed is exactly the supremum of the absolute group velocities**. For every speed strictly above it, the energy beyond that cone decays exponentially for compact initial data. Every smaller speed admits real compact initial data carrying a positive fraction of energy beyond the cone at arbitrarily late times. The claim at the infimum concerns the speed, with no exponential estimate asserted on the boundary.

The result extends to the homogeneous cubic versions in [R1190](../../round1190/diagonal/protocol.md) and [R1191](../../round1191/oblique/protocol.md) by taking the supremum of group velocity norms. It allows band crossings, repeated frequencies and the zero acoustic frequency. A global optimization of the dispersion remains a separate requirement for quoting numerical speed bounds.

## The energy variables

Use lattice time τ and spatial index j in ℤᵈ with fixed r=Ωh>0. For each internal singular mode write c=√B>0 and bᵢ=sᵢ√μ. Let Δᵢ denote the unscaled forward difference. The variables

    p=(u′,y₁′,…,y_d′),    z=(c Δᵢu, r yᵢ+bᵢΔᵢu)ᵢ = L(u,y)
    W=(p,z),               Eⱼ=|Wⱼ|²/2

give exactly the cell energy, with bonds assigned to their starting cells. Then p′=−L* z and z′=L p. For the Fourier transform with kernel exp(−ik·j), Δᵢ becomes exp(ikᵢ)−1 and

    i Ŵ′ = H(k) Ŵ,       H = i [ 0  −L* ]
                                  [ L   0  ].

Continue the adjoint entries as Laurent polynomials using exp(−ikᵢ)−1. The matrix H is Hermitian for real k and entire in complex k. Its real eigenvalues are the signed singular values of L plus any extra zeros. The additional static modes in the enlarged energy space cause no difficulty for the upper bound. Every nonzero frequency eigenvector is physical, since z lies in the range of L. The spatially uniform zero of the displacement energy is harmless. The argument also applies to direct sums and decoupled oscillators.

## Speed including degeneracies

For a unit direction n let Pλ denote the spectral projector onto the whole eigenspace of H(k) at λ. Put

    V(n) = max over k, λ, unit v in ran Pλ of  v* (∂ₙH(k)) v,
    V = max over |n|=1 of V(n).

These maxima exist by compactness of the real torus, unit vectors and the eigenvector constraint. Include both signs of the frequencies. V(n) is the supremum of n·∇λ on regular real bands, and V is the supremum of |∇λ| there. Here regular means locally constant multiplicities, including permanent degeneracies. To see this, the number of distinct eigenvalues equals the rank of the moment matrix with entries tr H^(i+j) for i,j from zero through the matrix size minus one, by Vandermonde factorization. A minor of maximum rank is real analytic and nonzero somewhere. Where this minor is nonzero, all separated eigenvalue clusters have locally constant multiplicities. The cluster projectors are smooth by a resolvent integral on a small enclosing circle, hence the corresponding eigenvalues are smooth by averaging the trace on the cluster. Differentiating the eigenvalue equation gives Pλ ∂ₙH Pλ=(∂ₙλ)Pλ there.

For the converse, let S be the supremum of the regular directional slopes. Each ordered eigenvalue obeys λⱼ(k+tn)−λⱼ(k)≤St for t≥0. Indeed first shift k arbitrarily little so the chosen minor is nonzero at the starting point. Along this line it has only finitely many zeros on a compact segment. Integrate on the intervening regular intervals and pass to the original segment by continuity. At a crossing the right slopes of the cluster are the ordered eigenvalues of Pλ ∂ₙH Pλ restricted to its range. For a direct proof, take an orthonormal eigenbasis of the nearby cluster at t>0. Eigenvalue shifts are O(t) by the Hermitian min-max principle. Along any sequence tending to zero, extract limits of the basis and difference quotients. Project the eigenvalue equations back to the original eigenspace and divide by t. The limiting basis diagonalizes the compressed derivative with exactly these ordered quotients. All are bounded by S. This also handles a conical degeneracy where no single gradient at the point exists.

## Exponential estimate by complex shift

For η>0 let α(η,n) be the maximum imaginary part among the eigenvalues of H(k+iηn) over real k. Then

    α(η,n) ≤ η [V(n)+o(1)]     as η decreases to zero.

The error can be taken uniform in n. For any normalized right eigenvector v of the shifted matrix with eigenvalue ζ,

    Im ζ / η = v* ∂ₙH(k) v + O(η),

by the uniform Taylor expansion and Hermiticity at real k. Any sequence of such eigenpairs as η tends to zero has a subsequence limiting to a real-torus eigenpair, possibly inside a multiple eigenspace. The displayed maximum bounds the limit. V(n) is continuous since it is a supremum of linear forms of uniformly bounded norm. No complex band labeling, eigenvector condition number or gap estimate is needed.

The matrix exponential also needs a uniform bound. Unitarily triangularize the shifted H at each k. In the triangular form the strictly upper entries equal those of the matrix minus its adjoint, so the strictly upper part has norm at most Cη in fixed dimension m. Iterating Duhamel around the diagonal terminates after m−1 such factors, even with interleaved diagonal exponentials. Thus

    ‖exp(−iτH(k+iηn))‖ ≤ exp(τα(η,n)) Σ_{ℓ=0}^{m−1} (Cητ)^ℓ/ℓ!.

For any ε>0 choose η small and absorb the polynomial into a constant times exp(εητ/2). The bound becomes Cε exp(ητ[V(n)+ε]). Equivalently conjugate the finite-range evolution by exp(ηn·j). The shifted generator is bounded on unweighted ℓ² and has precisely this symbol. Equality of the weighted and conjugated evolutions for compact data follows term by term in the convergent exponential series at each cell. Plancherel now gives, for data initially in n·j≤R,

    Σ_{n·j ≥ R+(V(n)+2ε)τ+ℓ} Eⱼ(τ) ≤ Cε² exp(−2η[ετ+ℓ]) Σⱼ Eⱼ(0),   ℓ≥0.

The same proof extends to half-space initial data by truncation. For radial speed the following version avoids any restriction on the shape or size of initial support A. Apply the pointwise Fourier shift to the evolution kernel Kⱼ(τ) with n=j/|j|. This gives

    ‖Kⱼ(τ)‖ ≤ Cε exp(−η[|j|−(V+ε)τ]).

One can also obtain this by applying the weighted norm bound to unit impulses in each component. At |j|≥(V+2ε)τ+ℓ the exponent is bounded above by −η[δ|j|+ετ/2+ℓ/2] for δ=ε/(2(V+2ε)). Summing the decaying kernel and applying the convolution inequality ℓ¹*ℓ²→ℓ² yields

    Σ_{dist(j,A) ≥ (V+2ε)τ+ℓ} Eⱼ(τ) ≤ C′ε exp(−η[ετ+ℓ]) Σⱼ Eⱼ(0).

In physical units at fixed t>0 and h tending to zero, τ=t/h and distances scale by h. This gives exponentially small leakage beyond any strictly larger speed in the homogeneous principal problem. Initial tails can be treated by splitting W into interior and exterior data and using norm conservation on the latter.

## Why no smaller speed works

Fix 0≤v<V and choose a regular patch with a signed frequency λ and direction n satisfying n·∇λ>v+δ for some δ>0. Shrink it to avoid λ=0. Use a smooth nonzero Fourier amplitude F compactly supported there in the eigenbundle, obtained by projecting a constant vector and multiplying by a bump. It is compatible with displacement data since the initial Fourier displacement equals i p̂/λ on the patch. The evolution has transform exp(−iτλ)F. With Xₙ multiplication by n·j and w the central value of n·∇λ,

    ‖(Xₙ−τw)W(τ)‖₂ ≤ ‖∂ₙF‖₂ + τ sup_patch |∂ₙλ−w| ‖F‖₂.

Shrink the patch so the supremum is less than (w−v)/8. For every fixed R the norm fraction in n·j≤R+vτ is then eventually below 1/4. By truncating the initial physical displacement and velocity in space one changes the energy norm by arbitrarily little, uniformly in τ by unitarity and boundedness of L. Choose R enclosing the resulting compact support, including its forward bonds. Real data may be obtained before truncation by adding the complex conjugate packet, using a patch disjoint from its reflection. The reflected band has the same projected velocity. Equivalently apply the same moment estimate to both disjoint Fourier supports. Thus the exterior retains a positive fraction for all sufficiently large τ. This proves radial sharpness and the same argument proves directional sharpness when V(n)>0.

## Interpretation for R1188

In one dimension use d=2sin(k/2) for 0≤k≤π. For a=s²μ>0 the acoustic branch has speed at most c with limiting slope c at the origin. The exact exterior speed is the larger of c and the greatest upper-branch speed over all μ and k. For a=0 the bands are simply c|d| and r, with a possible crossing. The preceding argument avoids any differentiation of an ordered band at its corner. Consequently the [R1188 rate criterion](../../round1188/front/report.md) is also a sharp exterior energy criterion. The reported threshold near .37828 for that example uses numerical optimization. The proof does not certify its decimal digits.

There is no exact support cone at nonzero lattice spacing. In the neutral scalar block an initial velocity impulse has velocity cos(τc√(Δ*Δ)) applied to that impulse, where Δ*Δ denotes the positive lattice Laplacian. At a site N steps away on an axis the first nonzero Taylor term is (cτ)^(2N)/(2N)!, from the unique shortest path. Thus arbitrarily remote sites can have nonzero velocity at arbitrarily short positive times. The estimate concerns exponential energy leakage above a speed in the translation-invariant principal system at fixed r. It does not justify dropping an unbounded affine-profile site potential for all times, nonlinear propagation, variable coefficients, simultaneous changes of r, or an exact relativistic causal law.
