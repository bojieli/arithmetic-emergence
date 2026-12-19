# Refining the lattice preserves the mass-dependent loss of range

On a periodic domain of physical length 4096, the massless force at distance 160 approaches 0.9997492 times 1/(4πD²) for either Gaussian width. The smallest nonzero mass in the original scan, μ=1/256, retains 87.0443% and 87.1719% of the massless force for widths 8 and 16. The infinite-volume continuum values are 87.0225% and 87.1500%. At μ=1/32 the free-space values fall to 4.1711% and 4.5811%. At μ=1 the lattice response at this distance lies below the 10⁻¹⁰ reporting threshold. The analytic continuum ratios at μ=1 are 4.14×10⁻⁵⁴ and 9.43×10⁻²². The underlying force at such small magnitudes cannot be resolved from roundoff in the periodic Fourier calculation.

For a free-space source of width 8, preserving 90% at distance 160 requires μ≤0.00333021. For width 16 the threshold is 0.00334961. Thus a positive mass smaller than the first tested one can pass this finite-distance requirement. Passing at one distance would not establish long-range inverse-square attraction for arbitrarily large distances.

## Scaling and normalization

Use the linear neutral sector of the canonical rule. Fix physical length L, source standard deviation σ, mass μ and distance D. Set q=kh with k=2πj/L. The one-axis squared frequency is

    v = 4 sin²(5q/2)
    λₕ(k) = Σⱼ aⱼ[1−cos(dⱼq)]/312500 + (v/25 + v²/300)/h².

The signed weights and distances are those of R388. For stable small-q evaluation, test.py uses the R396 exact factorization of the first term and checks agreement against the cosine sum. At fixed k the first term is O(h⁸k⁸). The second equals k²−(625/90)h⁴k⁶+O(h⁶k⁸). The continuum comparison uses λ₀(k)=k². Lengths are 1024, 2048 and 4096. Every length is sampled at h=1, 1/2, 1/4, 1/8 and 1/16.

The resolvent is the time integral of exp[−t(μ²+Σ λₕ)]. Each axis contributes an independent Fourier sum. With A(t,k)=exp[−tλₕ(k)−σ²k²/2]/L, the inward force is

    ∫₀^∞ exp(−μ²t) [Σₖ A(t,k)]² [Σₖ A(t,k) b(k) sin(kD)] dt.

The centered derivative uses b(k)=sin(kh)/h, while the spectral derivative uses b(k)=k. Both remove the constant mode of the periodic potential. At zero mass this is equivalent to compensating the mean source. A dimensional force is recovered by dividing the normalized output by 4πD². Each ratio in values.csv uses the matching massless result for the same operator, derivative, box and width.

The sums truncate at |k|σ≥12 and use blocks of 128 time nodes, avoiding any three-dimensional grid allocation. A second run increases the cutoff to 14. The Gaussian suppression at 12 is exp(−72). The periodic limits are calculated at fixed box size before comparison to free space. The code uses h=0 to label the continuum.

## Independent continuum and numerical checks

In free space the Gaussian convolution gives the normalized force

    4/√π ∫₀^{D/(√2σ)} y² exp[−y²−μ²(D²/(4y²)−σ²/2)] dy.

This follows by substituting y=D/(2√(t+σ²/2)) in the continuum heat integral. The integrand is positive and decreases strictly with μ>0 away from the integration endpoint. This establishes uniqueness of the 90% threshold. verify.py evaluates a separate closed form with complementary error functions. The largest relative difference above 10⁻⁹⁵ is 2.22×10⁻¹³. For L=1024 a direct Fourier sum with the original cosine operator, no time quadrature and one transverse plane at a time agrees within 1.57×10⁻¹¹ in normalized absolute units over 128 comparisons.

For L=4096 the largest absolute spatial error over both widths, ten masses and four distances, relative to the periodic continuum in units of 1/(4πD²), falls from 9.62×10⁻⁵ at h=1 to 1.51×10⁻⁹ at h=1/16 with the spectral derivative. The last halving reduces it by a factor of about 16. For a centered difference it falls from 3.41×10⁻⁴ to 9.56×10⁻⁷, a factor of about four in the last halving. The physical force operator resolves at fourth order while the one-site derivative limits this measurement to second order.

Halving the log step from .10 to .05 changes outputs by at most 1.12×10⁻¹⁵. Extending the mode cutoff changes them by at most 2.23×10⁻¹⁶. The maximum finite-volume discrepancy between the periodic and free-space continuum is much larger at 0.06291, 0.007017 and 0.0008513 for the three increasing lengths. These comparisons are numerical diagnostics rather than strict error bounds.

This is a prescribed, static, weak source. The calculation tests the range of the linear transfer operator. It does not measure moving bodies, clock rates or light deflection. Run bash run.sh to reproduce the full scan and checks on cloudml.
