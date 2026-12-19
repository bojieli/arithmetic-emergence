# Equal weak shifts coexist with an unstable band

**The modified interaction gives every fixed, finite-energy mode the same fractional frequency shift to first order in a weak uniform field in the continuum limit. At finite field strength a residual difference survives. The original logarithmic force also creates a narrow interval of exponentially growing waves for every sufficiently small nonzero mean at fixed lattice spacing.**

## What changed?

[The previous spectrum](../../round117/species/report.md) had one massless wave and 624 other real components. Two oscillations at the same rest frequency had different field responses. The interaction shifted the frequency of a wave with nontrivial counter dependence while a counter-independent one had zero first-order response.

Let P average over the five counter positions, Q = I−P, L be the positive spatial Laplacian and C its checker eigenvalue. Define T = I−L/C and S = TPu. The new potential uses spatial differences of v = Qu+S. It also changes the saturation scale with the physical step ε,

    ΔV = −γ Σᵢ bε(Sᵢ) Mᵢ(v),   bε(S) = S/√(ε²+S²),
    Mᵢ(v) = ½ Σⱼ Kᵢⱼ(vᵢ−vⱼ)²,    γ = .001.

These are deliberate changes of law. The carrier and the [short and fifth-link scaling](../../round117/species/protocol.md) are unchanged. A uniform mean of size εφ defines the applied field φ. A small uniform source holds the periodic reference when needed. This test concerns a linear probe on that background.

## What agrees at zero bias?

Write H for the measured angular frequency. At each fixed macroscopic momentum with positive vacuum frequency, the normalized derivative obeys

    −(∂φ H)/(γH) → 1.00000617946    at φ = 0 as ε → 0.

At equal spatial eigenvalue λ the ratio of neutral to charged derivatives is exactly (1−λ/C)² for isolated modes. This tends to one because λ scales as ε². For the massless wave the zero-frequency point itself has no fractional response. Differentiating at nonzero momentum first gives the same limit as momentum tends to zero.

We tested 625 components at rest and at four momentum magnitudes along an axis and an oblique direction. The largest relative deviation from the common limit was 62.31% at ε=1, .3731% at 1/16, .00584% at 1/128 and .00000570% at 1/4096. For the equal-frequency pair at rest the discrepancy fell from 3.94% to 2.37 parts per billion. The common derivative excludes the resonance itself. For high spatial eigenvalues the filter remains important. At λ=C/2 the neutral derivative is one quarter of the charged value.

## What survives at finite bias?

The limiting squared frequency has the form

    H² = α(φ)[κ₀ℓ + (1+κ₀)|p|²] + β(φ)φ²,

where ℓ is a fast spatial eigenvalue. The coefficient α is shared. The coefficient β depends on how the probe mixes with the rapidly alternating checker. For a neutral wave β ≈ .0001189011. For a charged wave at φ = +1 it is .0001144888 and at φ = −1 it is .0001243214. For the matched pair these differences shift the charged-to-neutral frequency ratio by −7.65 and +9.37 parts per million respectively, even as ε tends to zero.

The wave that was massless in vacuum acquires a gap of .01090418 |φ|. At momentum .02 and φ = .1, its frequency shift even under reversal of the field is about .123%, over ten times the odd shift. This is why a differential test at zero bias cannot establish a common time rescaling at finite bias.

## Why the original background is unstable

The checker pairs spatial eigenvalues λ and C−λ. Their four-tick trace roots cross at λ ≈ .0003057093. A nonzero mean mixes the two waves through the logarithmic on-site force. The [sign calculation](methods.md) proves that for each fixed ε and sufficiently small nonzero φ, some neutral momenta grow exponentially on the infinite lattice. The result survives turning off the new interaction.

To leading order in |φ| the unstable interval in λ has half-width .00024239 ε|φ|. The maximum growth exponent per unit macroscopic time is .00344651 |φ|. At ε = 1/128 and φ = .1 we found a neutral instability at momentum 2.036 with growth exponent .00034465. A compatible finite periodic mode also lies inside this interval.

The resonant momentum increases approximately as .0159/ε. Any fixed bounded range of macroscopic momenta eventually avoids it as the spacing shrinks. That observation leaves open how nonlinear evolution might populate these shorter wavelengths. A change that only rescales the diagonal stiffness can move the crossing while leaving the instability mechanism intact.

[Proof and numerical methods](methods.md) · [Primary plan](protocol.md) · [Resonance test](resonance.md) · [Finite-field limit](limit.md)
