# How much does receiver calibration matter?

The second receiver still separates the finite rule family with unknown positive relative gain. The limit is whether its signal is strong enough relative to noise. This is a numerical result for the linear continuum experiment with independent W profiles, two charged harmonic pairs and 168 comparisons. The launch has zero velocity and a specified transverse grating. The two sites are W=0 and 8 with common timing and the same transverse cell. Profiles are even, have bandwidth at most 2, net spectral mass one and total variation at most two. Each rule must use a common W profile across harmonics and receivers. Each origin harmonic is normalized by its own initial value. At W=8 the unknown scalar gain is common to both harmonics.

Let G be the larger of the two hypothetical relative gains. Across all permitted profiles, gain assignments, alternatives and pair permutations, the numerical lower estimate for the peak absolute discrepancy on 65 equally spaced time readings from 0 to 32 is

    6.7969 × 10⁻⁶ min(1, 2G).

Thus for normalized errors bounded by 10⁻⁶ per reading, a relative gain of at least .148 in either hypothesis suffices for separation from the other. The decoder need not know which gain is larger. The guarantee applies to every possible pair of hypotheses obeying this condition. The number .148 is a sufficient floor and is not claimed optimal. If the true receiver gain is tiny, the result does not distinguish it from all other tiny gains.

A conservative drift calculation permits independent fractional changes of up to 10⁻⁵ at each time and harmonic about each constant gain. The corresponding lower estimate is 2.1528 × 10⁻⁶ min(1,2G). It suffices that G≥.5. Twice that fractional drift is inconclusive using these same weights. An additive offset, timing error or unrelated per-harmonic gains require different tests.

## Why no upper gain limit is needed

At each frequency the origin trace is a cell spectral average of cos(t√(c²k²+μλ)), with c²=α(1+K₀) and μ=αK₀. Multiply the second trace by cos(8k). This follows from the even launch. For any signed linear combination D(k) of samples, its minimum over signed spectra of mass one and variation ≤2 is

    L(D)=1.5 min D − 0.5 max D.

This follows by writing each spectrum as the difference of masses 1.5 and .5, allowing cancellation. For independent profiles the two sides of a comparison can minimize their scores separately.

First we granted both gains the range [.5,2]. In the analysis only, divide both second-site predictions by twice the gain assigned to the alternative. This operation contracts the maximum absolute difference. It fixes that gain to .5 and puts the target gain at .5 times a ratio in [.25,4]. With fixed profile and dual weights the score depends affinely on this ratio, so the worst case is an endpoint. A lower estimate using both endpoints across the panel was 6.7106 millionths. The archived calculations show the weights still useful when the ratio tends to zero.

This motivated the separate extension in supplement.md. Divide the second-site predictions by twice the larger gain G instead. Now the remaining ratio r lies in [0,1]. Compute weights w with sum of absolute values ≤1 independently for each comparison and each ordering. Let Aᵣ be the single-frequency vector for the rule with smaller gain now scaled to .5r, and B for the other now scaled to .5. For the rescaled discrepancy a lower bound is

    min{L(wᵀA₀), L(wᵀA₁)} + L(−wᵀB).

Both endpoints use the same w. An LP using the convex hull of the endpoint profiles supplies candidate weights. We check the displayed inequality on every frequency afterwards. The original discrepancy is at least the rescaled bound times min(1,2G), since the rescaling has operator norm max(1,1/(2G)). The two orderings had minimum scores of 6.79695 and 6.85915 millionths over 168 comparisons each.

## Drift and a negative control

Let M_A(k) and M_B(k) be the second-site columns before gain, including cos(8k), and let b_X=maxₖ Σⱼ |wⱼ M_Xⱼ(k)| using just second-site weights. A fractional drift of size δ changes the weighted score by at most δ(b_A+b_B) after rescaling. Each gain is now at most .5 and the spectral variation at most two. This is a simultaneous worst-case bound, with no distributional assumptions. The threshold results minimize the corrected score across all 336 tests.

If both gains can approach zero there is no uniform separation at this noise level. Take the R341 common nonnegative origin-only witness with origin discrepancy ≤0.848 millionths. Both second-site normalized responses have magnitude ≤1 before gain, since both the launch spectrum and the cell spectral weights are probability measures. Choosing both gains ≤10⁻⁶ therefore makes their difference ≤2×10⁻⁶ even with continuous monitoring. Their midpoint is admissible under either hypothesis.

## Computation and checks

Use the R338 degree-12 Lobatto interpolation on frequency intervals of width .04. The Bernstein coefficients enclose the interpolating polynomial. For order m the frequency derivative of each unscaled component is bounded by (1+4μT²)(cT+8)ᵐ, T=32. This follows from the cosine shift identity in R338, with the additional factor cos(8k) treated by the product rule. The interpolation allowance per unscaled component is therefore (1+4μT²)(.04(cT+8))¹³ 2⁻²³/13!, multiplied by the spectral variation and applicable gain bounds for each term. For the drift calculation we bound the absolute sum by the maximum over Bernstein coefficient indices of the corresponding weighted absolute sum, plus its remainder. There is no interval certificate for floating point operations.

Independent Taylor propagation of a 25-site complex cell checked the weakest four comparisons in the first experiment and three in each direction in the extension at 141 frequencies, including 60 additional interior points. All sampled dual values met the reported lower estimates. No neural or statistical classifier is trained.

Run sh replay.sh to check archives and recompute the aggregate thresholds. FULL=1 sh replay.sh runs the optimizations and independent checks using NumPy and SciPy. The remote extension's data completed successfully. Temporary-file cleanup initially retained a protocol copy, which was removed after digest verification. The JSON was validated before archiving.
