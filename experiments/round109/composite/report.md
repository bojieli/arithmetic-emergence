# Two-tick multiplication with composite counters and reciprocal energy coupling

**The interaction at γ = .001 supports a two-tick modular product on every odd counter size p ≥ 7, with a family of coherent preparations.** The two charges in the original five-state experiment do not generalize directly. Here the first sender selects a column, while the second selects a frequency around the counter. The same wave equation evolves all inputs, including zero. The preparation, number of counters and cost of a transverse sum remain external resources.

With 27 counters, for example, two nonzero residues can multiply to zero. The derivation never divides by an operand. A separate issue arises when the second operand itself is zero. The new interaction then generates a signal opposite in sign to the local nonlinear response. Their near cancellation accounted for all primary missed readings. Changing the axial period modified the balance and a detector that suppresses both single-input signals improved numerical stability.

## What changes from the five-state law?

Use the [reciprocal interaction](../../round107/arithmetic/report.md) with the same coefficients and the same undriven alternating carrier. Let L be the positive weighted Laplacian with short links of weight κ = .20890894205034952 and fifth powers of the same generators of weight one. Each positive short Y step adds qx to z modulo p. The fifth step therefore adds 5qx, which generally matters once p differs from five. Define P as the average over the p counters, v = u−Pu, C = 12(1+κ), T = I−L/C and S = TPu. The squared time step is τ = .04. The centered second difference divided by τ is

    −Lu + F(u) + γ [TP(v ⋅ Lv) + S ⋅ Lv + L(S ⋅ v)],
    F(u) = −u + .1 u log(max(u²,10⁻¹⁰⁰)),    γ = .001.

The checkerboard sign σ = (−1)^(x+y+w) changes on every edge. Both initial background slices have value σU, U ≈ 84.79318771573914. The positive carrier amplitude on tick one is V ≈ 35.20998364864988. The extra potential is unchanged. P now averages a different number of values. This is a common family of equations, not a demonstration that a single five-counter state can represent unbounded integers.

The previous two harmonics required the counter charges c₁,c₂ to obey 2c₁−c₂ = c₁+2c₂ = 0 modulo p. Hence 5c₁ = 0. Even when p has a factor five, that construction sees at most an order-five phase. Also, there are only finitely many axial offsets attainable by two Y edges. Encoding every larger residue by separation alone cannot work at fixed time.

## Encoding with fixed separation

Set the visible x,y,w periods to 20p,20,N respectively with N divisible by 40. Put θ = 2πw/N, δ = 2π/p and f(z) = 1_{z=0} − 1/p, so f has zero mean. Use amplitude e and add the following inputs on the current slice only.

* At y = 8 and x congruent to a modulo p, A writes e f(z) cos(4θ).
* At y = 10 and every x, B writes e cos(5θ + bδz).

A uses only a, and B uses only b with no x dependence. No multiplication of the two operands occurs during preparation. A single counter impulse with its mean removed contains every nontrivial counter harmonic.

Measure Z₃ and Z₁₃, twice the Fourier coefficients with negative exponential convention of the counter average summed over x,y. The receiver uses the first tick through two on which both magnitudes exceed 10⁻¹⁰. It computes

    Φ = 13 arg(−Z₃) − 3 arg(−Z₁₃),
    answer = (−32)⁻¹ round(p Φ / 2π) modulo p.

The inverse exists for all odd p. The factors 13 and 3 remove an unknown common axial translation. Independently changing the two launch phases by α,β changes the leading angle by 20α−16β. The launch phases are controlled in the experiments.

A lone A launch has axial period N/4 and B has period N/5. Both periods are even and preserve the carrier. Their contributions are absent from both bins. On the launch slice neither sender is within one link of the other. The only term of the reciprocal acceleration with a nonzero counter mean is TP(v ⋅ Lv). It cannot include a cross term at this tick. Hence both observed harmonics vanish through tick one even though the microscopic force has range two. With b = 0 a *charged* cross term is already possible then.

## Nonzero b

At tick one the charged waves can meet only on y = 9 at the selected x values. Both have crossed a single short edge. Translating the summation variable to z−qx gives the two waves

    r f(z) cos(4θ),     r cos(5θ + bδ(z+2qx)),     r = τκe.

The initial counter mean vanishes and the first reciprocal contribution is neutral. At the contact the added neutral displacement is

    D = τγκ e² [d_A (p−1) cos²(4θ)/p² + d_B/2]/C,
    d_A = 6(1+κ) − 2κ cos(8π/N) − 2 cos(40π/N),
    d_B = 4(1+κ) − 2κ cos(10π/N) − 2 cos(50π/N).

These factors follow by applying L at the original columns, then using the short link from T. Counter averaging the B square gives one half since 2b is nonzero modulo odd p.

The explicit neutral reciprocal term on the second update has no projection into either target. To see this, at tick one the charged part consists of linear waves plus local distortions at the original writing sites. Two distorted source columns cannot meet in the one-edge quadratic form v ⋅ Lv. For an A distortion paired with a linear B wave, averaging x and x+p cancels the even powers because the background flips sign. An odd A harmonic combined with ±5 is ±1 modulo eight. Neither signed target is ±1 there. A B distortion with a linear A wave gives ±4 modulo five, also missing both signed targets. The same exclusion covers the two linear waves. The outer T is diagonal after transverse averaging. This argument uses N divisible by 40.

It remains to project the on-site logarithm. After averaging the two checker signs, its odd remainder beyond the linear term begins with −t³/(30V²) for total deviation t. In the cubic expansion, only the product of the square of the first wave and one copy of the second reaches 3 and 13. Terms involving D are excluded by their frequencies or their counter average. For every b ≠ 0,

    mean_z [ f(z)² exp(i bδz) ] = (p−2)/p².

For the 20 selected x values this yields

    h = 20 τ (τκ)³/(40 V²),
    H = h e³ (p−2)/p²,
    Z₃ ≈ −H exp(−2i qabδ),       Z₁₃ ≈ −H exp(+2i qabδ).

Thus Φ ≈ −32qabδ. Reversing the twist reverses the predicted answer. With zero twist it is zero. This calculation needs no inverse of b.

For an explicit error bound let M = (2−1/p)r + max D. The terms of degrees five and above in the parity-averaged logarithm perturb each coefficient by at most

    R = 40 τ × .01 M⁵ / [ V⁴ (1−M²/V²) ],    for M < V.

This follows by majorizing the absolutely convergent odd Taylor series by a geometric series. The phase error is then at most 16 arcsin(R/H) for R < H. At N = 80 and e = 12, this bound for p = 27 is .08877 radians, below π/27. It also suffices at the four smaller primary moduli. The separate reduced calculation uses terms through degree 13 at the small contact amplitudes, whose omitted terms are negligible at the quoted precision.

## Why b = 0 is different

B is now uniform over the counter. S from B multiplies the charged Laplacian of A at the first overlap, giving an extra charged component J at y = 9 in addition to the ordinary transmitted waves.

    J = −τγκ² e² f(z) cos(4θ) cos(5θ)/C.

Its counter mean is zero. On the next update, J interacts with A through the reciprocal potential. This term is order γ²e³ and can compete with the order-e³ on-site interaction. Its size depends on the axial wavelengths.

Write λₖ = 4κ sin²(πk/N) + 4 sin²(5πk/N), and d₀ = 2 + τ(F′(U)−d_A). With k = 3,13 use j = 1,9 respectively. J has precisely those two harmonics. The leading common form is

    Zₖ = e³ (p−1)/p² [gₖ − h] + higher orders,
    gₖ = (20 τγ/4)(1−λₖ/C)(τγκ²/C)
         × [2κd₀ − (8(1+κ)+λ₄+λⱼ)τκ].

The local cubic term supplies −h. To obtain gₖ, expand the remaining neutral term to first order in J. The two products J ⋅ Lv_A and v_A ⋅ LJ give equal transverse contributions after spatial summation. At the contact the transverse Laplacian of the A wave contains 4(1+κ) times its contact value minus κ times its source value. The two axial Laplacians supply λ₄ and λⱼ separately. The outer T contributes 1−λₖ/C. The script zero.py also retains the source's higher nonlinear distortion and computes the parity-averaged on-site force.

At N = 80 the leading coefficients g₃−h and g₁₃−h are approximately 4.3044 × 10⁻¹² and 3.4223 × 10⁻¹². Both are positive. The signs can be bounded without relying on those rounded numbers. With .2089 < κ < .209, F′(U) > 0, V > 35 and π < 22/7, one obtains λ₃,λ₁₃ < 1.61 and the square bracket above exceeds .51. Rational evaluation in leading.py gives gₖ > 1.09 × 10⁻¹¹ and h < 9.6 × 10⁻¹². Reflection in w makes the coefficients real. The equal positive signs give a zero reading because the phase weights differ by an even integer.

### What is proved for larger moduli?

For each fixed odd p ≥ 7, the nonzero leading coefficients above and analyticity near the two nonzero carrier samples guarantee the phase classification at N = 80 for sufficiently small positive e. There are only finitely many operand pairs at a given p. In exact arithmetic a common number of repetitions of the 2p cell in x can raise both summed magnitudes above the fixed threshold without changing either phase. This is an existence argument with a detector that sums over the enlarged volume. It does not supply a uniform amplitude, volume or noise guarantee.

## Full numerical tests

The first set used N = 40 and e = 10. All 426 primary nonzero-b records passed, including p = 9 with twists 1,−1,0 and p = 15 with twist 1. All 42 zero-b records fell below threshold. All 88 omissions were silent. At p = 9 and b = 0 the projection gives −9.297 × 10⁻¹⁰ locally at both frequencies, with additional terms +10.286 and +9.713 × 10⁻¹⁰. The two net magnitudes are both below 10⁻¹⁰. In contrast, at nonzero b the observed explicit reciprocal projection stayed below 10⁻¹¹ as predicted. At p = 9 and e = 2 none of ten extra active trials triggered the ideal detector.

The first failures motivated the separate calculation for b = 0. After inspecting preliminary cases at N = 80 with e = 8 or 16, we selected N = 80 and e = 12 for the next experiment. The predicted smaller zero-b amplitude at p = 25 and e = 12 rises from .279 × 10⁻¹⁰ at N = 40 to 2.271 × 10⁻¹⁰ at N = 80. The comparison includes a second measurement procedure. Apply one difference over a shift of N/4 and another over N/5 at each site before summing, then divide the measured Fourier coefficients by

    [1−exp(2πik/4)] [1−exp(2πik/5)].

This nonzero factor restores the exact same coefficients in exact arithmetic. The order of summation suppresses large pure signals that can spoil floating-point subtraction. The simulation evolves deviations from the known unforced checker. The ideal receiver sums these deviations because the background cancels exactly. A separate precision test first reconstructs the full field and rounds each site to a multiple of 2⁻³⁶.

* At N = 80 and e = 12 the two-tick projection recovered all 2,101 pairs for p = 9,15,21,25,27. This includes 88 pairs of nonzero operands with zero product. The projection also passed the exploratory larger moduli 33,35,49, for which the displayed conservative phase bound is insufficient.
* The full grid at N = 80 covered every pair at p = 9 and 15, plus selected pairs with both twist signs at 21,25,27. The differenced detector recovered 366/366 at tick two. All 68 omissions stayed silent. A further N = 160, e = 13 reversed-twist test passed 30/30 with nine silent omissions. The maximum complex discrepancy against the predicted coefficients was below 1.73 × 10⁻¹⁴.
* Without pre-summation differencing, 384/396 active cases passed. All twelve failures had b = 0 at p = 25 or 27. The largest absolute prediction discrepancy was 5.22 × 10⁻¹¹ or less, exceeding the planned 5 × 10⁻¹¹ tolerance. At the coarse measurement precision, differencing gave only 195/396 correct versus 183/396 without it. The detector is sensitive to small phase errors because it multiplies one phase by thirteen.

These are deterministic tests. Varying N changes the prepared wavelengths. The clock tick is imposed, the coherent launch spans the axial period and the transverse and Fourier sums carry no communication cost in the experiment. The existence of an arithmetic observable in this interaction does not establish a gravitational field or explain why the interaction should take this form.

## Reproduction

Run `sh replay.sh` here, or `sh replay.sh --fresh` to rerun the wave simulations. Python uses only its standard library. Fresh simulation needs a C++17 compiler. The calculations fold the x period to its exact 2p repeat but retain every counter and axial position. Binary arrays store little-endian doubles. In profiles.bin each case has ideal and quantized profiles at ticks zero, one and two followed by the explicit added acceleration times τ at tick two. In holdout.bin, each tick includes the two additional differenced profiles. The two acquisition scripts specify case order. The first protocol precedes the original measurements. transfer.md records which results informed the second design. Byte equality depends on compiler and floating point.
