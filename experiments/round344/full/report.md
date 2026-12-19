# R344. Full graph propagation, stability and a real band crossing

The proposed quartic update is linearly stable on every positive free mode for all n≥1. Every branch group speed is at most the smooth neutral speed. The propagation direction can nevertheless reverse. Two bands of the same charge can acquire the same frequency while retaining different velocities.

A fifth-degree replacement keeps the first three expansion coefficients, preserves the speed bound and removes all degeneracies introduced by the final scalar polynomial. Under the assumptions below degree five is minimal for this purpose. Neither rule preserves the high checker eigenvalue used in the former nonlinear model.

## Direct graph and independent folded calculation

Use state coordinates (x,y,w,z) modulo five, with counter z. X increments x, Y increments y and adds x to z, and W increments w. Each short translation carries its own Bloch phase pᵢ. Write Uᵢ for these unitaries, Vᵢ=Uᵢ⁵, Tᵢ=2−Vᵢ−Vᵢ†. Then Vᵢ=e^(5ipᵢ) I. The seven-point Laurent polynomial f has coefficients

    (−231,2016,−9240,73920,13860,−2464,264)/78125

in increasing exponents −3 to 3. Their moments of orders 0 through 6 equal (1/5) raised to the corresponding order. Define

    P(T)=T+T²/12+T³/90,    k=κ/n²,    B=1+κ,
    A=Σ [2−Uᵢ f(Vᵢ)†−f(Vᵢ) Uᵢ†],
    Y=B Σ P(Tᵢ)+kA,
    λ(y)=y−bₜ y²+h y³−.00004 y⁴,    h=2bₜ²−cₜ.

Here bₜ,cₜ are the R316 coefficients. In graph.py the full matrices are built from literal signed shifts 1−5j, powers of the fifth difference and products of sparse rows. Dense Hermitian LAPACK solves use all 625 states for Y and again for λ(Y).

Independently put C(p)=exp(ip) f(exp(5ip))* and let ξ=exp(2πi/5). Fourier transforming y,w,z leaves five x coordinates for each triple of harmonics j,l,r. In this block the XY part of A has diagonal 4−2 Re[C(p_y) ξ^(j+rx)] and forward entry −C(pₓ), with Hermitian reverse. Add 2−2 Re[C(p_w) ξ^l]. For r=0 one can use five ordinary X harmonics. This accounts for 125 neutral and 500 charged states. There is no extra X alias on top of a charged 5×5 block.

For n=1,4,16,64 at the origin, (π/5,0,−π/5), the former checker (π,π,π) and (.101,−.273,.392), the largest sorted spectrum discrepancies were 9.60×10⁻¹⁴ for Y and 5.33×10⁻¹⁴ for λ. The dense and folded spectra are compared after sorting each separately since the quartic changes their order.

## Stability of the prescribed free transfer

For T=4sin²(5p/2), exact interpolation gives

    c(T)=|C(p)|²=1−.000473088 T⁴−.000060555264 T⁵−.00000999161856 T⁶,
    C′(p)=i exp(ip) .0473088 T³.

The norm polynomial is verified by seven rational evaluations of its degree-six identity, the derivative by matching Laurent coefficients. In particular 0<c≤1 and 0≤A≤12. Therefore

    0≤Y≤3 B P(4)+12κ=24.42845612045…<24.43.

A zero requires all Vᵢ=1 and all Uᵢ to fix the state. For finite n only the constant neutral field qualifies. The bound concerns the infinite graph through all Bloch phases, or its periodic quotients.

The quartic has λ/y>0 and λ<13 on this interval by rational Bernstein checks. Its unique interior maximum is approximately 12.753912 at y=17.692853. For M=2+η+1/η of R250, u=λ/25 and Q₀=2M(M−2), the four-step half trace is

    z=1−u(M−2−u)(2−u)(M−u)/2=cos θ.

It decreases on 0≤λ≤13 and stays above −1. Thus every positive mode has a diagonalizable stable transfer. The zero mode admits the familiar free drift. Positive-mode stability does not imply a uniform bound on the amplitude from a fixed initial momentum as a frequency tends to zero.

The former spatial checker has Y=3BP(4)+6k(1+.8808832). Its λ is 8.477582 at n=1 and 11.128038 at n=64. The old value 12B≈14.5069 is outside the quartic range. These tests impose the previous four-tick coefficients externally. A self-generated oscillating background with the previous force law has not been recovered.

## Rigorous modal group-speed bound

The neutral speed in primitive hops per tick is c₀=√(B Q₀/16). Indeed near zero C=1+O(p⁷) and P(T)=25p²+O(p⁸). For a branch with Y eigenvalue y, the relative speed is

    |v|/c₀ = |z′(y)| ‖∇y‖ / [4 c₀ √(1−z²)].

Primes on z include λ(y). The following bounds jointly prove |v|≤c₀. A signed velocity may still reverse. A modal speed condition provides no bound on the earliest nonzero response or a pointwise inequality for energy flux.

For each axis let r be the expectation of the unitary primitive shift with its phase removed in a normalized eigenvector. Set γ=k/B≤.18, a=1−Re(Cr)≥0 and yᵢ/B=P(T)+2γa. Hellmann–Feynman differentiation holds with the eigenvector frozen. The estimate |r−C*/c|²≤2a/c follows from |r|≤1. With R=.0473088 this gives

    |∂ᵢy|/B ≤ 10|sin(5p)| [P′(T)−γ c′(T)/c] + 2γ R T³ √(2a/c).

For the first term use Re(C′C*)=(dc/dp)/2. Completing the square in √a bounds the squared right side by 100[P(T)+2γa] provided

    P(T) [ c²−γ R² T⁶ c/25 ] ≥ T(1−T/4)[P′(T)c−γc′(T)]².

The left decreases and the right increases with γ. At γ=.18 the polynomial difference divided by T⁴ has minimum Bernstein coefficient .01181875328 on [0,4]. Thus ‖∇y‖²/B≤100 y.

For upper energies use the complementary inequality

    100 T(1−T/4) P′(T)² ≤ 220 [P(4)−P(T)].

Dividing by 4−T leaves a degree-five Bernstein polynomial with nonnegative coefficients. The central hopping gradient therefore has squared norm at most 220 B (24.43−y) because kA≤12κ. The remaining gradient has norm at most 2κR·64√3<2.2. Using (a+b)²≤1.25a²+5b² gives

    ‖∇y‖²/B ≤ 275(24.43−y)+21.

Apply the low estimate up to 21 and the upper estimate above 21. For the selected bound J(y) on ‖∇y‖²/B, certify.py verifies

    Q₀(1−z²) − J(y) z′(y)² ≥ 0.

For J=100y the difference has an exact factor y⁴ because θ²=Q₀ y/25+O(y⁴) by the R316 matching conditions. After removing that factor the minimum lower Bernstein coefficient over four equal pieces is above 2.10×10⁻⁶. For the upper estimate it exceeds 1.13. The code bounds M using a rational logarithm series with a remainder and propagates rational intervals for the polynomial coefficients. At nonnegative y one can replace each monomial coefficient by its lower endpoint before converting to Bernstein form. The proof applies also to directional derivatives inside any degenerate eigenspace using normalized eigenvectors of the compressed directional derivative.

As a numerical check, speed.py sampled 44,000 modes per n. The maximum derivative mismatch against a centered increment was below 5.89×10⁻¹⁰ in speed units. The largest sampled signed reversal magnitude was .542 c₀ or less. The proof covers unsampled modes.

## Actual propagation and crossings

In propagate.py the initial field is the difference of two neighboring sites with zero prior tick. Each of 128 ticks applies the sparse Y map repeatedly and updates the two scalar slices using the prescribed four-step coefficients. Independent folded reconstruction uses the eigenvectors and the two analytic roots of the four-tick transfer at 0, 4, 32 and 128 ticks. Across all 16 cases the maximum error divided by max(1,field norm) was 1.90×10⁻¹³ or less. The largest field norm at n=64 and zero Bloch phase reached 174.7 from a nonzero initial time difference on low-frequency modes. This is compatible with stable oscillators.

A second test in packets.py propagates a complex Gaussian pulse on a periodic line of 1,024 W sites, holding a transverse charged eigenvector fixed. Use n=1, r=2 and the lowest XY block, with the prior-tick ratio chosen for the central carrier. Direct axial convolution at every tick gives the field-power centroid after 48 ticks. For amplitude width 48 the displacement at (0,0,.15) was +44.576 sites, against a group prediction +44.169. At (π/5,π/5,.42) it was −11.121 against −11.092. Both errors were smaller than at width 24. The envelope has finite bandwidth and the central prior-tick ratio cannot prepare a pure temporal branch across its entire spectrum.

Along p=(s,s,s), s from 0 to π/5, take the lowest and highest XY eigenvalues in one charged block. They are always distinct in Y since the off-diagonal hopping magnitude never vanishes. At the starting point y≤12κ, where λ is increasing. At the other end y≥3BP(4), where it is decreasing. Hence their λ difference must vanish in between. At n=1, r=2 and s≈.45828706768, y=17.190059 and 18.186676 yield the same λ≈12.734492. The radial group velocities are +.06398 and −.06585 times c₀. The two branches remain identifiable by Y. Frequency-only projection loses that distinction. This crossing does not create a defective free evolution.

## A minimal monotone comparison

For a scalar quartic with the same first three coefficients to be nondecreasing through the attained value y*=24.27914873 on the n=1 checker, require λ′(y*)≥0. Eliminating the fourth coefficient gives

    λ(y*) ≥ 3y*/4 − bₜ y*²/2 + h y*³/4 > 17.

The neutral branch connects continuously to zero and must then pass λ=14.6 where z<−1. No polynomial of degree at most four in this class can have both global monotonicity and stability.

As a separate control take L=24.43, x=y/L, a=2−2bₜL and b=3−4bₜL+3hL². Replace the quartic by

    λ₅(y)=y−bₜ y²+h y³+(a−2b+.04)y⁴/(4L³)+b y⁵/(5L⁴).
    λ₅′=(1−x)²(1+a x+b x²)+.04 x³.

The first three coefficients agree exactly. Rational bounds in monotone.py give λ₅′>.038, λ₅<14.32 and the temporal speed certificate with J=100y on the entire interval. Thus this replacement preserves distinct Y values and the modal speed bound. It cannot remove any degeneracy already present in Y. At the former n=1,r=2 crossing the two λ₅ values differ by .29881. All 16 full spectra agree with folded predictions within 5.69×10⁻¹⁴. The maximum primitive-hop range rises from 64 to 80. The old checker value is still excluded. Packet runs above use the original quartic.

Run ./replay.sh with Python and system LAPACK. The initial protocol, propagation follow-up and monotone comparison have separate hashes. All seven output files replayed with matching hashes on the original machine. The bounds concern exact model coefficients and real arithmetic. Last-bit floating-point errors can perturb computed degeneracies.
