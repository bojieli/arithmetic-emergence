# The neutral long-wave speed bounds every mode

**No five-counter free mode exceeds the neutral acoustic speed at its own resolution.** This holds for both temporal signs, every real momentum, all magnetic bands and every 0 < ε ≤ 1. A stronger bound on the squared speed is

    |v|² / cε² ≤ 1 − β λ,      .0589307335249 ≤ β ≤ .0589307335250,

where λ is the full microscopic Laplacian eigenvalue. Equality at zero means the limiting neutral slope. For charged waves the maximum approaches cε from below, with a fractional deficit proportional to ε. This is a bound on diagonal modal transport. There is no corresponding pointwise inequality for the positive density and local current in R250.

## Free wave and units

The visible X and Y translations commute up to a five-state counter phase. Z commutes with both. In each harmonic use unitary step matrices Uᵢ including a momentum phase exp(ipᵢ) per microscopic step. The phase convention may be reversed along an axis without changing any bound. Use

    κ=.20890894205034952,   k=κ ε²,   H=1+κ−k,
    L=Σᵢ Σₛ wₛ (2−Uᵢˢ−Uᵢ⁻ˢ),   w₁=k, w₅=H,
    0≤λ≤C=12(1+κ).

The spatial unit is .2ε and four ticks occupy .8ε. The exact tuned temporal recurrence has diagonal entries repeating a,b,b,a and off-diagonal recurrence coefficient −1, where

    η=1+[log(84.79318771573914)−4]/125,
    m=2+η+1/η,   u=λ/25,   a=1+η−u,   b=1+1/η−u.
    Q(u)=(m−2−u)[2m−(m+2)u+u²],    P(u)=u Q(u).
    2−2cosθ=P(u),    0≤θ<π.

This phase follows by multiplying the four transfer matrices. Thus |v|=|θ′(λ) ∇ₚ λ|/4. For the neutral mode near p=0, λ=(k+25H)|p|²+O(|p|⁴). The derivative of θ with respect to λ diverges there, and the limiting speed is finite.

    L₀ = lim λ θ′(λ)² = Q(0)/100,
    cε² = (k+25H)L₀/4 = [m(m−2)/8] (H+k/25).

At ε=1 this gives 1.00417414. At ε=1/8 it gives 1.09808310. The limiting speed 1.09950905 is an upper bound because H+k/25 increases with refinement. The comparison concerns the tuned free recurrence. A mistuned neutral gap or a forced nonlinear background requires a separate test.

## Spatial derivative bound

In a normalized eigenvector set zᵢₛ=⟨Uᵢˢ⟩ and μᵢₛ=2wₛ(1−Re zᵢₛ), so λ=Σ μᵢₛ. Differentiation in momentum gives ∂ᵢλ=Σₛ 2s wₛ Im zᵢₛ. No derivative of the eigenvector remains by the eigenvalue equation. Cauchy–Schwarz on the two step lengths in each direction gives

    |∇λ|² ≤ 4(k+25H) Σᵢₛ wₛ(Im zᵢₛ)².
    wₛ(Im zᵢₛ)² = μᵢₛ − μᵢₛ²/(4wₛ) − wₛ(1−|zᵢₛ|²).

A second Cauchy inequality gives Σ μᵢₛ²/(4wₛ) ≥ λ²/C. Define V=Σ wₛ(1−|zᵢₛ|²) ≥ 0. Consequently

    |∇λ|² ≤ 4(k+25H)[λ(1−λ/C)−V].

The argument only uses unitarity and the momentum phases. It also bounds a directional derivative inside a degenerate eigenspace by applying it to an eigenvector of the compressed directional perturbation. In the five-state model the charged magnetic bands within a primitive harmonic are simple, as checked below. Crossings between distinct harmonics leave the sector labels intact.

## Rational certificate for the temporal factor

The decline of the spatial slope has to compensate the increase in the temporal derivative, especially near the upper edge. Put R=C/25, Z=4−P and define

    T(λ) = λ θ′(λ)² / L₀ = 4 P′(u)² / [Q(0) Q(u) Z(u)],
    a₁ = T′(0) = [3Q′(0)/Q(0)+Q(0)/4]/25,
    β = 1/C−a₁.

Primes on polynomials denote derivatives in u. We claim T(λ)(1−λ/C) ≤ 1−βλ. This slope is tangent to the left side at zero and cannot be increased in this scalar inequality. After clearing denominators the required polynomial is

    D(u) = Q(0) Q(u) Z(u)(1−25βu) − 4 P′(u)²(1−u/R).

The constant and linear coefficients vanish by substitution. The remaining polynomial D(u)/u² has seven strictly positive coefficients in powers of R−u, approximately

    .00924669, 4.19620, 390.44012, 813.60962, 618.39675, 200.79780, 23.57251.

The positivity is certified independently of floating-point evaluation in proof.py and proof.txt. The script encloses the natural logarithm by range reduction and the positive odd-power expansion of twice atanh with a geometric remainder, then uses rational interval arithmetic. It also checks positivity of Q and Z throughout the interval by the same coefficient expansion. Therefore T(λ)(1−λ/C)≤1−βλ for the entire spectrum. Combining with the spatial inequality proves the claimed bound. At the upper endpoint the spatial gradient vanishes. At zero the neutral cone has a directional slope instead of a unique gradient.

## How close can charged waves come?

The charged X,Y short adjacency eigenvalues t are the roots of

    t⁵−10t³+[15−10cos(2πr/5)]t = 2cos(5pₓ)+2cos(5pᵧ).

Expanding the five-site cyclic determinant gives this polynomial. Its critical points satisfy t²=[30±√(900−20b)]/10 with b the linear coefficient. Substitution gives smallest absolute critical values above 5.11 and 4.29 for |r|=1,2. Hence every root is simple over the full real zone. The largest root is attained at the right side 4. The minimum XY short Laplacian values gᵣ=4−t_max are 1.033552011 and 1.381966011. These numbers are short-link gaps before multiplying by k.

For any state the phases on X and Y may be adjusted independently to make both unit expectations real and nonnegative. Applying the uniform short gap at those adjusted momenta gives |zₓ₁|+|zᵧ₁|≤2−gᵣ/2. Maximizing the sum of the two squares subject to this constraint and the bound 1 on each yields V≥k hᵣ, with hᵣ=gᵣ(1−gᵣ/4). The previous inequalities now give

    |v|²/cε² ≤ (1−βλ)[1−V/(λ(1−λ/C))]
              ≤ 1−βλ−k hᵣ/λ ≤ 1−2ε√(βκhᵣ).

The squared-speed deficits are at least .19428 ε and .21105 ε respectively. There is a sharper asymptotic prediction for each harmonic's maximum over all momenta and bands,

    sup |v|/cε = 1−ε√(βκgᵣ)+O(ε²).

To prove it, write λ=F+kA where F=4H Σ sin²(5pᵢ/2) and A≥gᵣ is the short eigenvalue including Z. The diagonal trial below achieves a deficit O(ε), so at a maximizer λ is bounded above and below by positive multiples of ε from the two terms βλ and k hᵣ/λ. For F the spatial inequality gives |∇F|²≤100H F(1−F/(12H)). The transverse components of ∇A are multiples of sin(5pᵢ) with uniformly bounded coefficients by the simple-root formula. Its axial derivative is 2sin p_z. Near nonzero fifth-link aliases this axial derivative may be order one. For a maximizer one can exclude such aliases, as follows.

If the axial momentum is closer to any nonzero multiple of 2π/5 than to zero, then for F=O(ε) the axial short term is bounded below by a positive constant as ε→0. More generally any band or alias with A≥gᵣ+δ for fixed δ>0 gives, using |∇A|=O(1),

    |v|²/cε² ≤ 1−βλ−k(gᵣ+δ)/λ+O(ε^(3/2)).

Indeed the spatial derivative cross term divided by λ is O(k/√λ), and replacing F by λ−kA in its linear and quadratic terms gives the displayed leading terms. This estimate excludes those choices for sufficiently small ε by comparison with the trial. In the surviving axial neighborhood p_z=O(√ε) modulo 2π, so |∇A|=O(√ε). The cross term divided by λ is now O(ε²). Thus

    |v|²/cε² ≤ 1−βλ−k gᵣ/λ+O(ε²) ≤ 1−2ε√(βκgᵣ)+O(ε²).

For the lowest short band take p=(t,t,t) with t²=ε√(κgᵣ/β)/[75(1+κ)]. Then A=gᵣ+O(ε), λ=ε√(κgᵣ/β)+O(ε²), and the fifth-step gradient inequality is an equality because its three components have equal phases. The two expansions agree through first order. This proves the maximum formula without assuming the exact finite-resolution optimum is diagonal.

The predicted fractional speed deficits divided by ε tend to .112801690 and .130436194. At ε=2⁻¹⁸ the trial gives .112801673 and .130436167. These optimizing trial momenta scale as √ε per site. Their physical wave numbers grow as 1/√ε. A fixed physical packet does not have to approach the limiting speed at this rate.

## Why this does not bound the local current

For a single band the R250 diagonal current divided by energy agrees with the group velocity. Positive incoherent sums obey the speed bound by convexity. Phase-sensitive bilinear cross terms need a separate argument. The positive spatial energy density does not enforce a pointwise current bound.

The independent replay in follow.py reconstructs the centered face current by continuity, using a periodic line with zero mean current. On L=100 sites with ε=1 let pⱼ=2πj/L. Use three standing waves cos(pⱼ x) cos(θⱼ n) at j=2,5,9 and add sin(p₄ x) sin(θ₄ n). The temporal feature is the centered difference in the block index n. The spatial feature uses the field multiplied modewise by bⱼ=sin θⱼ/√λⱼ before taking link differences. The density is the sum of the temporal square and the weighted squares of the forward and backward spatial features, divided by 2(.8ε)², assigning each orientation half the link weight.

Choose the three cosine amplitudes as the normalized cross product of the rows bⱼ[cos(pⱼ)−1] and bⱼ[cos(5pⱼ)−1]. At x=n=0 all features vanish exactly. All component waves are standing with distinct spatial frequencies, so their total modal current is zero. If J is the face flux averaged over the two adjacent half times, continuity fixes

    J(x+½)−J(x−½) = −[ρ(x,1)−ρ(x,−1)]/8.

Summing this equation and fixing zero spatial mean gives centered current −.0206307596 at the origin with mean density .364240865. This agrees with R250 using a calculation from density alone. The signal shrinks upon refinement in this example. At finite spacing there can be no finite pointwise bound by the zero local density. This statement concerns a particular staggered flux convention. Neither this example nor a bound on modal group velocity determines the earliest causal response to a local impulse.

## Replay

Run `sh replay.sh` here with Python 3 and a system LAPACK exposing zheev_. No earlier experiment files are used. The rational proof needs only Python's standard library. The numerical checks compare the analytic magnetic derivatives to centered differences of a direct Hermitian eigensolver and the four-step transfer product. Among 41,995 nonzero modes over five resolutions, including both spectral edges, no speed violation appeared. The derivative subset had maximum component disagreement below 6.01×10⁻¹⁰. Ratios printed as 1 near the neutral origin reflect rounding. The exact bound comes from the inequalities. Floating-point output hashes may differ across LAPACK builds.
