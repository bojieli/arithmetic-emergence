# Local return experiments in the tuned alternating model

See the [main report](report.md) for outcomes. All computations use the spatial rule of [R72](../../round72/topband/report.md) with nearest and fifth-step coefficients scaled by positive axis weights summing to three. Unit steps along Y add qx modulo five to z. All visible cycles are even and the X period is divisible by five. Marks or couplings introduced by the observer are external controls.

## From a temporal record to a spectral exponent

Let Xᵢ be the operator averaging the two unit shifts with total weight 0.2 and the two fifth shifts with total weight 0.8, on one axis i. Write X = Σ wᵢ Xᵢ / 3. In this appendix X is a normalized adjacency operator. The positive Laplacian is L = 7.5(I−X). On counter-independent states the shifts commute. The Fourier symbol of Xᵢ is 0.2 cos kᵢ + 0.8 cos 5kᵢ. Thus the Laplacian symbol is

    λ(k) = Σ wᵢ [sin²(kᵢ/2) + 4 sin²(5kᵢ/2)]
         = 25.25 Σ wᵢ kᵢ² + O(|k|⁴).

The only zero modulo 2π is the origin. The alternating sign changes across either length of link. Its eigenvalue is 15 regardless of d. With h = 0.19671567867310397 and successive carrier samples U ≈ (A,B,−B,−A,−A,−B,B,A), A = 84.7944954564049, B = 35.20767855410689, the derivative of the log force is independent of spatial sign. A perturbation of a single mode obeys

    v(t+1) = [2 + h²(0.2 log|U(t)| − 0.8 − λ)] v(t) − v(t−1).

We use the critical tuning from R72. The sampled amplitudes and step approximate its exact values. With a,b the square-bracket coefficients at A,B, the half-trace of the four-step transfer is

    c(λ) = [(a²−1)(b²−1)−2ab+1]/2 = cos θ(λ).

One obtains this by multiplying the four step matrices with rows (a,−1), (1,0) or (b,−1), (1,0). The determinant is one. At exact tuning c(0)=1. It is strictly decreasing on the observed spectrum and remains above −1. This follows by differentiating the displayed polynomial or the band check in R72. In particular θ is proportional to √λ to first order as λ goes to zero. This is the same low-frequency band responsible for the static inverse-Laplacian response. The observer samples a temporal return, avoiding the need to assign source-receiver distances or to compensate a sustained source.

Take the equal initial perturbations v(−1)=v(0)=1 for each launched mode. Reflection about −1/2 gives v(−t−1)=v(t), since the absolute carrier is even about this point. The determinant-one transfer has trace 2 cos θ. Cayley–Hamilton gives

    [v(4j) + v(4j−1)] / 2 = cos(jθ).

This identity holds by continuity at a band edge even when one independent solution grows. With a matched normalized spatial launch and sensor f, the measured sequence is therefore the cosine transform of its spectral measure μ_f. The primary point measurement sets f to one at a single visible site in the counter-independent channel.

For M=6,12,24,48 let c_j be the coefficients of the normalized polynomial

    z^(−6(M−1)) [(1+z+…+z^(M−1))/M]¹².

Then K_M(θ) = [sin(Mθ/2)/(M sin(θ/2))]¹², with continuous limiting values. The filtered return S_M is c₀ times the first reading plus the sum of 2c_j times readings j=1,…,6(M−1). It equals ∫ K_M dμ_f. The zeroth coefficient is taken only once. The leading quotient estimate is log₂(S₂₄/S₄₈). Nonpositive readings of S trigger abstention.

On the infinite lattice, outside any fixed neighborhood of k=0 the integral is O(M⁻¹²). Inside, rescale k to u=Mk. If the first nonzero term of the launch Fourier amplitude has degree s in k, its squared magnitude contributes |u|^(2s) times an angular weight and M^(−2s). Since K_M is bounded by a constant times min(1,|u|⁻¹²), dominated convergence applies for d+2s<12. The leading integral is positive and finite and S_M is asymptotic to a constant times M^(−d−2s). A point gives s=0. A first difference gives s=1. On a short periodic direction, all nonzero Fourier components are gapped and the zero component contributes a constant multiple of the lower-dimensional result. An observer with a matched finite-support profile therefore observes a spectral exponent that depends on both propagation and coupling. This statement concerns the infinite graph or the pre-wrap regime. On any fixed finite graph the zero mode eventually dominates if excited.

### Acquisition without a dense grid

The periods in the primary tests are 6,000 sites on each long axis. A path of 1,128 steps covers at most 5,640 sites on any axis. The matched dipole extends this count by one. No relevant local return can wrap. Instead of storing the entire lattice, pulse.cpp calculates exactly the required polynomial moments in real arithmetic. T_n denotes the first-kind Chebyshev polynomial. On one axis it propagates T_n(Xᵢ)δ by its three-term recurrence, taking the constant Fourier coefficient or subtracting the adjacent one for a normalized dipole. On the 10-site cycle it directly sums the ten frequencies.

To combine independent axes, start with spectral variables x and y. Let

    M_n(j,k) = ∫ T_n(αx+(1−α)y) T_j(x)T_k(y) dμ(x)dν(y).

The n=0 array factorizes. For n≥1 the next array uses α times the sum of the j±1 entries plus (1−α) times the sum of the k±1 entries minus the preceding array, since 2x T_j = T_{j−1}+T_{j+1}. Reflect negative indices. The first update uses half the adjacent sum and no subtraction. Only n+j+k≤1,128 is needed. The subsequent temporal recurrence uses the same multiplication by X on a single moment array. This computes returns rather than simulating 6,000⁴ independent variables. In audit.cpp, direct point evolution on 50-site periods reproduced the first three block measurements in d=2,3,4 to 9.44 × 10⁻¹⁶ or better. Temporal scoring sees only the anonymized records, not the moments. Graph labels enter evaluation afterward. Cases and assignments are generated by cases.py and holdout.py. This separation is programmatic, not a blinded experiment with independent investigators.

The passive four-dimensional dipole failed in ordinary floating-point arithmetic. The last return combination was −6.59 × 10⁻¹⁶ even though the exact integral is nonnegative. A supplemental two-component expansion in high.cpp with a 60-digit decimal final sum gave 5.26 × 10⁻¹⁶ and exponent 6.024. The same expansion gave 4.005 and 5.007 for the two- and three-dimensional dipoles. It improves recurrence and summation precision while retaining the original approximate coefficients. It is not a certified interval bound.

### Active protocol and noise

For an additive unit acceleration at t=0 on unperturbed slices let C(λ) denote the displacement at t=4. By the trace recurrence, subsequent displacements sampled every four ticks are C(λ)U_j(cos θ), j=0,1,…, with U_j the second-kind Chebyshev polynomial. C(0) is nonzero. The expansion K_M = Σ(c_j−c_{j+2})U_j follows from 2 cos jθ = U_j−U_{j−2} for j≥1 with U_{−1}=0. Put b_j = c_j−c_{j+2} and β=max|b_j|. Apply b_j/β in reverse order every four ticks. The terminal displacement D_M after four more ticks is ∫ C(λ) K_M dμ_f / β. The longest schedule lasts 1,132 ticks and the shorter one 556. With the known scalar β, the d estimate is log₂(β₂₄D₂₄/(β₄₈D₄₈)). At a long wavelength C is smooth so this gives the same leading exponent. Force normalization by the Euclidean norm substitutes that norm for β throughout. Unit force refers to a normalization of the differential response. The experiment neither applies a finite force to the nonlinear system nor establishes that a real detector can measure the required variations.

active.cpp evaluates the pulse train by directly forcing the recurrence and independently sums the shifted single-kick responses. Across the 27 ordinary cases the largest relative discrepancy was below 9.4 × 10⁻⁷. For the passive sensor, two filters act on the same noisy return. We calculate their full two-by-two covariance from inner products of coefficient vectors, then draw the equivalent pair of Gaussian errors using a triangular factorization. For the active sensor, two terminal errors are sampled independently. Both tests classify by rounding the exponent to the nearest integer. An abstention counts against accuracy. Scores across different normalizations do not represent a resource-matched comparison.

## A two-site imitation

For f=(1+δ)δ₀−δ₁, the spectral intensity on axis one is δ²+2(1+δ)(1−cos k₁). A normalized point and normalized dipole therefore contribute with weight ratio r=δ²/[2(1+δ)]. Call their unnormalized window pairs (a,b) and (c,d). Solving (ra+c)/(rb+d)=8 gave r=1.7455214201×10⁻⁵ and δ=0.00592598575. Re-evaluation in an independent recurrence in mixed.cpp gave 3.00003 in the calibrated case. The four previous anisotropies were held out of this particular fit. All five passive and five active classifications rounded to three. The change between the earlier and later window estimates was 0.598–0.627 for the mixture and below 0.011 for the three-dimensional point. This diagnostic does not rescue the compact-axis dipole, whose smaller-window shift was only 0.0119.

## No finite return record uniquely identifies the graph if the coupling can be chosen freely

Let μ and ν be the normalized local spectral measures of two infinite, counter-independent lattices under X. Each is a probability measure on [−1,1] with a density positive almost everywhere in the open interval. Indeed the one-axis symbol 0.2 cos k + 0.8 cos 5k is analytic, spans the interval and has only finitely many critical points per cycle. Changing variables on its monotone segments gives an absolutely continuous density positive at regular interior values. Positive weighted sums with weights adding to one have the same property by convolution.

Fix a finite L and seek a real polynomial P such that

    ∫ T_i(x) P(x)² dμ(x) = ∫ T_i(x) dν(x)     for i=0,…,L.

The profile f=P(X)δ₀ is then real and finitely supported. Its squared norm equals one by the i=0 equality. Using this profile at both launch and observation reproduces the target moments. Each tick of the tangent recurrence raises the polynomial degree by at most one, so those moments reproduce the entire scalar return through tick L. The same holds for prescribed time-dependent inputs and linear readouts using this profile. The result does not cover arbitrary independently localized sources.

To prove existence, set g=√(dν/dμ) in L²(μ). Let F(v) be the vector of L+1 differences between the two sides after replacing P by v. It is continuously differentiable on the Hilbert space because multiplication by T_i is bounded. At g, F(g)=0. The derivative in the polynomial directions T_j has matrix

    J_ij = 2 ∫ T_i(x) T_j(x) g(x) dμ(x).

For a nonzero coefficient vector its quadratic form is strictly positive because a nonzero polynomial has only finitely many roots and g is positive μ-almost everywhere. Apply the implicit function theorem to (v,a) ↦ F(v+Σ a_j T_j) at (g,0). All sufficiently close v admit a correction a near zero. Real polynomials are dense in L²(μ) by density of continuous functions and uniform polynomial approximation on this compact interval. Choose such a v that is itself polynomial. Its corrected value is the desired P. There is no quantitative support bound in this argument. On finite cycles one may choose periods beyond 5(2 deg P+L) to exclude wrapping through all relevant moments. The construction is horizon-dependent, and the same finite polynomial need not match arbitrary future observations.

### Constructing a concrete witness

Given moments μ_i=∫T_i dμ and P=Σ a_j T_j, the product identity 2T_i T_j=T_{i+j}+T_{|i−j|} gives

    d_k = ∫ T_k P dμ = ½ Σ a_j (μ_{k+j}+μ_{|k−j|})
    f_i = ∫ T_i P² dμ = ½ Σ a_j (d_{i+j}+d_{|i−j|})
    ∂f_i/∂a_j = d_{i+j}+d_{|i−j|}.

The first trial used 1,129 coefficients for 1,129 constraints and degree 1,128. A solver assuming positive pivots stopped on iteration six, a failed assumption about intermediate P. The version with row pivoting ran 22 updates and left a moment error 6.19 × 10⁻¹⁰ above the target 10⁻¹¹, although its temporal error 7.69 × 10⁻¹⁰ met the specified 10⁻⁹. The second trial used 1,301 coefficients, degree 1,300 and the minimum-norm Newton correction Jᵀ(JJᵀ)⁻¹(ν−f). All coefficients and residuals are in wide.txt. The final moment error through index 1,128 was 3.56 × 10⁻¹⁵ or less. Higher moments through 2,304 differed by as much as 0.000765, even though the corresponding temporal signals were still extremely close. The recurrence mixes those moments with small coefficients. The extended check represents cycles of length 30,000, larger than 5(2×1,300+2,304).

## A directional test and its limitation

Write ⟨g⟩ for the integral of g with positive weight K=(1+cos θ)^600 / 2^600 and the launch spectral measure. H=1−X₁ is a marked-axis operation. Obtain B=⟨H⟩ by measuring the ordinary launch with the H-transformed sensor, and C=⟨H²⟩ by transforming both. D=⟨1−cos θ⟩ and E=⟨(1−cos θ)²⟩ require only ordinary temporal returns. Use the coefficients 4^(−600) times the binomial coefficients with indices 600+j, truncated at |j|=208. Their lost mass is below 4.86 × 10⁻³⁴. Multiplication by 1−cos θ takes a coefficient minus half each adjacent coefficient. The maximum required tick is 840. In floating point the resulting cancellation can be severe.

For the asymptotic formula replace 600 by a parameter m tending to infinity. Let pᵢ=√wᵢ kᵢ. Near zero, H is proportional to p₁²/w₁ and 1−cos θ to |p|². With a radial spectral profile behaving to finite order at the origin, angular averaging is uniform to leading order. If u=p/|p| then E[u₁²]=1/d by symmetry. Rotating coordinates by 45 degrees gives E[u₁⁴]=3 E[u₁²u₂²]. Squaring Σuᵢ²=1 now gives E[u₁⁴]=3/[d(d+2)]. Thus C D²/(B² E) tends to 3d/(d+2), independent of the radial distribution and w₁. Equivalently one can condition on small λ first. In polar coordinates for p, λ is a strictly increasing function of radius near zero and equals a common constant times radius squared up to relative errors O(λ), uniformly in direction. Changing the radial variable to λ introduces only O(λ) angular distortion. Consequently a scalar P(X) modifies the radial integrals, without biasing the leading angular average.

The classification uses the nearest of 1.5, 1.8 and 2.0. In the filtered local records all 28 ordinary and fitted classifications passed. Some four-dimensional values were as low as 1.9306 or as high as 2.0889. For an independent check positive.cpp sums the original nonnegative Fourier products using the exact transfer trace and the full binomial kernel. Terms with λ>0.85 were omitted. Monotonicity of c follows from c′(λ)=−h²(a+b)(ab−2), with ab>2 throughout [0,15]. Hence on the omitted part K≤6.88 × 10⁻³⁶. The ordinary grid checks at 1,000 and 1,500 nodes per axis agreed to relative error below 1.82 × 10⁻¹³ in R. These are independent numerical quadrature checks, not rigorous bounds on the integration error. For the fitted profile the check used 30,000 points per axis. In the positive sums all ordinary d=2,3,4 ratios were within 0.0022 of their limits. The fitted profile gave 1.50156. For the four-dimensional dipole the raw filtered C was even negative in double precision. Its positive integral gives R≈1.251. Neither the ordinary prediction nor its angular symmetry applies to that anisotropic launch.

### Hiding the remaining directions

Fix the whole marked arithmetic plane with all five counter values. The full spatial Laplacian on the Cartesian product is a sum of two commuting operators, one on the marked states and the other on the hidden axes. Both hidden choices carry the same total weight. At the alternating orbit the local derivative is a scalar multiple of identity at each tick. A tangent propagator through t ticks is therefore an operator-valued polynomial of degree at most t in the hidden normalized operator. Its coefficients act only on marked states. Applying marked moves or observations does not raise this degree. For launches and reads that factor through the common hidden profile, matching hidden moments through t matches all those marked records. Nothing requires the marked moves to commute with each other. This proves an ambiguity in addition to the radial witness, since the new hidden profile need not be radial in the full space.

For the numerical example use marked weights 0.75 each. The two ordinary hidden axes of weight 0.75 each are replaced by one weight 1.5, preserving the total weight three. This normalization corrects the relative weights in the initial plan as recorded before launch in hidden-normalization.md. A 10 × 10 marked torus with all five internal labels has 500 marked states. hidden.cpp stores all marked coordinates and advances vectors of Chebyshev coefficients in the normalized hidden operator. For a unit perturbation at counter zero and a counter-uniform perturbation it records both counter zero and counter one at the origin. The latter corresponds to the net shift from a unit XY rectangle. At tick four its point-launch signal was 1.1086 × 10⁻⁸ in both systems. The hidden moment mismatch through 1,128 was below 2.34 × 10⁻¹⁵. Tick-by-tick absolute differences in the continuation from tick 1,129 to 2,304 stayed below 2.63 × 10⁻¹⁷. This construction uses linearization and a tuned, potentially extensive profile. It does not hide a dimension from direct independent access to a hidden site.

## Direct arithmetic and nonlinear checks

The point-return control uses three axes with weights one, periods ten and five counter values. At a single z, the first possible effect of the twist on a closed path comes from a unit XY square. All fifth steps are trivial modulo five. The eight oriented four-step XY squares leave counter zero for q=1 or 2. Every lost path contributes the product of four short-edge weights times h⁸. The tangent result follows exactly because any local force term or backward-time term in the recurrence would shorten the available spatial walk. With launch amplitudes ±0.1 in the actual nonlinear update, the central difference agreed with the predicted loss to absolute error 6.81 × 10⁻¹⁴. At ±0.02 the discrepancy increased to 1.07 × 10⁻¹². This latter value would exceed a 10⁻¹² cutoff. The preregistered 10⁻¹² limit was for the tangent result only. Hidden-counter relabeling and invariance for counter-uniform initial slices hold by direct conjugacy and induction.

In the exact nonlinear quotient, the map (x,y,w,s,z) ↦ (x,y,w+s,z) intertwines the full spatial difference because each step of length one or five on either of the split axes becomes the corresponding step in w. The two weights sum to one. Every pointwise force, including the implemented numerical floor, commutes with copying along the fibers. Both temporal slices must be copied. This permits arbitrary subsequent drives that are also copied. At a fixed underlying period N the preparation covers N times as many sites. It is not a normalizable copy on an infinite additional direction. The localized ideal-log extension in R69 addresses the separate issue of finite norm. The single-copy intervention at tick two distinguishes these particular preparations without any linearization.

## Reproduction

All analyses are deterministic with the listed seeds. The result file gathers separate trial scores, fitted histories, precision checks and selected summary statistics. Run sh replay.sh to score archived records and compare all text and JSON hashes. Run sh replay.sh --fresh to rebuild all data locally, including the failed first solver and the higher-precision dipoles. The fresh path uses the Python standard library and a C++17 compiler with floating-point contraction off. The original machine ran it from a directory without archived .txt or .json files in about 90 seconds. Floating-point differences can change hash equality on other platforms. The hash files record local versions and do not provide an independently timestamped registration.

## All-time extension and a localization obstruction

There is a sharper distinction if the observation time is unlimited. On the infinite lattice, define the source by its Fourier transform

    f̂(k) = g(X(k)),     g = √(dν/dμ).

Here μ is the unweighted local spectral measure of the actual system and ν is that of the target. Its squared norm with normalized Fourier measure is ∫g² dμ=1. It is real and even in wave number. This gives a real square-summable spatial source and receiver. The weighted spectral measure is exactly ν. It reproduces every finite-time linear return with one fixed profile and, in the product construction, every marked-plane record that shares this hidden coupling. A bounded spatial difference operator also has finite quadratic form on this profile. None of these properties establishes that the preparation is local or dynamically generated.

Conversely, the all-time imitation is constrained by localization. Using all four-tick block returns gives all cosine moments of the transfer phase. Because c(λ) is continuous and strictly monotone, polynomials in c approximate every continuous function of λ on the spectral interval. Thus agreement for all blocks forces equality of the full spectral measures. Consider a d-dimensional launch imitating a (d+1)-dimensional point on infinite lattices. For any profile with

    Σ_n (1+|n|^(1/2)) |f(n)| < ∞,

the Fourier transform is continuous and f̂(k)−f̂(0)=o(|k|^(1/2)). To see the small-o estimate, divide the Fourier difference by |k|^(1/2). Each fixed-n term tends to zero and is dominated by a constant times |n|^(1/2) |f(n)|, using |exp(it)−1|≤min(2,|t|). If f̂(0) is nonzero, the weighted mass below spectral cutoff λ=s is asymptotic to a positive constant times s^(d/2). If f̂(0) vanishes, the weighted mass is o(s^((d+1)/2)). The target has a positive leading multiple of s^((d+1)/2). Both alternatives preclude exact equality. A (d+1)-dimensional profile imitating a d-dimensional point is even more restricted. Absolute summability alone bounds its Fourier amplitude and therefore its cumulative mass by O(s^((d+1)/2)).

For one hidden axis imitating two there is also an interior obstruction. In x=cos k coordinates the one-axis symbol is x(12.8x⁴−16x²+4.2). Its zeros are simple and interior at 0 and ±√0.375, ±√0.875. The single-axis density is bounded near symbol value zero. It diverges as an inverse square root at each endpoint ±1. Averaging two independent such symbols produces at least a logarithmic density divergence near zero by combining opposite endpoints. Indeed the convolution at small positive value s receives a contribution bounded below by a positive multiple of the integral of 1/√[t(t+2s)] from zero to a fixed small constant. The ratio of target to source densities is therefore unbounded. No absolutely summable hidden profile, whose Fourier transform is bounded, can reproduce it at every time. The exact square-summable construction necessarily violates this stronger localization condition.

These arguments concern the precisely tuned first variation and matched scalar couplings. They separate agreement over a chosen finite record from agreement at all times under a fixed spatial localization condition. They do not constrain the exact nonlinear quotient prepared on a finite torus.
