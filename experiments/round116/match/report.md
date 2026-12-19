# How closely can one interaction match all clock frequencies?

The [positive edge interaction](../../round114/edges/report.md) has two linked observables. In a weak spatially uniform neutral field Φ, a forward harmonic of frequency ω and action I has fractional shift −γRΦ. In the same normalization the time-averaged source projected on the neutral mode is γR times the positive Floquet energy ωI. This follows by differentiating the four-step recurrence and projecting onto the conjugate vacuum solution, as in the [cell calculation](../../round111/envelope/report.md). This energy is defined on the chosen linear branch. It is not a conserved energy of arbitrary nonlinear states.

We changed only the interaction, keeping the vacuum dispersion fixed. Two different questions matter. Can a positive combination of longer paths make R nearly constant? Could a more general polynomial do better without making the local source negative?

## Two independent evaluations

For spatial stiffness λ, let a and b be the top-left entries in the one-step recurrence at the first two checker amplitudes. They equal 2+.04[f′(U)−λ]. The four entries are a,b,b,a. Set G = 2/[2+.04 f′(A)]. The neutral time weights are G,2−G,2−G,G. For the positive four-step angle θ,

    cos θ = 1 + [(ab)² − (a+b)²]/2,
    R = .08 λ [G(ab²−a−b)+(2−G)(a²b−a−b)] / (θ sin θ).

We used the original stored decimal carrier constants. The charged spectral interval runs from λ₀≈.215918 to C−λ₀≈14.290989. The first and last modes are checker partners. The [locality analysis](../locality/report.md) explains continuous coverage in the infinite-volume limit. The maximum uncorrected error sampled was 6.98%.

The second calculation propagates each complex eigenmode directly and measures its time-weighted source per action. For every interaction and all 28 modes the difference from the derivative prediction was below 4.4 × 10⁻¹³. A separate four-state calculation couples both parity branches, including the original logarithmic force and saturated response. Extrapolating opposite fields ±.01 and ±.005 to zero gave discrepancies below 2.7 × 10⁻⁸ in the normalized coefficient. These are infinitesimal tests, not errors at a finite field.

## What longer positive paths can do

Let Q=I−2L/C be the one-hop random walk and x=λ/C. Replace the weighted Laplacian in the interaction by a nonnegative combination of C(I−Qʲ)/(2j), j≥1. Each is a sum of positive edge differences. This multiplies R by a mixture of

    hⱼ(x) = [1−(1−2x)ʲ]/(2jx).

With weights summing to one the small-x stiffness is unchanged. A mixture of one and two steps gives 1−ax. The simple choice a=.04C/12 reduced maximum error to 1.884% and the [separate arithmetic check](../discrete/report.md) retained 400/400 products. The optimum normalized mixture is within .72050% to .72071% worst error, attained to this precision by a≈.059394. Allowing one common rescaling gives .68132% to .68153%, attained to this precision by a≈.066480 and scale 1.007078. Neither class can achieve .1%.

**Why longer paths cannot improve these bounds.** For j≥2 Taylor's formula gives

    (1−hⱼ(x))/x = 2(j−1) ∫₀¹ (1−t)(1−2xt)^(j−2) dt.

The right side is nonincreasing in x∈[0,1]. For j=2 it is constant. For j≥3 differentiate. The remaining integral has weight t(1−t). If the power is odd, pair t and 1−t. The two bases sum to 2−2x≥0, hence the pair of odd powers sums to a nonnegative number. This proves the claim including longer paths. A normalized mixture F must therefore lie below the chord from (0,1) to its value at the upper endpoint H/C.

For a free positive rescaling, use the chord through the two spectral endpoints instead. In the variable z=1−2x these endpoints are symmetric about zero. The sum defining jhⱼ is a sum of terms z^(2i)(1+z), with a possible final even power. Replacing each even power by its value at an endpoint can only increase the expression. The replacement is affine and exact at both endpoints, proving the chord bound for each j and thus the mixture.

If the desired worst error is E, at either endpoint F≤(1+E)/R and at an interior point F≥(1−E)/R. Inserting these inequalities into the respective chords yields lower bounds using λ≈12.590809 and 13.068492. The upper witness uses the actual two-step coefficients. The script certify.py brackets both ends of the spectral interval and subdivides the interval using the inherited decimal monotonicity enclosures for the trace, numerator and angle. The run used 93,595 and 103,335 accepted intervals. The result is conditional on the displayed decimal linear law, and on nonnegative mixtures of powers of this walk. It is not a lower bound for all graph interactions.

## A different local operator

Replace w in the interaction by F(L/C)w, keeping the edge squares and neutral filter. The response is now multiplied by F². We interpolate 1/√R in the charged interval using Chebyshev polynomials. On a separate grid of 100,001 points, degrees 8,16,32 gave maximum fractional errors .0044281, .0005525 and .00000630. These are sampled maxima. Longer polynomials enlarge the charged force reach to at most 2d+1 links for degree d (the neutral path can require d+2). Their signs are unrestricted. The squares still give a nonnegative integrated source and the original vacuum dispersion remains unchanged.

**Clock agreement did not fix motion.** At speed .68 the degree-32 signed longitudinal response for the two lower modes was −.01028 and −.04679, against +.07520 in the unit-speed lapse model. The [axial calculation](../../round107/lapse/report.md) depends on momentum curvature as well as rate. The spatial interaction was explicitly selected for the clock test. Neither the chosen coefficients nor their accuracy follows from arithmetic.

Run python3 run.py, python3 check.py and python3 certify.py. The first program reports numerical extrema. The second records source and phase residuals, with ray columns base, speed, branch, momentum, acceleration, target and moving lapse. The third verifies the two constrained interval bounds. The stored original_bounds.py contains the auxiliary spectral bounds from R108.
