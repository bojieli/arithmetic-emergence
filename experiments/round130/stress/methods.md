# Two discrete balance laws and a symmetric source

## The common operator

On the positions (x,y,w,z) take the neighbor maps

    X(x,y,w,z)=(x+1,y,w,z),
    Y(x,y,w,z)=(x,y+1,w,z+qx),
    W(x,y,w,z)=(x,y,w+1,z).

The counter z is modulo m. The visible grid is periodic with X and Y lengths divisible by m in the tests. A letter U also denotes evaluating a field at its mapped neighbor. In a counter harmonic r, XY and YX differ by the phase exp(2πirq/m). The Laplacian is

    L = Σ_{U=X,Y,W} [K(2−U−U⁻¹)+H(2−U⁵−U⁻⁵)].

The unit and fifth weights are K=κ₀ ε², H=1+κ₀−K. Spatial spacing is one and microscopic tick h=.2. The bare autonomous equation is δₜ²u+Lu=J, where δₜ² is the centered second difference divided by h². The [actual affine carrier](../../round119/affine/report.md) has an additional four-periodic linear term. We handle that equation separately below. The scripts use κ₀=.20890894205034952 for the autonomous controls and .20890894205034987 for the checker spectral tests, imposing the exact marginal trace relation. A fixed decimal mistuning and arbitrary long-wave refinement are separate limits.

No nonlinear terms are included. At the pure alternating solution the [filtered interaction](../../round118/equal/report.md) is cubic or higher in deviations. This is why the same tangent operator is relevant even after changing that interaction. The calculations do not extend automatically to background gradients or to finite-amplitude matter.

## A direct configuration-space current

For a time-independent spatial difference D put v=Du. A second option is v=Dₜu, the centered temporal first difference. Define on each site i and each oriented graph link i,j

    Pᵢ(n+½) = [vᵢ(n) uᵢ(n+1) − uᵢ(n) vᵢ(n+1)]/(2h),
    Fᵢⱼ(n) = Lᵢⱼ [vᵢ(n) uⱼ(n) − uᵢ(n) vⱼ(n)]/2.

Symmetry of L makes the flux antisymmetric. Subtracting neighboring P and using the equation twice gives the exact identity

    [Pᵢ(n+½)−Pᵢ(n−½)]/h + Σⱼ Fᵢⱼ
        = [vᵢ Jᵢ−uᵢ (DJ)ᵢ]/2 + uᵢ ([D,L]u)ᵢ/2.

For temporal D the commutator vanishes in the autonomous equation. For a time-dependent coefficient the analogous one-tick energy generally has a work term. For a spatial difference with skew transpose, the integrated impulse of J is ΣᵢvᵢJᵢ. Circulating flux is allowed on periodic boxes. Summing over z gives a visible current. A fifth-link flux can be routed with equal value along its five successive short edges. Intermediate contributions telescope exactly. A higher polynomial in L can be routed along the paths defining each monomial by the same rule.

For J=0 and v=Dₜu, spatial summation of P gives

    E(n+½) = ½ [‖(uₙ₊₁−uₙ)/h‖² + ⟨uₙ,L uₙ₊₁⟩].

This form is nonnegative for 0≤h²L≤4I. Rewrite it with the average and difference of adjacent time slices to obtain the two nonnegative forms L and I−h²L/4. In particular the upper bound follows here from ‖L‖≤12(1+κ₀). The conserved energy of this autonomous control is distinct from a chosen generator of the time-periodic map.

## The obstruction for transverse momentum

The centered kinetic difference in direction X is

    Dₓ = −[K(X−X⁻¹)+5H(X⁵−X⁻⁵)]/2.

Summing the corresponding X-directed transport of the energy current, with fifth edges counted five times, gives ⟨Dₜu,Dₓu⟩. By skew symmetry this is the average of the P momenta formed from Dₓ on the adjacent half ticks. Thus the often desired identification between energy transport and conserved momentum can be tested directly. X does not commute with the Y part of L in general. In particular the fifth X power commutes with every Y hop when m divides 5rq, which holds for all r at m=5. It fails in the tested m=25,r=1 sector.

There are alternative geometric translations

    Rₓ(x,y,w,z)=(x+1,y,w,z+qy),
    Rᵧ(x,y,w,z)=(x,y+1,w,z).

Each commutes with all three neighbor maps, including the wrap on compatible tori. For example the extra counter increments in RₓY and YRₓ are both q(x+y+1). Their skew differences give exact conserved pseudomomenta. The two translations need not commute with one another. The W step and the independent counter shift also commute with L.

This is an obstruction to retaining the particular kinetic momentum density up to a spatial divergence. A divergence has zero spatial sum on the torus, so it cannot remove nonzero integrated drift. It does not exclude other quadratic currents, nonlocal changes of variables or a changed energy density.

[balance.cpp](balance.cpp) computes the identities on explicit spatial and counter arrays. At m=5 the visible periods are 10,10,12 and q=0,±1 with real random profiles times harmonics r=0,1,2. At m=25 the periods are 25,25,12 with q=1 and r=1,5. These are autonomous tests and require no checker parity. For ε=1 and 1/4 we tested driven and undriven waves at thirteen choices of D, giving 572 cases. The largest residual in the full local identity was below 3.18 × 10⁻¹⁴. Without the commutator the maximum residual was .22525. Integrated drift per site for the kinetic X momentum reached .00056574 in absolute units after subtracting source work. The tests use the same current and previous slices with both source settings. The full direct data are in balance.json (`balance.json`).

## A different, symmetric current

Write an exponential as exp(i p⋅n) with dimensionless phase p₀=−ωh, and d=(h,1,1,1). Define

    Pμ(p) = 2 sin(pμ/2)/dμ,     xμ(p) = Pμ(p)².

Use p and q for the two wave phases in this section. Assume each scalar component solves a finite scalar spectral equation F(x(p))=0. F is a polynomial. The difference can be written

    F(x(p))−F(x(q)) = Σμ [xμ(p)−xμ(q)] cμ(p,q).

To obtain polynomial cμ, replace variables one by one from q to p using ordinary polynomial divided differences, then average that order with its reverse. Each coefficient is symmetric under exchanging the two arguments. At equal values use polynomial continuation. Since xμ(p)−xμ(q)=Pμ(p+q)Pμ(p−q), take

    jμ(p,q)=Pμ(p−q)cμ(p,q),     T^{μν}(p,q)=jμ(p,q)jν(p,q)/4.

These are kernel entries. Multiply by the two wave amplitudes and sum over ordered pairs. For fields with counters use the Fourier convention uᵣ=(1/m)Σ_z u(z) exp(−2πirz/m) and use products uᵣ(p)u₋ᵣ(q) summed over r. The charge-conjugate scalar equations are identical. A real input gives a real tensor. This projection is onto the visible counter-invariant source.

The Fourier identity is

    i Σμ Pμ(p+q) T^{μν}(p,q) = i[F(x(p))−F(x(q))] jν(p,q)/4.

The right side vanishes for all free pairs, including counter mixtures after projection. Under forcing it is the difference of the corresponding bilinear equation terms. It is not generally zero. In particular a driven wave is not an isolated conserved source for a gauge equation unless the driving apparatus supplies the compensating current.

Every entry is local for fixed F. The cμ are finite sums of integral shifts in each wave. Pμ(p−q) adds opposite half shifts to the two inputs. When evaluated at n+(eμ+eν)/2, both arguments of each term of T are at integer sites. Centered divergence is the ordinary difference of the two half-shifted faces divided by dμ. This proves exact symmetry and staggered conservation, with no small-momentum approximation. A centered stencil may use future samples. For free waves they can be eliminated by repeated use of the recurrence, increasing the spatial stencil. Forced elimination requires the corresponding source history.

## The neutral stencil and the direct local test

For the autonomous neutral mode use

    f₅(x)=x(x²−5x+5)²,
    F(x)=−x₀ + Σᵢ [K xᵢ + H f₅(xᵢ)].

Here f₅(4 sin²(k/2))=4 sin²(5k/2). The time coefficient is −1. A spatial coefficient is K+H G(pᵢ+qᵢ) G(pᵢ−qᵢ) with G(z)=Σ_{l=−2}² exp(ilz). Thus each H term adds a pair of shifts l+t,l−t to the two input arguments. The neutral time-time component at integer time n is

    T⁰⁰ₙ = [uₙ² − uₙ₋₁ uₙ₊₁]/(2h²).

Summing this expression on an unforced trajectory gives exactly E(n+½) above. Positivity of the total does not imply positivity at every site.

[direct.cpp](direct.cpp) evaluates the polynomial shifts on a 13×12×11 lattice and advances the original autonomous equation directly. It checks the divergence and source at 101 spatial positions for every ν at ε=1,1/8,1/128, with and without forcing. The worst divergence residual including forcing was 2.36 × 10⁻¹⁴ or less and the worst exchange of symmetric indices was 2.67 × 10⁻¹⁵ or less. The largest nonconserved forced term exceeded one in the same units.

[pairs.py](pairs.py) generated 15 independent plane-wave records for the [gauge test](../constraint/report.md). The two phases are added without folding away a half-link sign. The reported T is per ordered pair of unit amplitudes. The sum, difference and stationary transfers are nonzero and conserved even though the transfer itself does not lie on the tensor wave shell. A deliberately disturbed temporal phase violates the source identity for a free field. The diagonal pair gives a uniform positive energy component. It is conserved, but the periodic mean constraint rules it out as a stand-alone source in the proposed flat-background gauge theory.

## Why the charged equations admit a scalar polynomial

A nonzero twist gives a magnetic cell of size n=m/gcd(m,rq), which can also be one. In a counter harmonic and at visible Bloch phases k, act on periodic cell amplitudes aⱼ, j modulo n. Let α=2πrq/m. The spatial matrix is

    [Lᵣ(k)a]ⱼ = Σ_{l=1,5} Kₗ {
        [6−2cos(l(kᵧ+αj))−2cos(lk_w)]aⱼ
        − exp(il kₓ)aⱼ₊ₗ − exp(−il kₓ)aⱼ₋ₗ },

with K₁=K, K₅=H. For the autonomous recurrence take Fᵣ=det[Lᵣ(k)−x₀I]. It is a finite Laurent polynomial. Transposition reverses kₓ, and reflection j→−j reverses both kₓ and kᵧ after a sign choice of α. These operations give evenness separately in kₓ and kᵧ, and equality between opposite charges. The W and temporal variables are even directly. Thus the determinant is polynomial in the four xμ. The same argument holds for a spatial polynomial of Lᵣ. Shifting kₓ by 2π/n gives a diagonal change of basis. Hence every unfolded harmonic in a cell eigenvector has the same scalar annihilator. The construction applies to an actual magnetic Bloch field, not only an envelope without its internal oscillations.

One can also eliminate the components by multiplying the matrix wave equation by its adjugate. For a physical source the scalar forcing is then the corresponding adjugate applied to that source. A determinant equation alone admits spurious solutions and cannot replace the original dynamics. The locality proof uses it only in the direction from the physical field to the scalar identity. The time degree is n, and the possible raw spatial range of the determinant is as large as 5n before forming the bilinear stencil. The construction has no range bound independent of counter size.

## The periodic checker and the original time grid

Use the exact four-tick sequence 1+η,1+1/η,1+1/η,1+η with η≈1.003521721648241. At a spatial eigenvalue λ the coefficient in the centered update is the corresponding sequence value minus .04λ. The four-step transfer has determinant one and, at every starting phase, the trace

    D(λ)=2+x²y²−(x+y)²,     x=1+η−.04λ,     y=1+1/η−.04λ.

The same identities hold for the operator L since the blocks are commuting polynomials of L. The trace is independent of the starting tick by cyclicity. Let h_B=4h=.8. The lifted scalar recurrence obeys

    uₜ₊₄ + uₜ₋₄ − D(L) uₜ = Rₜ,
    B(L)=[2−D(L)]/h_B².

For J=0 this follows from the two-by-two Cayley–Hamilton identity. For a nonzero acceleration Jₜ form the forward four-tick response with the two starting samples t and t−1 set to zero, keeping the actual sources. Form the backward response at t−4 with the same zero samples, using the reversed recurrence. Their sum is Rₜ by linear superposition. Thus the blocked equation has source Rₜ/h_B².

Replace the matrix for the autonomous determinant by B(Lᵣ)−x₀ᴮ I. On the four-tick grid x₀ᴮ=4 sin²(ωh_B/2)/h_B². At every original tick this same variable is a polynomial x₀(1−h²x₀/4)(1−h²x₀/2)². This gives a finite symmetric stencil directly on the original grid. In the Fourier construction one may lift each block time index at transfer phase Θ=p₀+q₀ by the factor cos(Θ/2) cos Θ, the ratio of the blocked to original derivative. If the two blocked phases have been folded, an extra factor (−1) raised to their total number of block turns is needed for each time index. An initial test omitted this half-link sign and had a residual .0734. Restoring it is required by the stated face placement.

[closure.py](closure.py) propagated actual magnetic cells at two scales with random complex initial data and accelerations. The 80 comparisons including all four starting ticks agreed with the eliminated equation to 1.70 × 10⁻¹⁴ absolute. Lifted transfer tests covered all sixteen pairs of temporal sidebands for each chosen pair. The largest normalized divergence over the 288 combinations was below 2.92 × 10⁻¹⁵. Using the blocked equation on every tick does not imply a continuous time translation of the microscopic checker.

## What the diagonal energy means

For a simple determinant branch with autonomous eigenvalues λⱼ and on-shell x₀=λᵢ,

    ∂F/∂x₀ = −Π_{j≠i}(λⱼ−λᵢ).

For a wave paired with its conjugate, the time-time component is the ordinary autonomous diagonal energy times (∂F/∂x₀)². The temporal factor is sin²(ωh)/h² per squared modal amplitude. Spatial summation removes cross terms between distinct spatial Fourier phases. At repeated roots the determinant derivative vanishes. For example at zero short weight and m=5 the redundant degree-five determinant becomes the fifth power of a scalar wave equation and assigns its free modes zero diagonal energy. One can then reduce to the single factor, changing the tensor. Different normalizations or multiplications of the annihilator by another polynomial also preserve the on-shell conservation law. Consequently conservation alone does not identify a preferred source. On the checker the same observation applies with eigenvalues B(λⱼ), and a further choice of temporal interpolation.

For the five-state autonomous wave there is a useful normalization test. Define

    Pᵣ(t)=t⁵−10t³+[15−10 cos(2πr/5)]t,
    t=[4K+K x_w+H Σᵢ f₅(xᵢ)−x₀]/K.

For q=1 the annihilator may be rescaled to K[Pᵣ(t)−4+f₅(xₓ)+f₅(xᵧ)], as follows from the [five-site characteristic equation](../../round117/species/methods.md). Its time derivative in x₀ is −Pᵣ′(t). The short transverse adjacency Aᵣ has eigenvalue t on shell and commutes with the full L in these sectors. Its four short-hop terms include the actual counter transport. Interpolate the degree-four polynomial Wᵣ satisfying Wᵣ(tⱼ)=1/Pᵣ′(tⱼ) at the five roots Pᵣ(tⱼ)=4. Apply Wᵣ(Aᵣ) to the field before constructing the stress. This changes the diagonal ratio to [Wᵣ(t)Pᵣ′(t)]², exactly one at those five roots. For a fixed transverse momentum in macroscopic units the roots move by O(ε²) because the characteristic polynomial depends on cos(5k) with k=.2εp. The response therefore approaches one quadratically. No finite polynomial W in this single variable can make [WP′]² identically one on an interval, by the polynomial identity theorem. This is a limited obstruction within this filter family, without a general no-go for all local tensors.

Across the [normalization grid](tensor.md) the unadjusted ratios spanned 47.49 to 18,252 in this convention. After interpolation the origin errors were below 2.23 × 10⁻¹⁶. Maximum errors across transverse momenta (0,0), (.45,0), (0,.85), (.73,−.59), (1.15,1.07) were 120.58 at ε=1, .01844 at 1/32, .001148 at 1/128 and .000287 at 1/256. The quoted improvement is a low-momentum result in the five-state autonomous sector. It has not been extended here to 25-state checker energies, arbitrary bias or nonlinear composites. The numerical test addresses diagonal energy normalization only. It gives no uniqueness or positivity guarantee for the local density.

## Numerical tests and replay

[tensor.py](tensor.py) evaluates scalar determinants by multiplying the eigenvalue differences, using Hermitian magnetic matrices of size one, five and 25. At ε=1 and 1/4 the test includes equal bands, different bands, oblique transfers and both temporal signs. For a source T from one ordered pair, the divergence residual is the Euclidean norm of k contracted with T, divided by ‖k‖ times the Frobenius norm of T. Among 136 on-shell tests the largest ratio was below 2.12 × 10⁻¹⁴. The 136 disturbed temporal phases gave nonzero residuals as small as 4.06 × 10⁻¹². Including the analytical source term reduced the residual to at most 2.33 × 10⁻¹⁵. Near tiny determinant values the numerical conditioning of the source magnitude is a separate limitation.

[magnetic.py](magnetic.py) uses the five-component eigenvectors in both counter sectors and all pairs of their X Fourier harmonics. Each folded spatial transfer also carries the sign from its half-link placement. At two scales the 60 on-shell folded contributions had maximum relative divergence 8.73 × 10⁻¹¹ or less. The 60 disturbed contributions had minimum ratio .02488. These are distinct from the neutral samples used for testing the tensor solver. No charged-field backreaction or full matter and tensor evolution is claimed.

Run sh replay.sh with Python 3, a C++17 compiler and system LP64 LAPACK. Retain the [R123 matrix helper](../../round123/selection/modes.py) and [R117 solver](../../round117/species/eig.py). The replay checks the two plans, rebuilds all six data files and compares their hashes. Different floating-point libraries can change byte equality. The local hashes provide consistency checks without an external timestamp.
