# The cost of an unresolved localized launch

A smooth pulse can make the two-receiver test fail even with peak amplitude one and no large distant field. For an explicit W-localized bump of radius 20, changing its carrier from zero to eight lowers the peak discrepancy between 01234 and 01214 from 0.352 to below 0.109 millionths. The bound covers every real time through 32 and both charged pairs at the two calibrated receivers. The corresponding upper estimate against 01414 is 0.182 millionths. A measurement error of one millionth per reading admits midpoint ambiguity in both cases.

This does not contradict R347. That calculation required a physical bandwidth cutoff of two, whereas this bump uses a much higher carrier. Nor does the result show every detector placement fails. The two receivers are at W=0 and 8, and the pulse continues moving beyond them. Localization is longitudinal. The fixed repeated grating remains in the two transverse directions.

## A necessary gradient cost

Instead of specifying a global band limit or a global bound on spectral weights, let the initial W field be any even, locally H¹ function F with F(0)=1. Keep zero initial velocity and a common shape for the harmonics in each hypothesis. The observations depend only on |W|≤8+cT<44 by finite propagation speed. Define

    E(F) = (∫₀⁴⁴ |F′(s)|² ds)¹ᐟ².

This is a one-sided gradient norm in model units. Its square contributes to a gradient energy. It does not account for all energy in the five-state dynamics.

For 65 half-unit samples, the numerical lower estimate of the E required for ambiguity is 1.5258 when the two hypotheses receive the same profile. If they independently fit profiles, at least one must have E at least 0.9740 according to these estimates. These minima run over all 168 comparisons with the fixed target and both pair assignments. The bounds need not be optimal and do not imply that every larger gradient can create an ambiguity.

To derive the test, set u=F′ and write F(W)=1+∫₀^|W|u(s) ds. The one-dimensional Klein–Gordon response at a fixed transverse eigenvalue λ uses a symmetric measure on propagation distance x. It has point masses 1/2 at ±ct and signed interior density

    −at J₁(z)/(2cz),   z=√[a(t²−x²/c²)],   a=μλ.

Here c²=α(1+K₀), μ=αK₀ and the Bessel quotient at zero is 1/2. This measure follows from the cosine shift identity by testing on cos(kW). Average it over the initial cell spectral measure. With P(y) the measure of x≥y, the response at W=w is

    b + ∫₀⁴⁴ H(s) u(s) ds,   H(s)=P(s−w)+P(s+w),

where b is the total mass and the second term in H uses reflection symmetry. Use one row for each time, site and harmonic. For any signed vector v, if the two profiles can match all readings within ε=2×10⁻⁶ then

    vᵀ(b_A−b_B)−ε∥v∥₁ ≤ E(F) ∥(H_A−H_B)ᵀv∥₂

for a common profile. With separate launches replace the right side by the larger E times ∥H_Aᵀv∥₂+∥H_Bᵀv∥₂. Both inequalities follow directly from Cauchy–Schwarz. The lower estimates search directions by regularized inverses of Gram matrices. They depend only on the evaluated inequality, not the optimality of that search.

We integrate separately between all causal endpoints. Increasing the Chebyshev degree from 96 to 128 and the Gauss–Legendre order from 6 to 12 changed individual bounds by at most 1.50×10⁻⁸. Origin and displaced-site responses for three test cosines at every rule and harmonic agreed with direct dispersion to 1.51×10⁻¹⁴. These are numerical convergence checks without interval rounding.

## Smooth compact launches

For |W|<R use

    F(W)=exp[1−1/(1−(W/R)²)] cos(Ω W),

and zero elsewhere. We tested 28 combinations of R and Ω against two alternatives using direct integration of the difference of the two causal measures. The common endpoint contributions cancel. The discrepancy changed by at most 1.53×10⁻¹¹ across all sampled responses when spatial resolution doubled from 32 to 64 points per unit. Those pilot results cover only the tested times.

At radius 20 the gradient norms for carriers 0, 4 and 8 are 0.275, 8.872 and 17.740 respectively. For the 01214 comparison the calibrated peak differences are approximately 0.352, 1.40×10⁻⁵ and 1.08×10⁻⁷. A carrier above two is not by itself a criterion for failure. The unmodulated pulse falls safely below the gradient costs estimated for either type of fit. The ambiguous high-carrier example costs much more than those necessary minima.

## Independent continuous-time check

After the pilot we selected R=20 and Ω=8 and controls Ω=0,4 for a second solver. Periodize the pulse on side L=120. Its other copies cannot enter the observation domain. Use N=2¹⁸ spatial Fourier samples and an analytic bound on the true Fourier tail beyond Nyquist. For the envelope B(z)=exp(1−1/(1−z²)) let Q=1−z² and write B⁽ᵐ⁾=Pₘ B/Q²ᵐ. Then P₀=1 and

    Pₘ₊₁=Q²P′ₘ+(4mzQ−2z)Pₘ.

For m=6 the spatial envelope derivative is bounded by M=e∥Pₘ∥₁(2m/e)²ᵐ/Rᵐ using the absolute sum of polynomial coefficients. Integration by parts after shifting by the carrier bounds the sum of omitted absolute cosine coefficients by

    (4R/L) M [L/(2π)] (πN/L−Ω)¹⁻ᵐ/(m−1).

Allow twice this tail for aliasing and add the discarded computed coefficients. Each model has unit response bound per Fourier mode so the difference costs another factor two. For the retained modes up to frequency 40, use degree-12 Lobatto interpolation over time intervals of length 1/32, bounding each interpolant by its Bernstein coefficients and adding the analytic derivative remainder. The initial cutoff-20 and width-1/16 calculation also found ambiguity. The narrower calculation includes the final sample t=32 in its separate grid comparison. Its grid maxima agree with direct causal integration within 10⁻¹⁰. These estimates include truncation bounds and remain subject to floating point error.

Run sh replay.sh for archived scoring. FULL=1 sh replay.sh reruns the searches, quadrature and independent spectral checks using NumPy and SciPy.
