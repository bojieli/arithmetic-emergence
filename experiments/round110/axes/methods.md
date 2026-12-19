# Derivation, controls and replay

This appendix supports the [dimension and clock comparison](report.md). It distinguishes the exact marginal checker from its rounded implementation. The [primary plan](protocol.md) preceded the normalized dimension scan. The interval proof, [high-d detector test](follow.md) and [measurement ratio](ratio.md) were developed after the primary scan.

## Shared dynamics and conventions

Use physical step h = .2 in space and time, τ = h², and d visible integer coordinates with even periods. X and Y periods are multiples of five. The counter z has period five. A positive Y step adds qx to z. The other axes leave z unchanged, and five-site steps preserve z. For a positive Laplacian L each bond contributes its weight times the central value minus its neighbor. Both signs of each displacement are included. On axis i the weights are sᵢκ and sᵢ for one and five steps. The main test sets sᵢ = s = 3/d. The split-axis control changes the individual sᵢ while keeping their sum three. P averages the five counter values and repeats the result. The update from [R107](../../round107/stability/report.md) is

    C = 12(1+κ),    T = I − L/C,    S = TPu,    v = (I−P)u,
    F(u) = u(−1+.2 log |u|),    γ = .001,
    (uₙ₊₁−2uₙ+uₙ₋₁)/τ = −Luₙ + F(uₙ)
                             + γ[TP(v ⋅ Lv) + S ⋅ Lv + L(S ⋅ v)]ₙ.

All products denoted by a dot are pointwise. The neutral checker σ = (−1) raised to the sum of the visible coordinates satisfies Lσ = Cσ, since each step has odd length. Its field σUₙ gives v = S = 0. In particular the extra force starts quadratically in perturbations about this orbit. The linearization is independent of γ there. A uniform neutral perturbation does change the linearized charged response.

Use U₋₁ = U₀ = A, U₁ = B, U₂ = −B, U₃ = −A and Uₙ₊₄ = −Uₙ. Put b = B/A. The checker recurrence and the marginal neutral mode give

    b + 2 − 1/b + log(b)/125 = 0,
    η − 1/η + log(b)/125 = 0,
    η = b + τ(C+.2),    log A = 5[1+C+(b−1)/τ].

For the neutral variational map, the first two transfer entries at zero Laplacian eigenvalue are 1+η and 1+1/η. These give four-tick trace two. The two positive scalar roots are unique by monotonicity. The numerical simulations use κ = .20890894205034952 and A = 84.79318771573914. The analytical statements for arbitrarily large finite d use the exact threshold. Even a tiny detuning can matter if a gap becomes comparable to the detuning.

## Spatial dispersion and magnetic twist

In a counter harmonic r, a Y step acquires a phase exp(2πirqx/5). A wave with spatial phases kᵢ per site therefore has a five-component X cell. For q = ±1 and r = 1,2 write t for the largest eigenvalue of the cell with diagonal 2 cos(2πrqj/5+kᵧ) and cyclic off-diagonal entries exp(±ikₓ). Its characteristic equation is

    Pᵣ(t) = 2 cos(5kₓ) + 2 cos(5kᵧ),
    Pᵣ(t) = t⁵ − 10t³ + (15 − 10 cos(2πr/5))t.

One obtains this by expanding the cyclic determinant. The two directed five-step cycles supply the kₓ terms. Multiplying all diagonal phases gives the kᵧ terms, and all lower powers of those phases cancel under j→j+1. Equivalently, the traces of powers one through four are 0, 20, 0 and 140+40 cos(2πr/5), which determine the remaining coefficients. At the origin the largest root tᵣ has Pᵣ′ > 25. The polynomial is increasing for t ≥ tᵣ, so no larger t occurs at any momentum. For zero twist the original one-site dispersion is recovered in the unfolded cell.

The eigenvalue for the bottom charged band is

    λ/s = κ[4−t+Σᵢ₍ᵢ>₂₎ 4 sin²(kᵢ/2)] + Σᵢ 4 sin²(5kᵢ/2).

At rest λᵣ = s ℓᵣ, with ℓᵣ = κ(4−tᵣ) equal to .2159182571 or .2887050574. For momentum p = k/h along one axis the quadratic coefficient of λ is s h²(25+κaᵣ), where aᵣ = 25/Pᵣ′(tᵣ) in the twist plane and one elsewhere. This follows from implicit differentiation. Both transverse curvatures are equal and the mixed quadratic terms vanish. These axes exhaust the eigenvalues of the quadratic form.

The implementation compared the root formula with power iteration on the complex five-site matrix shifted by 4I, using q r = 0, ±1, ±2, three axes and six nonnegative phase increments through .22. The maximum eigenvalue discrepancy after including the long steps was 4.45 × 10⁻¹⁶ or less. For q r = 0 all tested phases lie in the central unfolded branch. A zero twist has no distinct gapped rest clocks.

## Frequency and first-order response

Set x = 1+η−τλ and y = 1+1/η−τλ. Multiplying the four transfer matrices with top rows (x,−1), (y,−1), (y,−1), (x,−1) and bottom row (1,0) gives

    D(λ) = 2 + x²y² − (x+y)²,    θ = arccos[D(λ)/2],
    ω = θ/.8,    E = ω²,    u = 1 − D/2.

Here u denotes a scalar trace variable only in this derivation. The neutral speed is c₀² = s h²(25+κ)E′(0). The normalized charged coefficient of p² in ω² is

    Kᵣ = [E′(sℓᵣ)/E′(0)] (25+κaᵣ)/(25+κ).

A small uniform neutral field Φ has four samples Φ(gₐ,gᵦ,gᵦ,gₐ), with gₐ = 2/(1+η) and gᵦ = ηgₐ. This periodic shape solves the neutral first variation and has mean one. The added potential changes each charged stiffness to (1−2γΦg)λ. The on-site derivative also mixes a wave with its checker partner at eigenvalue C−λ. To first order the latter term is purely off-diagonal and gives no eigenphase derivative at an isolated root. Its four-tick transfer must include a sign reversal of the partner, since the alternating field reverses sign after four ticks. Accordingly the two ordinary traces coincide after closure precisely if D(λ)+D(C−λ) = 0. The interval check below excludes this coincidence at every tested rest eigenvalue and every integer d ≥ 2.

Differentiating the diagonal trace gives

    m = τ[xy(gₐy+gᵦx) − 2(x+y)],
    B = ∂Φω = −2γλm / (.8 sin θ),
    R(λ) = −B/(γω) = 2λm/(θ sin θ).

Thus the normalized rest response Rᵣ is R(sℓᵣ). In clocks.py paired() independently evolves both λ and C−λ through four ticks including the off-diagonal derivative, reverses the partner and extracts the closer trace root. Central differences at ±.01 agreed with B to 5.20 × 10⁻⁸ relative or better across 78 cases. Turning off γ gave zero odd derivative within floating arithmetic. The minimum absolute paired trace sum over those samples exceeded .034. Richardson differences with k=.001 and .002 gave maximum absolute error below 1.19 × 10⁻⁹ in the normalized Kᵣ.

## Why the rest inequalities hold in every dimension

[proof.py](proof.py) uses integer endpoints scaled by 10²⁰ with outward rounding. It brackets b by evaluating the signs of its defining function at .41524542946 and .41524542947. For log b use the odd power series in (1−b)/(1+b) through degree 55 with a geometric tail. The two bounds on η follow by the same sign argument. √5 is enclosed by squaring rational endpoints and used to bracket the two largest roots of Pᵣ(t) = 4. These calculations place 0 < sℓ₁ < sℓ₂ < .44 when 0 < s ≤ 1.5.

To avoid division by small λ, write M = 2+η+1/η and t = τλ. Then

    Q = u/λ = τ(M−2−t)[2M−(M+2)t+t²]/2,
    A(u) = θ/sin θ = Σ aⱼ uʲ,    a₀ = 1,    aⱼ = j aⱼ₋₁/(2j+1),
    J = (1−u/2)A,    R = m/(QJ),    E′ = 2u′ A/.64.

The series follows from u(2−u)A′ = 1−(1−u)A. Each coefficient is at most 2⁻ʲ. The proof bounds u by .15 and both discarded tails for A and its derivative above degree 18 by 10⁻¹⁸. Differentiating these regular functions and evaluating on 1,024 adjacent λ intervals gives

    .00665 < E″ < .00674,    .00330 < R′ < .00339.

The endpoint bounds then give 1 < R(0) < R(.44) < 1.001479 and E′(.44)/E′(0) < 1.003. The spatial ratios in the twist plane lie near .9932464 and .9956696. Multiplication by the temporal factor leaves both below one. The complementary axes have a spatial ratio of one. This proves the ordered curvature inequalities in the [report](report.md), independently of the numerical dimension scan.

For the paired trace sum, the derivative is negative on [0,.44]. The interval computation brackets its only crossing along λ = 3ℓᵣ/d between d = 2118 and 2119 in harmonic one, and between 2833 and 2834 in harmonic two. No integer hits it. This is an infinitesimal statement. Near a small trace separation a finite bias can require a coupled treatment.

## Inferring an unknown normalized weight from two shifts

For s = 3/d let ρ(s) = R(sℓ₂)/R(sℓ₁). Clearing the positive denominator R(sℓ₁)² in the derivative gives

    ℓ₂ R′(sℓ₂) R(sℓ₁) − ℓ₁ R′(sℓ₁) R(sℓ₂).

Applying the preceding bounds to both terms gives a strictly positive numerator between .0002214 and .0002661. Thus ρ decreases with integer d. The field amplitude and γ cancel when taking the ratio of the two fractional modulations at first order, provided the same weak nonzero field acts on both. The reported values concern these particular modes with known twist magnitude and common applied field.

For two candidate ratios a > b and independent bounded relative errors up to ε on each modulation, the worst-case intervals are disjoint precisely when

    (1−ε)² a > (1+ε)² b.

[ratio.py](ratio.py) brackets the equality using the certified ratios and integer bisection. The crossing lies between 30.556 and 30.557 parts per million for d = 2 versus 3, and between 15.245 and 15.246 for 3 versus 4. These bounds assume noiseless calibration of the theory, with no systematic finite-bias, preparation or band-identification error. They concern this observable alone.

The numerical check computes symmetric modulation at applied fields ±.0017, ±.01 and ±.022 from the coupled parity calculation. It divides each frequency difference by twice the unperturbed frequency and passes only the ratio of those two outputs to the nearest predicted candidate d = 2 through 12. The maximum absolute difference from the chosen ratio was 4.78 × 10⁻⁷ or less. The harmonic identities and candidate set were supplied. The three split-axis controls use the exact common rest eigenvalues of the lift below. The time traces of the generic nonlinear lift test are a separate check.

## Moving trajectories

For each harmonic, along X and along a remaining axis W if present, find the first upward crossing of ∂ω/∂p = v = f c₀, f = .5 or .68. The initial scan advances the per-site phase by .001 through .35, then bisects the first bracket. All targets were reached with phase below .109. The observed moving rate ν = ω−vp is evaluated on that trajectory. The momentum derivative cancels from its response to Φ at fixed speed. The two comparisons with a universal relativistic lapse are

    ν/[ωrest √(1−f²)],    −(1−f²)B/(γν).

Both ideally equal one. The first was .99790 to .99928 at half speed and .98820 to .99379 at .68. The second was 1.00419 to 1.00775 and 1.02956 to 1.04943 respectively, rounded. The finite-speed results rely on monochromatic group velocities and the chosen lapse law. They make no assertion about packet stability, a dynamical source, or large momenta. Relative speeds here use c₀ of each normalized model, whereas [the earlier R107 comparison](../../round107/lapse/report.md) used unit speed in its reference formulas.

## Nonlinear arithmetic experiment

[product.cpp](product.cpp) adapts [the R107 two-write simulation](../../round107/arithmetic/solve.cpp) to normalized weights. At initial time the two added real waves have amplitudes ten with phases 4θ+2πz/5 and 3θ+4πz/5, where θ = 2πw/(5N), N = 24. The first occupies x ≡ a mod 5 at y = 12. The second occupies all x at y = 12+Dᵦ with Dᵦ = 10, 6, 2, −2, −6. Write a and b independently from zero through four with optional omissions. Use q = 1, −1, 0.

The simulation evolves deviations from the neutral checker. The spatial periods are 10 in X, 40 in Y, and 120 in W. The received signal sums ten repetitions of the X period. The compressed coordinate n = w−Nz represents every counter and axial position because the phases and checker depend on this combination. For d > 3 extra axes enter exactly through their total parity. Translation by any vector of even parity among these axes preserves both initial slices. Their combined Laplacian adds 2s(d−3)(1+κ) times the difference from the opposite parity. The readout averages the two parities. In d = 2, remove W steps altogether and run the 24 choices of w as independent preparations, including the checker sign. This substitutes a series of launches for spatial encoding and assumes a controlled phase reference.

At each tick sum the counter average over X,Y. Let Z₁ and Z₂ be twice the Fourier coefficients with negative exponent at frequencies one and two per 24 samples of the profile. When both magnitudes first exceed 10⁻¹⁰, decode three times the nearest fifth turn of arg(−Z₁² conjugate Z₂) modulo five. The expected value is qab mod 5. In the primary test all 525 active records first crossed at tick two, including 175 zero-twist controls and 75 records using the d = 2 stack. The 231 omissions stayed silent. No earlier coefficient exceeded 1.27 × 10⁻¹⁴. The smallest active magnitude was 1.07 × 10⁻¹⁰, rounded.

For the perturbative prediction let zₚ = exp(2πiqab/5) and kᵢ be the normalized weight for i = ±1 or ±5. Sum over ordered pairs with i+j = Dᵦ. With launch amplitude e, [R107](../../round107/arithmetic/report.md) gives

    H = 20 τ⁴ e³ Σ kᵢ² kⱼ / (40 B²),
    G = 20 γ τ³ e⁴ (1−λ₁/C) Σ kᵢ kⱼ / (120 A²),
    Z₁ ≈ −H zₚ⁻² + G zₚ,    Z₂ ≈ −H zₚ⁴.

Here B is the checker amplitude at tick one, and λ₁ = 4s[κ sin²(π/N)+sin²(5π/N)] or zero for the phase stack. H scales as s³ and G as s² times the filter. The largest error in the predicted angle across the primary scan was below .00315 radians. The largest G/H increased from .06169 at d = 3 to .26803 at d = 12. For a product equal to two or three the leading first phase error boundary is G/H = sin(π/10). [follow.py](follow.py) tested new d = 13 through 16 at both thresholds. At d = 13 the original threshold missed two products per nonzero twist and ten zero-twist controls. At d = 14 through 16 it missed ten in each twist setting. At threshold 10⁻¹¹ the d = 13 cases all passed, and d = 14 through 16 each had four wrong products per nonzero twist. All omissions stayed silent. The phase test depends on this detector and gain convention.

## Exact extension and its scope

Let the two extra W coordinates have equal even periods and weights α, 1−α, with 0 < α < 1. Map every four-dimensional site to (x,y,w₁+w₂ mod W,z). Pulling back a three-dimensional field along this map commutes with P, L and every pointwise function. For the W contribution to L this follows because the two neighbors in a given signed displacement map to the same neighbor in three dimensions, with their coefficients adding to the original value. The checker pulls back because W is even. The full recurrence therefore commutes with this operation by induction, including the new interaction. Any readout on corresponding sites, or normalized across the additional coordinate, agrees exactly on such initial data. An unnormalized sum across all sites would instead reveal the replication factor.

[lift.cpp](lift.cpp) evolves both systems with explicit positions and counters. The new periods are 10,12,12,12 and there are five counter values. Each original slice starts with the alternating field and independent deterministic pseudorandom perturbations in [−1.5,1.5]. We used q = 1,0,−1 and α = .5,.25. All eight ticks were checked at every position. The maximum extra acceleration reached .148, and the maximum difference in that acceleration stayed below 3.92 × 10⁻¹⁵. The off-symmetry control adds a unit impulse at the origin of one four-dimensional current slice. At the next tick compare (w₁,w₂) = (0,5) and (2,3) with x = y = z = 0. These two sites map to the same three-dimensional position, but only the first is a fifth neighbor of the impulse. The measured difference was .02000 to .03001. Thus full access to the larger system can distinguish it.

## Replay

Run sh replay.sh from this directory with Python 3, C++17 and shasum. No third-party packages or original result arrays are required. The replay checks the local protocol hashes, computes the clock scan and the proof, runs the ratio decoder, acquires the nonlinear products and lift tests, and verifies the six JSON files. proof.json (`proof.json`) and the bounds in ratio.json (`ratio.json`) store scaled integer endpoints. Floating-point data and their byte hashes can differ across platforms. The hashes ensure local consistency and provide no external timestamp.
