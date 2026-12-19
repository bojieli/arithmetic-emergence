# R251. From three stroboscopic displacements to canonical energy

**The proposed normalization is exact in the tuned free model.** The multiplying factor is strictly positive and real analytic on the whole allowed spatial spectrum. At zero eigenvalue the energy is positive semidefinite, with a phase-dependent null direction. Using three strobe samples alone without the normalization changes the spectral weighting.

## Algebra and phase conventions

Take the R205 exact tuning, r=1+(ln(84.79318771573914)−4)/125. Let λ be an eigenvalue of the bare spatial operator L with 0≤λ≤Λ=12(1+.20890894205034952). Set

    u = 1+r−λ/25,   v = 1+1/r−λ/25.
    x_{t+1} = w_t x_t − x_{t−1},      w = (u,v,v,u) repeated.

For j=t mod 4, Tⱼ maps (x,p)=(x_t,x_{t−1}) to (x_{t+4},x_{t+3}) and has entries A,B,C,D in row order. Each tick has determinant one. Because the coefficients are periodic, the preceding strobe is obtained from the inverse of the same Tⱼ. With y=x_t,

    y₊ = Ax+Bp,      y₋ = Dx−Bp,
    y²−y₋ y₊ = −B [Cx²+(D−A)xp−Bp²].

The sign of the cross term follows from AD−BC=1. Put 2 cos θ=A+D, choose 0≤θ<π, let H=4h and use f=θ/sin θ with f(0)=1. Then

    Nⱼ² = 4f/(−B),
    Nⱼ² (y²−y₋ y₊)/(2H²) = f [Cx²+(D−A)xp−Bp²]/(8h²).

This is precisely the free canonical energy of R205. For complex modal pairs replace squares by squared moduli and cross products by real Hermitian products. Orthogonality gives the identity for the integrated energy of the full field when both sides use the same counter and volume weights. Apply Nⱼ(L) to all three slices. The pointwise difference of ordinary real products need not be nonnegative in a superposition. The calculation does not prove the local improvement, projected band regularity, stress conservation or an interacting invariant.

## Positivity on the closed interval

Direct multiplication, or cyclicity of trace, gives

    τ = A+D = 2 + (uv)² − (u+v)²,
    Y = (2−τ)/4 = (λ/25)(r+1/r−λ/25)(u+v+uv)/4,
    τ+2 = (uv−2)² − (u−v)² = 4(1−Y),
    dⱼ = −B = uv²−u−v for j=0,3, and u²v−u−v for j=1,2.

Write Δ=u−v=r−1/r>0 and W=uv−2. As λ increases, W decreases, remaining greater than Δ up to Λ. At Λ, τ+2>0.0001945668 and Y<0.999951359. Both dⱼ decrease since u,v>1.41. Their minima are greater than .015091 and .029263 respectively. See certify.py for rational bounds using an atanh series for the logarithm. These are interval-wide statements, independent of which eigenvalues a finite lattice samples.

For λ>0, 0<Y<1, and the determinant of the bracket's symmetric matrix is −BC−(D−A)²/4=sin²θ>0. Its bottom right entry dⱼ is positive. At λ=0 the matrix has rank one and annihilates the exactly periodic pair (eⱼ,eⱼ₋₁), e=(1,r,r,1). Thus

    E₀ = dⱼ(0) [p−(eⱼ₋₁/eⱼ)x]²/(8h²).

The ratio is 1, 1/r, 1, r at phases 0 to 3. This distinguishes a static periodic solution from drift. Replacing the ratio by 1 at every phase incorrectly assigns energy to the periodic solution. Rounding the two onsite logarithms independently may also spoil the exact zero mode.

The factor f is increasing in Y, as is seen by expanding the integrand in

    f(Y) = ∫₀¹ [1−4s(1−s)Y]⁻¹ ds
         = arcsin(√Y) / [√Y √(1−Y)].

Since Y increases and dⱼ decreases, the ranges of Nⱼ² are approximately [1.003519,59433.969] for 0,3 and [.996488,30650.268] for 1,2. These extrema refer to the full allowed interval. The large edge factor makes numerical conditioning relevant.

## Analyticity and spatial range

Although θ itself has a square-root onset at zero, f is analytic there. Define the first real upper singularity by W(λ*)=Δ,

    λ* = 25 [u₀+v₀−√(Δ²+4(2+Δ))]/2,

where u₀,v₀ are the zero-eigenvalue coefficients. The rational certificate gives 14.582614311965<λ*<14.582614311967, above Λ=14.50690730460419424. Each dⱼ remains greater than .0029 through λ*. At λ*, 1−Y has a simple zero. Hence f and Nⱼ² diverge with exponent −1/2, Nⱼ with exponent −1/4. There is no pole cancellation.

These functions are analytic on the complex disk |λ|<λ*. Indeed, on a disk of radius R<λ*, Re W(λ)≥W(R)>Δ. To see this, put a=Re(λ/25), b=R/25. A lower bound for Re W is u₀v₀−2−(u₀+v₀)a+2a²−b², decreasing for a≤b since b<(u₀+v₀)/4. Consequently W²−Δ² avoids the nonpositive real axis and Y avoids [1,∞). The integral for f shows that its imaginary part has the sign of Im Y when nonzero, and f is positive on Y<1. There are no zeros. Each dⱼ is a determinant of a three-site real symmetric tridiagonal matrix with diagonal w_{t+1},w_{t+2},w_{t+3} and off-diagonal −1. Its roots in λ are all real, all greater than λ* by positivity and monotonicity to the left. Thus Nⱼ admits a single analytic square root positive on the real interval.

Mapping [0,Λ] to [−1,1], the limiting Bernstein ellipse parameter is

    ρ* = z + √(z²−1),   z=2λ*/Λ−1,    ρ*≈1.155295.

Smaller ellipses lie in the analytic disk and the limiting one hits the branch point. A degree-m polynomial in L needs at most m graph hops using the bare one- and five-step edges, hence at most 5m ordinary lattice steps. The Chebyshev truncation bound below gives exponential localization in that graph distance, uniformly in the box size. This does not identify the decay rate in a particular coordinate or of additional band projectors.

## Time-only representation

On a free stroboscopic solution define S as advance by one four-tick block. Then Y=(2−S−S⁻¹)/4 by Cayley-Hamilton. Inverting the first band gives

    W = √(Δ²+4(1−Y)),
    λ(Y) = 25 [u₀+v₀−√(Δ²+8+4W)]/2.

For |Y|<1, λ(Y) has a Taylor series with nonnegative coefficients. Expand W(0)−W(Y) by the binomial series, then expand the outer square-root difference by the same series. Absolute convergence follows by majorizing at |Y|, where 0≤W(0)−W(|Y|)<W(0). Thus |λ(Y)|≤λ(|Y|)<λ*. This provides an analytic time-only normalization on the spectral arc used by the model. A degree-m polynomial in Y reaches m strobes both backward and forward. Applying it to y₋,y,y₊ costs one additional strobe on each side. This representation uses future data unless the receiver waits.

There is no exact exponentially decaying time convolution matching this gain on the whole occupied frequency interval. Such a kernel would have a symbol analytic in a strip about the entire real frequency axis. Analytic continuation along the real axis forces equality all the way to θ→π, where Y→1 and Nⱼ diverges. Exponential approximation restricted to the occupied arc does not imply a globally analytic periodic extension. A smooth cutoff inside the unused gap instead permits a two-sided, faster-than-any-power decaying time kernel.

## Explicit approximation bounds

For |λ|≤14.567, the certificate gives |1−Y|≥(W(14.567)²−Δ²)/4>.000025/4 and |dⱼ(λ)|≥dⱼ(14.567)>.005 by the positive real roots. The analytic ratio arcsin(√Y)/√Y has magnitude at most 3. Indeed integrate (1−t²Y)⁻¹ᐟ² over 0≤t≤1 and bound the absolute integrand by |1−t²|Y||⁻¹ᐟ². With a=√|Y| the bound is arcsin(a)/a for a≤1 and [π/2+arcosh(a)]/a for a≥1, both below 3. Consequently |Nⱼ²|<10⁶ and |Nⱼ|<1000. The ellipse with ρ=1.137 lies in this disk.

For the temporal variable |Y|≤.999994 the same bounds on Nⱼ² and Nⱼ follow using |f(Y)|≤π/(2√(1−.999994)) and |dⱼ(λ(Y))|>.0029. The ellipse for [0,Y(Λ)] with ρ=1.013 lies inside this disk.

For an analytic function bounded by M on the ellipse, expansion on the circle under the Joukowski map bounds the jth Chebyshev coefficient by 2Mρ⁻ʲ. Summing the tail gives 2Mρ⁻ᵐ/(ρ−1). Sufficient degrees for absolute uniform error below 10⁻⁶ are 183 for N and 237 for N² in L, or 1995 and 2530 in stroboscopic Y. These are conservative upper bounds on the required degrees. They bound the scalar gain error, leaving any separate quadratic-density error to be propagated.

## Why fixed finite range cannot be exact

A finite time stencil and finite spatial shifts with fixed coefficients reduce on a free solution to finite polynomials in the spatial shifts and the two initial slices. Consider the neutral plane wave with common wave number q along all three ordinary axes and initial values x=0,p=1 in modal units. Its spatial eigenvalue is

    λ(q)=6[k(1−cos q)+H₅(1−cos 5q)],   k=K₀/n²,  H₅=1+K₀−k.

Both weights are positive. Any translation-invariant finite spacetime quadratic gives a trigonometric polynomial for this pair's integrated modal weight, including when one first applies a finite linear filter. The canonical answer is dⱼ f/(8h²). Continue q from π along π+iτ. The eigenvalue rises continuously from Λ to λ* at finite τ, whereas the polynomial stays finite. The canonical weight diverges. This rules out a uniform exact finite spacetime quadratic on the infinite neutral lattice or on arbitrarily large periodic boxes with common coefficients. A spatially periodic finite stencil gives the same obstruction after translation averaging. For a single finite spectrum, polynomial interpolation works with potentially box-dependent range. This argument does not exclude field-dependent ratios, nonlinear estimators outside the quadratic class, hidden extra degrees of freedom or a different invariant.

## Replay

Run sh replay.sh here. Only Python 3 and its standard library are needed. The rational certificate verifies all strict numerical inequalities underlying the interval and approximation bounds. Separately audit.py propagates the two time directions from the initial pair and multiplies the transfer matrices independently. It checks four phases, four refinements, coordinate pairs, periodic data and seeded random initial pairs at 132 eigenvalues including 0, 10⁻⁴⁰ and the upper edge. There are 8432 positive comparisons with maximum relative algebraic discrepancy below 9.71×10⁻⁴⁴ and 16 periodic null checks below 10⁻⁷⁶ absolute. The algebra uses 85-digit Decimal arithmetic. The common positive angular ratio is computed in binary64, so the small residual tests the algebra rather than trigonometric accuracy. Displayed range endpoints are approximate.
