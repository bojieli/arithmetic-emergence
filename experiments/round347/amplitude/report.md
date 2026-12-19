# When is a bandwidth limit enough?

A fixed finite observation cannot reliably identify this rule family from a bandwidth restriction alone. Some control of the launch outside the observed region matters too. In the continuum calculation, bounding its absolute amplitude by one everywhere suffices. This differs from the earlier restriction on the sum of absolute spectral weights.

We keep R343's centered even launch in W, transverse grating, zero initial velocity, two charged pairs and two receivers at W=0 and 8. Each hypothesis may fit its own W profile shared across its harmonics and detectors. The origin at time zero fixes the normalization for each harmonic. We consider every real finite signed measure ν on [0,2] with

    F(W)=∫cos(kW)dν(k),   F(0)=1,   |F(W)|≤1 for all real W.

There is no common upper bound imposed on the spectral variation. Nonnegative probability spectra satisfy these assumptions. Some signed spectra from R343 exceed this amplitude limit, so the two classes are not nested.

## Numerical separation under a global amplitude bound

Using the 65 half-unit observations from t=0 to 32, the numerical lower estimate on the worst-case peak discrepancy across all 168 comparisons is 17.5056 millionths with calibrated receivers. With unknown nonnegative relative gain at W=8, common to both channels but allowed to differ between hypotheses, it is

    6.3520 × 10⁻⁶ min(1,2G),

where G is the larger of the two hypothetical gains. For per-reading uncertainty 10⁻⁶, G≥.158 suffices in this calculation. The gains are time independent. There is no uniform guarantee as both gains tend to zero. The global launch bound is a prior on the preparation and cannot itself be inferred from these receivers.

For the gain proof, divide both second-site outputs by twice the larger gain. The larger becomes .5 and the smaller varies over [0,.5]. A fixed linear combination of samples is affine in the smaller gain at fixed profile, so testing both endpoints with the same weights suffices. Check each ordering separately. The rescaling increases discrepancies by at most max(1,1/(2G)), yielding the displayed factor.

## Replacing spectral weights by spatial observations

Write D(k) for a weighted sum of the individual-frequency detector samples under a single rule. Its cosine expansion on [0,2] gives

    D(k)=c₀+Σₙ≥₁ cₙ cos(nπk/2),
    ∫ D dν = c₀+Σₙ≥₁ cₙ F(nπ/2) ≥ c₀−Σₙ≥₁|cₙ|.

The smooth function has absolutely summable coefficients by integration by parts and ν has finite variation, justifying interchange. Only the amplitude bound at the listed spatial sample points enters the inequality. Treating these unknown values as independent numbers in [−1,1] is conservative. Apply this inequality separately to the target and negative alternative, with one shared vector of temporal weights of absolute sum ≤1. The result lower-bounds the maximum observed difference.

We fit candidate weights by an LP using a discrete cosine transform. The pilot grid with 48 intervals left three unknown-gain cases inconclusive after verification. As documented in refine.md, we refit the pilot lower scores below 15 millionths with 192 intervals, retaining the best verified lower estimate per comparison. This is an adaptive search for inequalities on the same panel. No out-of-sample claim is made.

## Controlling the infinite series

Re-evaluate the weights with a type-I cosine transform on N=512 intervals. Each omitted mode aliases to one retained mode at those nodes. If the absolute tail beyond N is bounded by S, subtracting 2S from the discrete lower estimate covers aliasing and truncation. The tail estimate for an individual weighted function D is

    S ≤ Σ_{m=1,3,…,11} |D⁽ᵐ⁾(2)| (2/π)ᵐ⁺¹ /(m Nᵐ)
        + 2 ∥w∥₁ (1+4μT²) [2(cT+8)/(πN)]¹² N/11.

This follows from 12 integrations by parts, vanishing odd derivatives at zero, and the integral bound on the sum of n⁻ᵖ. The weights include detector scaling. For each cell eigenvalue λ the origin response is y=cos(t√(c²k²+a)) with a=μλ, μ=αK₀, c²=α(1+K₀). The analytic derivative bound for the remainder follows from

    y = cos(ckt) − at ∫₀ᵗ cos(cks) J₁(√(a(t²−s²)))/√(a(t²−s²)) ds.

This identity follows by expanding the entire functions in series. The Bessel quotient is bounded by 1/2 on the real axis, by its semicircle integral. The second site contributes an additional factor cos(8k), yielding the scale cT+8 by the product rule. For the endpoint derivatives we differentiate the equation

    k(a+c²k²)y″−ay′+t²c⁴k³y=0.

Independent Taylor propagation on the complex 25-site cell at the 513 grid frequencies and Cauchy differentiation around k=2 confirm the nine weakest final comparisons to within 2×10⁻¹⁰ in score. The computations include analytic tail bounds but no directed interval rounding. These numerical estimates remain subject to floating point arithmetic.

## Counterexample if both size constraints are dropped

For 01234 and 01214 the first six moments of the transverse cell Laplacian agree at each charged harmonic. The seventh differs. In super.py, exact integer evolution on the 125-state cell checks this by representing the two moments as (a±b√5)/2.

First consider an inadmissibly high pure frequency Ω=100. Expand cos(t√(c²Ω²+a)) in a at zero. On the circle |a|=ρ=40 its modulus is at most

    M=exp[Tρ/(cΩ+√(c²Ω²−ρ))].

Indeed the change in square root is bounded by rationalizing the difference, with the positive-real-part branch. The spectral support has 0≤a≤8μ. Moment cancellation and the Cauchy coefficient bound give a difference ≤2M(8μ/ρ)⁷/(1−8μ/ρ) < 1.573×10⁻⁷. The same bound holds at W=8 since the additional cosine factor has modulus at most one.

Now use the 12,501 Lobatto nodes kⱼ=1+cos(jπ/n) with n=12,500. Define the allowed signed spectrum by assigning each node the real Lagrange weight ℓⱼ(Ω). These weights sum to one. Linear superposition makes the response the polynomial extrapolation of the individual-frequency responses at Ω. The same derivative bound as above gives the following error in every channel at every time through 32,

    (1+4μT²)(44Ω)ⁿ⁺¹/(n+1)! < 10⁻²³⁹.

The formula uses cT+8<44 and the nodal product bound Ωⁿ⁺¹. Thus the admissible low-band profile, if its size is unrestricted, gives nearly indistinguishable histories even under continuous observation. Increasing Ω and then n yields arbitrarily small discrepancies. Exact noiseless equality is not asserted.

The cost is extreme. Outside the interpolation interval the signs of the Lagrange weights alternate. The sum of their magnitudes equals Tₙ(99), the Chebyshev polynomial value, because it interpolates those alternating signs. Long-interval mean square orthogonality of distinct cosines implies a global peak at least Tₙ(99)/√(2(n+1)), greater than 10²⁸⁷⁰⁵. This is an analytic construction with a logarithmic cost calculation, not a floating point simulation of such a field. It shows why a physical amplitude assumption matters without suggesting the example is realizable.

Run sh replay.sh for archived scores and the exact moment and analytic cost checks. FULL=1 sh replay.sh reruns numerical searches and direct checks with NumPy and SciPy.
