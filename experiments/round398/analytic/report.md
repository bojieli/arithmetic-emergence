# Does the loss of static range survive the continuum limit?

Yes, for the prescribed linear, static source in infinite three-dimensional space. At distance 160 and mass parameter μ=1 the continuum inward gradient divided by the corresponding massless gradient is 4.14126×10⁻⁵⁴ for Gaussian width 8 and 9.42525×10⁻²² for width 16. Applying the original centered unit-step readout to the continuum fields gives 4.87627×10⁻⁵⁴ and 1.00163×10⁻²¹. Every value is far below the 10⁻¹⁰ reporting threshold of R388. A microscopic lattice can change the small residual or its sign. Screening already occurs in the continuum equation.

## Positive integral

Let ρσ be a unit normalized, isotropic Gaussian with per-axis standard deviation σ. Let φ solve (−Δ+μ²)φ=ρσ with φ vanishing at infinity. Write H=−4πr² ∂ᵣφ. The heat representation of the inverse operator convolves the source with a Gaussian of variance 2t. Differentiating the resulting Gaussian under the integral gives

    H(r,σ,μ) = √(2/π) r³ ∫₀^∞ v^(−5/2) exp[−μ²t−r²/(2v)] dt,
    v = σ²+2t.

Put y=r/√(2v) and x=r/(√2 σ). Then

    H = (4/√π) ∫₀ˣ y² exp[−y²−(μr)²/(4y²)+μ²σ²/2] dy.
    H₀ = erf(x) − (2x/√π) exp(−x²).

The measured ratio is H/H₀. In response.py the integral is rescaled by factoring out the largest exponential before quadrature. To compute centered differences the code integrates the positive gradient across the detector interval. This avoids subtracting nearly equal potential samples. The test also evaluates the derivative of the analytic Gaussian convolution

    4πrφ = exp(μ²σ²/2) [e^(−μr) Φ(r/σ−μσ) − e^(μr) Φ(−r/σ−μσ)],

where Φ is the normal cumulative distribution. We use log tail probabilities. For the two target cases the analytic and positive-integral evaluations differ by less than 5×10⁻¹⁴ relative.

## Two different asymptotic regimes

The exponential is largest at v=r/μ if that value lies above σ². For σ=8, r=160 and μ=1, extending the y integral to infinity gives

    H ≈ (1+μr) exp(μ²σ²/2−μr).

The omitted positive tail is less than 6.4×10⁻³³ of this value. To see this set b=x² and c=1−(μσ²/r)²>0. For y²=b+u the exponent decreases by at least cu. Bound √(b+u) above by √b+u/(2√b) and integrate the two terms against exp(−cu). This gives an absolute error at most (2/√π)e^(−b)[√b/c + 1/(2√b c²)].

At σ=16 the stationary point of the exponent lies outside the integration domain, since r<μσ². A finite amount of source density remains near the detector. Define P=√(2/π)r³σ^(−5)exp(−r²/(2σ²)). Then

    P/(μ²+5/σ²) ≤ H ≤ P/(μ²−r²/σ⁴).

For the lower bound use (1+2t/σ²)^(−5/2) ≥ exp(−5t/σ²) and drop the positive correction to the Gaussian exponent. For the upper bound the prefactor never increases and the correction r²t/[σ²(σ²+2t)] ≤ r²t/σ⁴. The resulting interval is [5.89624×10⁻²², 9.86487×10⁻²²]. For μ→∞ at fixed r and σ the two bounds imply H∼P/μ². At fixed μ and σ and sufficiently large r the exterior asymptotic instead applies. The point source ratio 161 exp(−160) ≈ 5.24×10⁻⁶⁸ substantially underestimates both finite-source responses.

At μ=1/256 the continuum ratios at 160 are 0.870225 and 0.871500. These remain below the 90% criterion even in the weak-screening case. The calculations concern a prescribed static Gaussian and a point detector. They do not measure transient wave impulses or the acceleration of material packets.

## Reproduction

Run bash run.sh. The columns in results.txt after the width, distance and mass are the analytic-gradient ratio, three centered-gradient ratios (steps 1, 1/2 and 1/4), and the relative discrepancy of the analytic derivative against the rescaled positive integral. The additional lines report independent bounds and the gradient of a unit source.

## Quantitative limit

The positive heat integral is strictly decreasing with μ≥0 at every positive r. Thus the 90% condition at 160 has a unique boundary for each width. Root finding gives μ≤0.00333021 for σ=8 and μ≤0.00334961 for σ=16. To pass both continuum tests the screening length 1/μ must be at least 300.28 sites. This finite-distance constraint still allows a nonzero mass.
