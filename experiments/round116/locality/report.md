# How local can exact matching of all clock rates be?

**No finite polynomial in the spatial Laplacian makes the fractional response identical over an open frequency interval in this model.** Even finite temporal stencils encounter an obstruction if the free periodic update and its time coordinate are retained. On the full charged interval, a relative error below 0.01% requires spatial degree greater than 16 for the filtered positive bond density. Arbitrary uniform accuracy is possible as the degree increases.

This claim is about continuous bands, with a small, spatially uniform bias and a fixed branch of the phase. A finite list of clocks can be matched by interpolation. We are testing the necessity of an interaction for the [round 114 bond density](../../round114/edges/report.md), alongside the [constructive approximations](../match/report.md). Equal clock responses alone would not imply equal accelerations, universal coupling to neutral states or the emergence of a metric.

## Which energy is being matched?

Let L be the positive spatial Laplacian, C=12(1+κ), κ≈0.20890894205 and h=0.2 the time step. The alternating carrier has amplitudes U = (A,B,−B,−A), followed by the opposite sequence. Here A≈84.79318772 and B≈35.20998365. In a mode of spatial eigenvalue λ the vacuum recurrence is

    pₙ₊₁ = [2 + h²(−0.8 + 0.2 ln |Uₙ| − λ)]pₙ − pₙ₋₁.

Write the coefficients over four ticks as x,y,y,x. The transfer has determinant one and trace

    T = 2 + (xy)² − (x+y)² = 2 cos θ,    θ = 4hω,    0<θ<π.

For the positive branch pₙ₊₄ = exp(−iθ)pₙ, the mode action is proportional to Im(conj(pₙ)pₙ₋₁)/h. Use the positive Floquet energy ω times this action. The branch choice matters because discrete time fixes phase only modulo a full turn. We make no assumption that a unique positive microscopic energy exists.

For a uniform infinitesimal ordinary field Φ the mean perturbation is Φ times the four-sample shape (g₀,g₁,g₁,g₀), where g₀=2/x(0) and g₁=2−g₀. The saturation function has derivative one at zero. Replacing the charged field w by F(L/C)w in the positive bond density multiplies the integrated source for this eigenmode by F(λ/C)². The charged acceleration gains 2γ Φ gₙ λ F(λ/C)² pₙ. The other first-order term from the original logarithmic force exchanges the two checkerboard sectors. Its diagonal matrix element vanishes on an isolated branch.

With P=h²(g₀∂ₓ+g₁∂ᵧ)T, differentiating the trace gives

    −∂Φω/(γω) = λ P F(λ/C)² / (θ sin θ).

This equals the projected ordinary source per unit positive Floquet energy divided by γ. Indeed summing the differentiated recurrence against the conjugate mode leaves only the boundary phase term. With I the mode action above and brackets denoting the average over four ticks, the result is −∂Φω = γλ F² ⟨g |p|²⟩/I. The numerator is the projected bond source with the same amplitude convention. This is the same reciprocity calculation used in the [standing envelope](../../round111/envelope/report.md).

## Why the target cannot be a finite polynomial

The required positive filter, absorbing any common amplitude calibration, is

    f(λ) = √[θ sin θ / (λ P)].

Put s=(x+y)/2=s₀−λ/25, d=(x−y)/2≈0.00351554 and u=(g₀−g₁)/2. Then

    T+2 = (s²−d²−2)² − 4d²,
    P = 4[s(s²−d²−2) − u d(s²−d²)]/25.

The first upper edge occurs at a=25[s₀−√(2+2d+d²)]≈14.58261431. It is simple, and P is positive there. As λ approaches a from below, θ approaches π, while sin θ vanishes like √(a−λ). Thus f vanishes like (a−λ)^(1/4). Exact equality on any open interval would extend by real analyticity to this endpoint. No polynomial can have a quarter-order zero. Squaring the filter cannot evade this conclusion.

The edge lies beyond the physical spectrum but sets the approximation scale. For the exactly critical carrier the apparent singularity at λ=0 is removable, since T(0)=2 and the zero in θ sin θ is simple there. All other roots of T=±2 are real and at or beyond a. The three zeros of P are real and occur beyond a in λ. This follows from the signs of its cubic in s at minus infinity, −d, 0 and √(2+2d+d²). The branch of θ sin θ is analytic through T=2 starting from the physical interval. Continuing inside an ellipse avoiding the first upper edge therefore gives no earlier obstruction.

For an interval [l,r], define ξ=(2a−l−r)/(r−l) and ρ=ξ+√(ξ²−1). The best uniform approximation error has exponential scale ρ⁻ⁿ in degree n. To see this, write λ=(l+r)/2+(r−l)(z+1/z)/4. The pullback is analytic in 1/ρ<|z|<ρ. On any smaller annulus its Laurent coefficients decay geometrically. Pairing equal positive and negative powers gives a polynomial in λ. A strictly faster geometric rate would give analytic continuation beyond a by summing successive approximants on a larger ellipse, contradicting the quarter-order zero. Since f is bounded away from zero on the closed measurement interval, this same exponential scale holds for the fractional squared response. This is a statement about the limiting exponential rate, not a finite-degree error guarantee. For the enclosing interval ρ≈1.33229. On the shorter upper segment ρ≈1.69646.

## Which intervals are physical?

The bottom λ₀≈0.21591826 at angular harmonic one is κ(4−z), with z the largest root of

    z⁵ − 10 z³ + [15−10 cos(2π/5)] z − 4 = 0.

This follows from the five-site magnetic cell in [the stability study](../../round107/stability/report.md). Varying only the axial microscopic momentum from zero to π/5 increases the eigenvalue by 4+4κ sin²(π/10). Multiplying by the checkerboard sends λ to C−λ. The upper interval [10.21119293,14.29098905] is consequently accessible using this axial family alone.

The full charged enclosure [λ₀,C−λ₀] is also covered by the continuous Bloch spectrum. In the first angular residue vary all three microscopic momentum parameters together from 0 to π/5. The minimum eigenvalue of the finite Hermitian cell varies continuously and starts at λ₀. At the far endpoint the three fifth-hop terms contribute 12, already greater than C/2, and the short-link form is nonnegative. This covers the lower half, and checkerboard pairing covers the upper half. Periods divisible by ten in all spatial directions permit the symmetry and increasingly fine sampling. The bounds on a continuous supremum need not hold verbatim in one fixed finite box.

## Finite-degree lower bounds

Let E be the supremum of |F²/f²−1| on the chosen interval. If E<1 then a real polynomial F has constant sign there. Orient it positively. Choose n+2 distinct nodes and weights

    vᵢ = 1 / ∏_{j≠i}(λᵢ−λⱼ).
    δ = |Σ vᵢ f(λᵢ)| / Σ |vᵢ| f(λᵢ).

The weighted sum annihilates every polynomial of degree at most n by the top coefficient of Lagrange interpolation. Consequently the relative uniform error in approximating f by *any* degree n polynomial is at least δ. Rescaling F by 2/(√(1+E)+√(1−E)) would give relative error at most (√(1+E)−√(1−E))/(√(1+E)+√(1−E)). Thus

    E ≥ 2δ/(1+δ²).

The same inequality is automatic for E≥1. It includes arbitrary overall calibration and imposes no coefficient sign constraint. The following values are rounded downward. They are fractions, with 0.001 meaning 0.1%.

* For degrees 1, 2, 4, 8, 16 and 32 on the full interval, E is at least 0.0068589, 0.0055473, 0.0036257, 0.0014114, 0.00017695 and 0.0000020392, respectively.
* On the axial upper interval alone, the bounds in the same order are 0.0056130, 0.0037693, 0.0015833, 0.00023692, 0.0000039871 and 0.00000000077399.

The tested nodes include Chebyshev extrema and angular shifts clustering additional nodes near the upper edge. Each bound uses only the final ordered rational nodes. Their selection need not be optimal. This avoids using a proposed fit or sampled residual as a lower bound. A small lower bound does not by itself show that a target is achievable.

## Can temporal neighbors remove the obstruction?

Consider a scalar perturbation to the recurrence with coefficients periodic over four ticks. At first order in Φ allow any real linear combination of pₙ₊ⱼ with |j|≤r and coefficients polynomial in λ of degree at most s. This class even allows implicit future terms. The free recurrence reduces each shifted sample to the pair (pₙ,pₙ₋₁). By induction the coefficient of pₙ has degree at most r and that of pₙ₋₁ at most r−1, with the latter absent at r=0. Multiplying by Φ means the vacuum substitution suffices to first order.

Therefore the derivative of the four-step trace is polynomial of degree at most s+r+3, from one insertion and three remaining transfer factors. The derivative of its determinant has degree at most s+r−1, since the one-step determinant depends only on the previous-sample coefficient. Even when this changes the modulus of a multiplier, its phase satisfies

    −∂Φθ = [∂ΦT − (T/2) ∂Φ det M] / (2 sin θ).

The numerator still has degree at most s+r+3. Matching a common fractional phase response therefore requires a polynomial approximation to θ sin θ, which has a square-root zero at a. Applying the same annihilating functional directly to that target, for s+r equal to 1, 2, 4, 8, 16 and 32, gives lower bounds on the full-interval error of 0.00078126, 0.00057770, 0.00030682, 0.00008776, 0.000007285 and 0.00000005198. These are bounds for the scalar polynomial class. The degree s counts powers in the *linearized acceleration*, which may be larger than the degree of a filter appearing twice in a potential.

As a check, thirty cases used explicit four-phase determinants with shifts through 31 ticks. Direct implicit differentiation of the multiplier agreed with the two-state reduction in phase and log modulus to less than 9 × 10⁻¹⁵ in absolute error divided by one plus the magnitude. No causality or positivity property is inferred from these extra test stencils.

## A broader algebraic obstruction

For any fixed finite spatial cell and temporal period, a translation-invariant finite-range linearization produces a finite matrix after a spatial Bloch transform and a temporal Floquet ansatz. Its determinant is Laurent polynomial in the spatial multiplier z and temporal multiplier μ along a coordinate line in momentum space. The same holds for its first bias derivative if the coefficients depend smoothly on the uniform bias. On a simple dispersive vacuum branch, implicit differentiation makes ∂Φμ/μ algebraic in z. Its imaginary part on the unit circle is algebraic as well, by conjugating coefficients and replacing z by 1/z on the conjugate branch.

A nonzero constant fractional phase shift on an open interval would then make the chosen unwrapped phase, and hence log μ, algebraic there. This is impossible for a nonconstant algebraic μ. Locally invert μ at a point with nonzero derivative. The inverse is also algebraic, so log μ would satisfy a polynomial relation in μ and log μ. Continuing around zero repeatedly at a generic nonzero μ adds 2πi each time, giving infinitely many roots of a nonzero polynomial in its second argument. This contradiction needs only a local, nonconstant branch with fixed period in ticks. An identity on a momentum region would restrict to such a line. The axial family here also has λ a nonconstant Laurent polynomial in z.

This argument excludes exact nonzero proportionality for regular finite stencils with that vacuum clock. It gives no degree-dependent bound for arbitrary multicomponent stencils. It does not constrain an explicitly bias-dependent assignment of physical duration to a tick, an infinite-memory operator, a changing temporal period, a set of isolated sample frequencies, or a branch with no well-defined regular phase derivative.

## Numerical certification and replay

For exact tuning the amplitude ratio r=B/A solves 2+r−1/r+ln(r)/125=0. Then d=−ln(r)/250, η=d+√(1+d²), x(0)=1+η and C=25(η−r)−0.2. The certificate brackets the carrier and the largest magnetic root by bisection. It uses integer intervals at 84 decimal places with outward rounding at each operation. Positive logarithm and arctangent series after argument reduction have explicit remainder bounds. Node positions are fixed rational fractions of the measurement interval. A separate check repeats each selected bound at the printed decimal A, B and κ. The quoted downward-rounded values hold in both calculations. The asymptotic ellipse discussion assumes the exact critical tuning. Independently differentiating the four-step transfer by extrapolated finite differences checked the unfiltered response to within 1.9 × 10⁻⁹ relative at 18 representative settings.

See the [spatial protocol](protocol.md) and [temporal protocol](temporal.md). Run `python3 run.py`, `python3 temporal.py`, then `python3 verify.py` and `shasum -a 256 -c replay.sha256 protocol.sha256 temporal.sha256`. No external packages or data are required. The saved node sets and decimal bounds can be checked directly by verify.py after the first two files are present. Floating-point choices of candidate nodes and the auxiliary control values can vary across systems.
