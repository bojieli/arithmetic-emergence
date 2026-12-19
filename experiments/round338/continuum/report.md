# Exact identifiability and a small numerical margin coexist

All 168 assignments comparing the target rule to alternatives are distinguishable with exact observations and a common bounded-band profile. Yet at bandwidth K=2 there is a profile for which **every real time from 0 to 32** in both charged pairs agrees within 0.848 millionths between 01234 and 01214. An error of half that size in each normalized trace could make the observations coincide. Finer time sampling of that interval cannot overcome this particular uncertainty.

This is a continuum calculation for a transverse grating with zero initial velocity. A W profile F is shared between both rules and pairs, with F(0)=1. Its spectrum is a probability measure on [0,K]. Spatially extended cosine sums are admitted. This result does not address arbitrary localized launches or sensors with unknown calibration.

## Exact argument

Write μ=αK₀, c²=α(1+K₀), α=1.0000092692679048 and K₀=0.20890894205034952. In the 5×5 transverse cell, an x edge preserves the counter and a y edge adds f(x) mod 5. At harmonic r the latter contributes phase exp(2πir f(x)/5). Let L be the cell Laplacian and M its spectral probability measure at the origin. At fixed W frequency k the measured trace is

    Y(t,k)=∫ cos(t√(c²k²+μλ)) dM(λ).

The full trace averages this over k. The neutral trace is common. For the two nontrivial pairs, powers of the 125-state integer Laplacian give exact moments ∫λⁿdM(λ). If pⱼ is the return coefficient to counter j, reflection gives p₁=p₄, p₂=p₃. The two moments are (2p₀−p₁−p₂ ± √5(p₁−p₂))/2. Equality reduces to two integer comparisons. The first different moments occur at orders 4, 6 and 7 for 139, 27 and 2 of the assignments, respectively.

At the first difference n all lower moments cancel in the binomial expansion of (c²k²+μλ)ⁿ. Thus for either compared pair with unequal moments the leading difference is

    (−μ)ⁿ ΔMₙ t²ⁿ/(2n)!.

It is independent of k. Compact frequency support justifies termwise integration. For E=c²K²+8μ the remainder is at most 2 Eⁿ⁺¹ t²ⁿ⁺²/(2n+2)!, since the cell eigenvalues lie in [0,8]. Choosing a sufficiently small common positive t makes this less than half the leading magnitude. This proves a strictly positive uniform distance for finite K. It does not show the margin is measurable.

## Numerical distance bounds

Minimize the larger peak discrepancy across the two traces, permitting the 168 assignments and every common probability spectrum. At K=.5 the numerical bounds are 0.0418749 to 0.0422410. At K=1 they are 0.0006652 to 0.0006790. At K=2 they are 7.391×10⁻⁷ to 8.471×10⁻⁷. These are numerical envelopes rounded out for display. The upper witnesses use 01214 without swapping and need not be the unique minimizers. The K=2 witness has −F″(0)=2.4423 and relative mean gradient energy 2.4975, close to the finite-grid d=8 values 2.3862 and 2.4696 in R336. Its peak frequency is 2. This example does not require frequencies diverging with resolution.

For each assignment a sum of differences sampled at quarter-unit intervals, with coefficient ℓ¹ norm ≤1, lower-bounds the peak discrepancy whenever the sum stays positive. Its minimum over all k also bounds any probability mixture. To find these weights we solve an LP on a subset of Bernstein coefficients and explicitly take the minimum over **all** coefficients afterwards. For feasible upper bounds we separately optimize nonnegative weights on frequencies spaced by .025 using eighth-unit times, then bound the true continuous peak by polynomial interpolation. Only the four weakest lower bounds at each K need upper witnesses. Each of the other assignments still contributes its own lower bound to the global minimum.

## Interpolation and independent checks

On intervals of length h=.05 in frequency or .125 in time, interpolate degree n=12 at mapped Chebyshev–Lobatto nodes. The Bernstein coefficients enclose the polynomial by convexity. The nodal product on [0,1] is bounded by 2¹⁻²ⁿ, using (x²−1)Uₙ₋₁(x) on [−1,1]. Multiply this by hⁿ⁺¹/(n+1)! and the supremum of derivative n+1 for the interpolation error.

For frequency derivatives one may expand both sides in powers of t to verify

    cos(t√(ω²+a)) = cos(ωt) − at ∫₀ᵗ cos(ωs) J₁(√(a(t²−s²)))/√(a(t²−s²)) ds.

The ratio extends to 1/2 at zero. Its absolute value is at most 1/2 by its semicircle Fourier representation. Thus for a difference of two traces and T=32 the frequency derivative of order m is bounded by (2+8μT²)(cT)ᵐ. Time derivatives obey 2 Eᵐᐟ². The analytic remainder allowances are below 5.11×10⁻¹¹ and 1.73×10⁻²³ respectively and are included in the reported calculations. Floating point roundoff is separate. The LP and interpolation are numerical, without interval arithmetic.

Independent Taylor propagation of the full complex 25-site cell without diagonalization checks the four selected comparisons per K on the frequency grid and 51 extra interior points, at times spaced by .125. The maximum disagreement with spectral calculation is 2.14×10⁻¹⁴. This checks the dynamics and sampled dual and primal values. The analytic proof of a nonzero margin does not depend on that numerical check.

Run sh replay.sh for a standard-library replay of the exact moments and score checks. FULL=1 sh replay.sh reruns all optimizations and independent propagation with NumPy and SciPy in a temporary directory.
