# R603 — A matched detector can imitate two numbers, yet the same pulse certifies locality

The [R600](../../round600/abelian/report.md) tensor count and [R601](../../round601/nonlinear/report.md) harmonic obstruction survive the audit. The **full calibrated R601 pulse** works under a weaker assumption. The actuator and detector can be any unknown matched real vector in the component basis. Its earliest nonlinear moment forces it to be a coordinate if it matches the native data. Using just the two reported nonlinear numbers would leave an ambiguity. A detector with .99296 overlap with a coordinate on the 625 cell can imitate both. Five internal species on an Abelian base can reproduce the full dynamics exactly by regrouping components.

## The same pulse checks its own port

Take the same real scalar-per-label model with canonical kinetic energy, original potential, constant unit background and transitive symmetric positive semidefinite M with simple constant kernel. Let the impulse set velocity εp and read pᵀ(X−1) with that same p. Time, displacement and input units must be calibrated. Write d=Tr M/N, equal to every diagonal entry. Assume d is known from the isospectral class. Exact agreement through the first and third linear derivatives gives ‖p‖²=1 and pᵀMp=d. This uses just

    [ε] signal = t ‖p‖² − t³ pᵀMp/6 + O(t⁵).

For the quadratic coefficient, insert u=tp+O(t³) into v''+Mv=−u(Mu)−M(u²)/2 and contract with p. Symmetry combines the two terms. Thus

    [ε²] signal = −t⁴ (p²)ᵀMp/8 + O(t⁶),
    G = d − (p²)ᵀMp = ½ Σᵢ pᵢ² (p−eᵢ)ᵀ M (p−eᵢ) ≥ 0.

The identity uses each diagonal d. In fact, even at finite ε, the symmetric average of the ±ε displacement traces has this exact leading t⁴ coefficient times ε². At the native coordinate G=0. Equality requires p−eᵢ constant for every i with pᵢ≠0. Two such sites are impossible since eᵢ−eⱼ is nonconstant. A single site then requires p=eᵢ. This uses no positivity of individual edges, Fourier invariance of the port or choices within degenerate bands. It applies to signed or spatially diffuse matched profiles. Alternatively only the candidate diagonal upper bound d_candidate≤d_native is needed, since without equal d the left side uses the mean of pᵀMp and d_candidate. A different diagonal class, unmatched actuator and detector, hidden species without transitivity, unrestricted signal processing or extra nonlinear terms can change the inference.

Consequently fitting the entire single-port linear and second-order traces under the R601 hypotheses certifies a coordinate port first. Then the original weighted sum exclusion applies. A passive change of basis pushes forward both the pointwise product and the port and leaves the argument intact. Replacing the product by a new pointwise product in a rotated basis changes the physical law. An orthogonal conjugacy of Hessians alone does not transport that product.

## Matched imitation of the reduced summaries

For the R600 Abelian comparator take its normalized Fourier character coefficients for the port to be phases, i.e. p(x)=Σₖ zₖχₖ(x)/N, |zₖ|=1, z₋ₖ=conj(zₖ), z₀=1. Translated copies are an orthonormal basis, and replacing every matched input and output by these profiles leaves **all** linear transfers unchanged because the orthogonal circulant commutes with M. For Kⱼ=N Pⱼp define the measured contraction

    T'₁₁ⱼ = mean(K₁² Kⱼ) = Σ_{k,l in E₁, k+l in Eⱼ} zₖ zₗ conj(zₖ₊ₗ).

The R600 single-column even-force estimator and R601 pulse harmonic measure these contractions and their weighted sum. They need not equal the invariant Hilbert norm of the entire tensor for a mixed port. The actual Abelian tensor norm remains integer. Degenerate-band rotations alone leave the norm unchanged.

The lightest characters (0,y,±1,0) give 10 constant pairs, 20 opposite-charge pairs in the second band, 20 opposite-charge pairs at h=(5+√5)/16, and 50 equal-charge pairs in the second band. Set all phases to one except at (0,y,2,0) with angle θ and (0,2,0,0) with angle φ, and conjugates with opposite angles. Omit the last coordinate for N=125. Then

    T'₁₁₂ = 20 + 50 cos θ,
    S' = 10 f(0) + T'₁₁₂ f(b) + 20 cos φ f(h),
    f(z)=(2a+z)/(z−4a).

Here a and b are the lightest and second distinct positive squared masses. Solve for the two cosines using the native targets. The required angles are .88820845 and .86875601 radians. Both cosines are strictly interior, so the fit exists exactly for the exact targets. [enclose.py](enclose.py) extends R600's interval calculation to every output band and certifies −211.84103602 < S < −211.84103601 and cosines in (.63080317,.63080318) and (.64577686,.64577687). Numerical checks give T'=51.54015887025 and S'=−211.8410360116 for both sizes. This is a sufficient perturbation, with no optimality claim.

| N | central amplitude | ‖p−e₀‖ | largest stray amplitude | native early moment d | mixed (p²)ᵀMp |
|---|---:|---:|---:|---:|---:|
|125|.964797|.265342|.073832|.500000|.457850|
|625|.992959|.118665|.014766|.750000|.737935|

The readout changes only twelve Fourier phases but has nonlocal tails. Its early gap is .04215 or .01207. A second check within the matched orthogonal circulant family is ΣⱼT'₁₁ⱼ≤100, with equality forcing every pair phase to align, restoring the counts. Here the sum is 74.45570. The native value is 100 by projector completeness. The mixture also misses the native 19.86081 weight at .2856606. Thus agreement on two fitted numbers fails for both the full R600 band distribution and the full R601 trace.

### A conservative bound for arbitrary matched ports

Assume exact linear matching for all bands. Some i has (p−eᵢ)ᵀM(p−eᵢ)≤2G by the weighted average. Let mⱼ be the band multiplicities and δⱼ=‖Pⱼ(p−eᵢ)‖. Kⱼ at either port has cell rms √mⱼ by linear matching and sup norm at most mⱼ by transitivity and Cauchy. Its change has rms √N δⱼ. Expanding the product difference gives

    |T'₁₁₂(p)−T₁₁₂(eᵢ)| ≤ √N (2m₁√m₂ δ₁ + m₁^(3/2) δ₂)
                         ≤ √[2NG (4m₁²m₂/a + m₁³/b)].

Any Abelian control fitting the native T must bridge at least .459841 by parity. This requires G≥1.72×10⁻⁸ on 125 or G≥3.05×10⁻⁹ on 625. These are weak necessary bounds, far below the exhibited gaps. They use the extra R600 contraction, with no corresponding practical noise guarantee on R601 alone.

## Independent modular audit

[check.py](check.py) constructs the twisted graph directly, takes exact powers of 8M on one label and solves a rational Krylov recurrence. The first fourteen columns are independent. The degree-fourteen relation holds on the entire cell by translation, so it gives the minimal polynomial. Rescale to monic P for M. Reducing at the prime of R601 with √5→26 and √(70+2√5)→0 gives the light root l=13. The explicit radical for a supplies this reduction, and one can extend the prime to the other levels since denominators are powers of two. Modulo 61, P has a double root at l with residual factor U(l)=32, where U=P/(x−l)². These two colliding levels are a and its radical conjugate a*. Thus

    (a−a*) K₁  reduces to  N P(x)/(x−l) (`M`)e₀ / U(l).

Indeed before reduction the projector polynomial is P(x)/[(x−a)P'(a)]. For the resolvent use Z(x)=[P(x)−P(4l)]/(x−4l), so (M−4l)⁻¹=−Z(M)/P(4l). Contracting the squared reduced column with (I+6l(M−4l)⁻¹)e₀ gives residue **49** for (a−a*)² S, independently of R601's matrix elimination. In the 625 lift the extra shifts are 33 and 21. P(4l−shift) at shifts 0,33,21 equals 45,15,19 and P(l−shift) at the two nonzero shifts equals 34,51. This keeps every Abelian weight integral locally while the native value retains its pole in the W-constant sector. The frequency isolation uses the interval gaps established separately by R601.

## Species and the physical interpretation

Group the original labels into base (y,z,w) and species x∈ℤ₅. Base translations commute and preserve M. The x hop cycles the species at the same base site. The y hop translates by (1,x,0) at fixed species. The W hop is common. Dropping w gives the 125 case. This reproduces every coupling, kinetic term, pointwise nonlinearity and coordinate measurement with five real species per Abelian site. The code verifies the commuting generators explicitly. With exactly N total fields and a common integer number of fields per regularly translated site that number must divide N. Once one species is excluded the minimum possible is five, achieved here. This is a relabeling of the native law that retains species-dependent shifts and the underlying noncommuting symmetries. It does not turn the native system into a one-component Abelian convolution. Physics inferred from the test is the failure of that scalar regular action, without unique identification of the microscopic group.

Run `sh replay.sh` for results (`results.txt`). CPU checks use the full 125 and 625 cells. They include a generic matched port with only bandwise residue constraints and the exact modular calculation.
