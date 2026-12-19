# How the arrival test works

The [main report](report.md) describes the interpretation. All calculations are conditional on a specific dynamical law. We know the temporal period of the background, can observe the response after subtraction of the unperturbed background, and receive synchronized observations at identical point sensors. Those resources are assumptions.

## Evolution and hidden sources

The model is the [R72 checkerboard](../../round72/topband/report.md) generalized as in the [R87 local return tests](../../round87/dimension/report.md). Nearest and fifth steps on axis i have weights wᵢ/4 and wᵢ respectively. The axis weights are positive and sum to three. The Y step adds x modulo five to the fifth-valued counter z, with the reverse step subtracting x. Other steps leave z fixed. All periods are even and the X period must be divisible by five. Both lengths reverse the checkerboard sign. The carrier has spatial eigenvalue 15 and successive samples A,B,−B,−A,−A,−B,B,A at a positive site. The numerical values A=84.7944954564049, B=35.20767855410689 and h=0.19671567867310397 approximate the critical orbit.

The local force is −u+0.1u log u². Its derivative on the orbit depends only on time. Averaging over the counter eliminates the twist exactly from the tangent dynamics because every link acts by a permutation on the counter. All measured ordinary waves obey the scalar dispersion

    λ(k) = Σ wᵢ[2.5 − 0.5 cos kᵢ − 2 cos(5kᵢ)].

Taking a counter average after arbitrary infinitesimal perturbations has the same effect as launching their average. In finite-amplitude dynamics nonlinear mixing can invalidate this equivalence. These tests use the first variation and the exact periodic orbit in the equations, with rounded coefficients in the simulations. The interval through tick 2800 admits unwrapped 30,000-site periods on the long axes. We separately compactify the last direction to ten sites in two controls.

Start with both perturbation slices zero. Force J at tick n affects the slice n+1. An elementary input is a pulse of additive acceleration at one point at a tick divisible by four. The primary positive-source family permits any nonzero combination with nonnegative coefficients, positions within five sites per axis about the nominal origin and independent delays from zero to ten four-tick blocks. For the offset study the center shifts along the receiver axis. A known order and equal spacing of receivers are needed. The nominal scale is 120 sites. The measurements use only a line of receivers, with an average over the counter at each one. No spatial average across different visible sites is supplied to a detector.

## Why the arrival sums depend on dimension

For a mode λ set a=2+h²(0.2 log A−0.8−λ), b=2+h²(0.2 log B−0.8−λ). In the absence of new forcing the coefficient sequence in the two-slice update is a,b,b,a, repeated. The step matrix with coefficient u has rows (u,−1) and (1,0). Half the trace of a four-step product is

    c(λ) = 1 − (a+b)²/2 + a²b²/2.

For a unit acceleration at tick zero the fourth displacement is C(λ)=h²(ab²−a−b). Since the block determinant is one, the displacement at tick 4j is C(λ) times the Chebyshev polynomial of the second kind U_{j−1}(c). We set s=0.08, z=exp(−s) and use the first 700 terms of the generating function

    Z∞(λ)= Σ_{j≥1} z^(j−1) v(4j) = C(λ) / (1−2z c(λ)+z²).

A delay of l blocks multiplies this by z^l in the infinite-time sum. At exact tuning the full spatial band lies in −1≤c≤1. A finite record has no infinite-distance power law because of causality. We derive the asymptotic expression for the infinite weighted sum and bound truncation separately at the tested distances.

The four simple zeros of the denominator solve c=cosh s. Write p=(a+b)/2 and δ=(a−b)/2. They satisfy

    p² = 2+δ² ± √[4+4δ²+2(cosh s−1)].

Partial fractions give four resolvents r_j/(λ−λ_j) with r_j=(ab²−a−b)/[2z(a+b)(ab−2)] evaluated at each pole. The closest is λ₀=−μ with μ≈0.01033695798 and residue 0.26990117. The other three are far from the spatial spectrum and their off-site entries are small. This gives a screened spatial Green function from a temporally weighted arrival record. There is no damping term in the actual field equation.

For any fixed transverse wave number, put

    B(γ) = w_X [0.5(cosh γ−1) + 2(cosh 5γ−1)].

The nearest axial pole of 1/(μ+λ) in the upper half of complex k_X is k_X=iγ where B(γ)=μ+λ_transverse. Indeed the real part of the denominator at t+iγ is at least μ+λ_transverse−B(γ), with equality only at t=0 modulo 2π because the step of length one has positive weight. The pole is simple. At transverse wave number zero it is uniquely closest. The axial integral therefore has leading term exp(−γr)/B′(γ) by shifting the contour through this pole. The remaining poles have a strictly larger imaginary part near that minimum. Away from a neighborhood of zero transverse wave number one can shift past the minimum without encountering a pole, by compactness.

If κ solves B(κ)=μ, then

    γ = κ + [25.25 Σ_{i≠X} wᵢ kᵢ²]/B′(κ) + O(|k_transverse|⁴).

Integrating over the transverse wave numbers near zero contributes r^(−1/2) per extended direction transverse to the ray. A fixed transverse offset contributes only higher-order corrections to the leading factor. A longitudinal offset x multiplies the leading amplitude by exp(κx). Consequently, for compact sources with nonzero leading coefficient,

    Z∞(r) = A₀ exp(−κr) r^(−(d−1)/2) [1+O(1/r)].

All positive inputs described above have a nonzero coefficient. A short periodic direction has a finite spectral gap above its zero Fourier mode, so in this asymptotic argument it contributes no extra factor of r^(−1/2). The other transfer poles decay faster than the displayed term at the tested weights. This is a statement about propagation in a specified graph family.

## Three receivers

Let Y₁,Y₂,Y₄ be weighted readings at R,2R,4R from a nominal center. The powers 2,−3,1 have both zero sum and zero weighted position. They remove the common factor A₀ and the exponential term, giving the estimate

    d₃ = 1 + 2 log₂(Y₁² Y₄ / Y₂³).

The primary rule rounds to the nearest integer without clipping. A nonpositive reading means abstention. For the [primary cases](protocol.md), there were no abstentions. The first test treated independently the extrema of Y₁/Y₂ and Y₄/Y₂. That bound on one 4D case reached 4.538, so it did not settle the prediction. We then [tightened the bound](bounds.md) without changing the decoder.

To see how the second test works, tabulate the two ratios A=Y₁/Y₂ and B=Y₄/Y₂ for every allowed point. Symmetry identifies positive and negative transverse offsets. Because Y₂ is positive for each atom, a positive sum produces a pair in the convex hull of these points, using weights proportional to their Y₂ contributions. Every such convex combination is possible in the transformed infinite record. A common delay or gain cancels. The function 2 log A+log B is concave. Its minimum is attained at a vertex. Its gradient is nonzero throughout the positive quadrant, so the maximum occurs on the upper boundary. On an edge B=mA+b we check the endpoints and the stationary point A=−2b/(3m) if on that edge. This yields a numerical enclosure for all mixtures from the retained screened kernels. Temporal truncation and omitted transfer poles introduce small per-atom errors bounded below. Multiplicative errors bounded by η can move d₃ by at most 6 log₂[(1+η)/(1−η)]. All bounds are based on computed values, without formal interval certification of floating-point operations.

The [secondary comparison](protocol.md) uses continuum radial profiles K₀(u), exp(−u)/u and K₁(u)/u in dimensions 2,3,4, up to a positive multiplier. They follow by integrating the continuum heat kernel against exp(−μt). Here K_ν(u)=∫₀^∞ exp(−u cosh t) cosh(νt) dt. The code uses Simpson quadrature over 0 to 10 with step .05. For each d, infer u=κR from Y₁/Y₄ by bisection on [.005,50], then minimize the absolute error in log(Y₁/Y₂). Both decoders returned the correct dimension on the 960 random positive sources. This secondary test is a numerical comparison on those examples.

## Four receivers and an unknown center

The [follow-up](origin.md) adds a sensor at 3R, shifts the center by up to 50 sites and tests twelve new weight vectors. Write

    Y_i ≈ C exp(−b(i+c)) (i+c)^(−α),
    D₂ = log(Y₁ Y₃/Y₂²),   D₃ = log(Y₂ Y₄/Y₃²),
    W(t) = −log(1−1/t²).

In the pure model, D₂=αW(t), D₃=αW(t+1), t=2+c. Their ratio determines t uniquely. For t>1, W(t)=Σ_{k≥1} t^(−2k)/k, a positive sum of strictly log-convex functions. Log convexity of the sum follows from Hölder's inequality, with strictness here. Thus log W has increasing derivative and W(t)/W(t+1) strictly decreases. We invert this ratio on [1.01,20] and predict 1+2D₂/W(t). Nonpositive curvatures, invalid logarithms or a ratio outside the interval cause abstention. The inferred axial offset is 120(2−t) in site units. Curvature corrections mean this offset is an effective estimate rather than an exact geometric location.

To evaluate adversarial gain sensitivity write q=(log W)′, which is negative and increasing. Differentiating gives

    d log α = [−q(t+1) d log D₂ + q(t) d log D₃]/[q(t)−q(t+1)].

The estimate decreases with D₂ and increases with D₃. Alternating errors (+,−,+,−) across the four sensors maximize D₂ and minimize D₃. The reverse pattern has the opposite effect. Checking both endpoints bounds all errors in the corresponding box, including whether an invalid curvature or out-of-range ratio occurs. The reported exact worst-case counts concern the numerical sensor sums, separately from propagation errors.

The [absolute precision test](gain.md) divides every source by its total input strength. If each of the 700 samples has an independent bound ε, all errors up to ε(1−z^700)/(1−z) in the corresponding weighted sum are attainable by constant-sign errors at that detector. We binary-search the largest ε that keeps both alternating endpoints in the correct class. This deterministic error model differs from drawing random gains after forming the sums. Neither test includes laboratory imperfections.

## Numerical acquisition and error controls

The main records evaluate the time-discounted response via the transformed operator. The spatial inverse is computed on infinite axes with ten-site Fourier sums on any short axis. For the primary pole,

    G(μ;x) = ∫₀^∞ exp(−μτ) Π H(wᵢτ,xᵢ) dτ,
    H(t,n) = ∫_{−π}^{π} exp[−t(2.5−.5 cos k−2 cos 5k)] cos(nk) dk/(2π).

The heat kernels are probabilities of symmetric continuous-time walks with jump rates .25 toward each nearest neighbor and one toward each fifth neighbor. They are an integration device. The actual arrivals obey the directed two-slice temporal equation.

The code integrates in log τ from −4 to 9.2 with step .05, or .025 in the finer primary calculation. Simpson weights combine two trapezoidal grids. For long axial displacements, shift k by iβ, with β chosen to center the tilted walk via t[.5 sinh β+10 sinh(5β)]=n. The resulting integral no longer subtracts large oscillating contributions to produce a tiny far response.

The following checks separate finite time, spectral approximation, integration and implementation.

1. **Finite time.** Since |C|≤1 and |U_j(c)|≤j+1, omitting the tail after at least 690 effective blocks costs at most z^690 [691/(1−z)+z/(1−z)²] = 9.73 × 10⁻²¹ per unit pulse. The same bound applies pointwise by the spectral norm. The long periods agree with unwrapped propagation through all 2,800 measured ticks. The infinite weighted sum is only an intermediate expression.
2. **Other poles.** The normalized adjacency X=I−L/7.5 is a stochastic symmetric step operator in the neutral channel. For a transfer pole λ_j off the band put b=7.5/|λ_j−7.5|. An axial separation x requires at least m=ceil(x/5) positive axial moves in the unwrapped graph. With p=w_X/6 the chance of a positive axial move, summing a geometric series over the waiting time for the mth positive move bounds that pole's entry by

       |r_j| [bp/(1−b+bp)]^m / (|λ_j−7.5|−7.5).

   Dropping the p factor in the waiting-time argument gives the looser b^m bound in validate.py. The sharper calculation in gain.py evaluates every tested separation. The sum of the omitted-pole and temporal estimates relative to the computed positive atoms stays below 4.57 × 10⁻⁶ at the farthest receiver and below 1.18 × 10⁻⁷ at the others. These relative bounds for positive atoms cannot be carried over to a difference with severe cancellation.
3. **Radial integral.** The infinite grid trapezoidal approximation for exp(x) exp(−a exp x), a≥μ, has absolute error at most 2/[a cos δ (exp(2πδ/Δ)−1)] for mesh Δ and δ∈(0,π/2). One derivation expands the periodic sum into Fourier coefficients and shifts the integration contour by ±iδ. The absolute integral along the shifted line is 1/(a cos δ), giving a geometric bound on the nonconstant coefficients. Apply this mode by mode with δ=π/4. Simpson's rule is (4T_Δ−T_{2Δ})/3 for infinite trapezoidal sums T. Even at spacing .1 the exponential term makes this negligible for the reported resolution, although larger than a calculation using only .05. validate.py stores the single-grid estimate in its diagnostic. Truncating the log grid at 9.2 suppresses the upper tail by exp(−μ exp 9.2). At the lower end even the shortest separation needs at least thirteen jumps. For mean jump count b≤2.5 w_X exp(−4), the Poisson tail is at most (eb/13)¹³. This applies also to earlier times. We directly compared a finer main grid and a conservatively sampled check grid. The relative change was below 1.2 × 10⁻¹³ for the three-receiver values.
4. **Angular integration.** The independent conservative grid in CHECK_RULE uses a midpoint sum on the symmetric period. For t≤260 this has 3,072 nodes. For larger t the full period has at least 30√(50.5t+5×535) nodes, of which we retain the central region up to √[96/(10t)] in |k|. A periodic midpoint sum aliases walk probabilities at multiples of this period. On the tilted distribution the centered variance is bounded by V=50.5t+5n. For jump magnitude at most five, the centered log moment-generating function at ±a is at most Va² exp(5a)/2 by Taylor's inequality. An exponential tail bound at a=.05 for the smaller times or 6/√(50.5t+5×535) for the larger gives negligible alias mass. For the unshifted transverse offsets one subtracts at most five from the required excursion. In the central lobe 2(1−cos5k)≥100k²/π². In the next lobe the combined symbol is at least .5(1−cos(2π/5))−.25π²/400 >.339 by the same quadratic bound about 2π/5 and the .5 Lipschitz constant of the nearest link term. For |k|≥3π/5 the nearest term alone is larger. Thus the omitted nodes have very small absolute weights. The relative change between the production and conservative angular calculations stayed below 4.2 × 10⁻¹⁴ on the displaced-source values. These are consistency checks, not directed-rounding intervals.
5. **Temporal calculation.** direct.cpp and pulsecloud.cpp use the actual tick recurrence. The axial coordinate is advanced explicitly. On the other axes, expand in Chebyshev polynomials of their weighted mean adjacency. Multiplication by that operator takes half the neighboring coefficients with the zeroth term corrected for T₁T₀=T₁. The resulting coefficients are contracted against the transverse spectral moments computed by the recurrence in [R87](../../round87/dimension/methods.md). This is an exact symmetry and polynomial reduction in real arithmetic for the specified data. The direct point tests use w_X=1, the remaining weight two shared equally, and the same first-arrival path amplitudes h^(2t) at t=25,49,97. For the distributed test each transverse direction has weights (.2,.6,.2) at offsets (−1,0,1). Three axial positions 35,37,42 are driven with strengths .15,.35,.50 and delays 1,7,4 blocks. All weighted measurements are formed after propagation, independently of the screened calculation. Direct point and signed tests agreed with that calculation to within 1.8 × 10⁻¹⁰ relative. The distributed trial results are listed in validation.json.

## How signed sources defeat the interpretation

For a continuum screened response with common isotropic spatial coefficient D,

    G_d(r) = ∫₀^∞ exp(−μt) (4πDt)^(−d/2) exp(−r²/(4Dt)) dt.

On the positive axis a transverse second derivative equals G′_d(r)/r. Differentiating the integral gives −G′_d(r)/r=2πG_{d+2}(r). With anisotropy one first rescales coordinates and absorbs the resulting fixed factor into the source. This identity holds for every positive μ. Equivalently the retarded continuum Green functions agree under the same operation whenever their temporal transforms give those kernels. The transverse profile −1/2,1,−1/2 approximates minus half a second derivative. This cancellation of the leading far amplitude invalidates the positive-source hypothesis.

For the five original 2D weights the signed nearest-neighbor test gave raw dimensions 4.529, 4.760, 4.333, 5.566 and 4.429. Only two rounded to four. The other three failed that particular forecast. None recovered two. The secondary fit restricted to dimensions 2,3,4 returned four every time. In a separate matched-axial-speed direct test the same difference produced 4.260. A subsequent inspection increased the transverse spacing to five and found 4.283–4.320 across all five original weights. This was an exploratory check following the failures. It gives no exact two-dimension shift theorem for the lattice.

## Exact one-sided source ambiguity for finite times

Retain X,Y and all five counter values. Both marked axes have weight .75. In four dimensions take two additional commuting axes of weight .75 each. In three dimensions take one additional axis of weight 1.5. The incidence weight and the checkerboard trajectory agree. All hidden and marked operators commute with each other across the split into marked and unmarked factors. No commutation of X and Y is assumed.

Let H denote the hidden normalized operator with one-axis symbol .2 cos k+.8 cos5k. For two hidden axes use the arithmetic mean of their symbols. Let μ and ν be their respective point spectral measures. The target receives a point impulse in the hidden coordinates and has genuine point sensors there. The three-dimensional alternative uses a signed hidden source f=P(H)δ and exactly the same point observation δ. To reproduce all marked readings through degree L, solve

    ∫ T_i(x) P(x) dμ = ∫ T_i(x) dν,       i=0,…,L.

Expanding P in T_j up to L gives the Gram matrix G_ij=(μ_{i+j}+μ_{|i−j|})/2, with μ_j the jth Chebyshev moment. It is positive definite because a nonzero polynomial cannot vanish on the interval of support of μ. On the stated finite periods, the relevant moments agree with the unwrapped ones. Thus a solution exists at every finite horizon with sufficiently long hidden periods. The hidden profile can reach 5L sites from its center. Unlike the [earlier matched-filter test](../../round87/dimension/methods.md), the source alone is changed and no observer profile must be tuned.

Each tick of the first variation increases the degree in H by at most one. The marked coefficients can be matrices on the entire counter-sensitive XY plane. Therefore all finite records through degree L agree for any common marked launch and any marked point receivers at the hidden origin. The result is unaffected by arbitrary marked-only moves on either channel. Receivers at independently chosen hidden coordinates, autonomous nonlinear feedback and finite support fixed independently of the horizon are outside this proof.

At L=2800 we used hidden periods 30,000. The Gram residual and an independent reconstruction of all moments by propagating coordinate-space vectors were each below 2.11 × 10⁻¹⁵. The source has norm 1.231, total positive weight 4.1414 and total negative weight −4.1419. The separate spatial check used 400-site marked periods, a unit acceleration at a specific counter and an explicit X,Y,z evolution with hidden Chebyshev coefficients. It measured x=0,5,10,20,40 at y=0 across all five counters for 36 ticks. The 900 samples agreed to 1.53 × 10⁻¹⁶ absolute. Replacing the fitted source by a point produced a maximum mismatch of 0.00952 away from the launch. The maximum counter-shifted signal away from launch exceeded 2.12 × 10⁻⁶, so the agreement includes nonzero arithmetic-sensitive propagation.

## Reproduction

Run sh replay.sh from this folder to verify the analysis and stored observations. Run sh replay.sh --fresh with a C++17 compiler and Python 3 to reacquire all data. The fresh replay from a directory without input or output data took about 86 seconds and gave identical checksums. Cross-platform floating-point differences can affect byte equality. The study retains dated-by-order protocols and local hashes for the [primary test](protocol.md), [convex enclosure](bounds.md), [unknown origin](origin.md), [one-sided profile](hidden.md), [direct controls](validation.md) and [absolute precision](gain.md). Hashes do not independently certify timing.
