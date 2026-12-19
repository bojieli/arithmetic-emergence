# Does the added energy term introduce a resonance at weak bias?

**No new charged resonance appears in the tested homogeneous weak fields. A neutral instability already present in the original model survives unchanged.** At a mean offset of 0.04, the value used in the extended clock experiment, a pair containing a 1,800-site sine grew by a factor of 8.82 in an unforced test over 32,768 ticks. That factor measures a four-dimensional phase-space response, not a growth factor for each launch or an exponential rate. A direct nonlinear calculation reproduced it.

For the charged modes there are two distinct results. A bound excludes exponential growth for *all* charged spatial eigenvalues in a specified family of periodic references. Unforced backgrounds generally drift. On these we tested a finite duration at selected eigenvalues. Neither test establishes stability for a localized or already charged background.

## What the coupling changes

Use the [clock lattice](../../round104/clocks/methods.md) with five residues, h = 0.2, κ = 0.20890894205034952, unit fifth-hop weight and **positive** Laplacian L. With this sign convention the original acceleration is −Lu+F(u), F(u)=u(−1+0.2 ln |u|). Put C=12(1+κ). The projection P averages the five residues at each visible site and repeats their mean five times. Let T=I−L/C, w=(I−P)u and S=TPu. The potential change and its negative gradient are

    ΔV = −γ Σᵢ Sᵢ wᵢ (Lw)ᵢ
    Δa = γ [TP(w·Lw) + S·Lw + L(S·w)].

Here dots denote pointwise multiplication. L and P commute. Both last terms have zero residue mean. We compare γ=0 with γ=0.001.

A background independent of the residue has w=0. The new acceleration and its derivative in any neutral direction vanish exactly. This holds even without a spatial symmetry. For the homogeneous pair u=μₙ+σUₙ, where σ=(−1)^(x+y+w_index), the filter T removes σ and leaves S=μₙ. The charged variation therefore gains exactly 2γ μₙ L. In particular the undisturbed checkerboard with μₙ=0 has the same entire first variation for both laws.

Let e be an eigenvector of L at λ. Since each hop changes checkerboard parity, σe has eigenvalue C−λ. For perturbations f e + g σe, let dₙ and bₙ be the half sum and half difference of F′ at μₙ+Uₙ and μₙ−Uₙ. Denote by 𝒟 the centered second difference divided by h². In the charged sector,

    𝒟f = [dₙ − (1−2γ μₙ)λ] f + bₙ g
    𝒟g = [dₙ − (1−2γ μₙ)(C−λ)] g + bₙ f.

For neutral perturbations set γ=0 in both equations including when the full coupling is enabled. Every step is symplectic since its acceleration matrix is symmetric.

## The periodic reference and its limits

The mean does not generally remain fixed when a real perturbation is released. For a separate local diagnostic prescribe its four-tick mean Φ, with μ = (v,w,w,v) and U = (a,b,−b,−a) followed by sign reversal of U alone. The eight-step state closes with a tiny spatially constant acceleration J. It is used only to define this reference. Denote the half sum and half difference of F(v±a) by f₀ and g₀, and define f₁,g₁ from F(w±b). We solve

    50(w−v) = f₀−f₁,     v+w = 2Φ
    25(b−a)+Ca = g₀,     25(a−3b)+Cb = g₁
    J = −(f₀+f₁)/2.

At Φ=0.04 we need J ≈ 2.54 × 10⁻⁹. At Φ=0.20 this rises to 3.17 × 10⁻⁷. All main unforced tests below set J exactly to zero. A constant offset inserted into F′ while treating the carrier as fixed would miss both the parity mixing and the change in the carrier.

The four-tick tangent map followed by reversal of g and its previous sample is M. The eight-tick map is M². The two frequency pairs are obtained by solving for z=ρ+1/ρ in

    P(z) = z² − tr(M) z + [(tr M)² − tr(M²)]/2 − 2.

Two distinct real roots strictly between −2 and 2 imply four distinct unit-modulus multipliers of M and bounded linear evolution for every number of periods.

## A charged spectral gap and a uniform stability bound

The arithmetic twist removes the charged modes from the dangerous end of the spectrum. Fourier decomposition in the residue gives r=1,2,3,4. Drop the positive longitudinal and fifth-hop contributions. The remaining transverse operator after transformation in y is κ(4−H), where H connects adjacent x sites with weight one and has diagonal 2 cos(k+2πrx/5). Group x positions modulo five, replacing each group of amplitudes by its norm. Cauchy–Schwarz on links bounds the top eigenvalue of H by that of its periodic five-site cell at the same k. This argument assumes the ordinary visible periods are multiples of five as in the experiments.

The cell characteristic polynomial is

    t⁵ − 10t³ + [15−10 cos(2πr/5)]t − 2 − 2 cos(5k).

For example, traces of powers one through four are 0, 20, 0, 140+40 cos(2πr/5). The fourth power counts four elementary loops of each orientation per starting point in addition to 28 backtracking walks. In the fifth trace only five consecutive identical moves survive, giving 10+10 cos(5k). Newton identities yield the displayed polynomial. For nonzero r it is positive and increasing from t=3 onwards. Thus λ≥κ, and pairing by σ gives λ≤C−κ. This argument covers the entire charged spectrum, beyond the two clock branches.

Here is a conservative proof for the periodic reference. Assume |μₙ|≤0.21 and each |Uₙ| within 0.1 of the corresponding nominal sample 84.79318772 or 35.20998365. All reference solves at Φ=0 and ±0.001, ±0.01, ±0.04, ±0.08, ±0.16 and ±0.20 met these bounds. The proof applies equally to any four-tick sequence in this envelope with the same parity closure, for |γ|≤0.001.

1. Ignoring off-diagonal mixing, the first recurrence coefficient x is within 0.004 of 2−λ/25. The same applies to its partner at C−λ. The absolute mixing coefficient is below 0.00005 since |F″(u)|=0.2/|u| and |u|>34.8. The numerical inequalities in certificate.py use rational upper and lower bounds on the logarithm.
2. Each x lies between 1.42392 and 1.99568. The uncoupled four-step trace is the product of the four x values minus the four cyclic adjacent products plus two. It increases in each x when all exceed √2, by direct differentiation. With equal x it is t(x)=(x²−2)²−2. Therefore each ordinary trace lies between −1.999242 and 1.931253. The sum of the two ordinary traces is at most −0.06609. To see this, use the upper envelope t(2.004−λ/25) for both. It is convex here, so their sum is largest at an endpoint of the paired λ interval. The sign reversal in M makes the two uncoupled z roots the first trace and the negative of the second.
3. Thus the unmixed polynomial is positive at both endpoints z=±2 by at least 0.00005217, and negative at the midpoint of its roots by at least 0.00109. Terms in tr M and tr M² containing an odd number of switches between the two modes vanish. Bound every remaining path by the unsigned single-mode matrix with first row (2.01+e,1) and second row (1,0), where e=0.00005. Take twice the sum of even positive powers of e in the traces of the fourth and eighth powers to allow both starting modes. This bounds the respective trace changes by 1.413 × 10⁻⁷ and 2.153 × 10⁻⁵. The resulting change in P(z) is at most 1.162 × 10⁻⁵ on |z|≤2, below both margins. There remains a root on each side of the midpoint, strictly inside the endpoints.

This bound concerns a repeated map. A product of different stable maps need not be bounded.

## The neutral instability and its physical wavelength

The neutral modes include λ near zero. Two folded frequency branches meet at λ ≈ 0.0003057093 at zero bias. For a weak bias their collision produces a complex pair of z roots. The coupling does not enter this calculation. At Φ=±0.04 the negative-discriminant interval is approximately 0.00029590 to 0.00031529. At the minimum of the discriminant the exponential rate is 0.00013786 per model time unit for the *held* reference. The longitudinal sine at period N has λ = 4κ sin²(π/N) + 4 sin²(5π/N). At N=1800 this gives 0.000307155, inside the interval. Many smaller boxes cannot represent this wavelength.

A supplemental calculation isolates the cause. In canonical mode ordering let M have blocks A,B,D,E where B,D exchange the two spatial modes. Symplecticity implies

    discriminant = (tr A−tr E)² + 4(det B + det D + tr(BD)).

In the neutral sector diagonal blocks are even in Φ while both mixing blocks are odd. At the zero-bias collision, differentiating just the mixing blocks therefore gives the entire quadratic term. Applying a single insertion h² μ′ₙ F″(Uₙ) to the uncoupled recurrences gives the local expansion

    discriminant ≈ [−0.6364301 (λ−λ*)]² − 2.379707 × 10⁻⁸ Φ².

The corresponding leading half-width is 0.000242388 |Φ| and the central rate is about 0.00344651 |Φ|. The values are numerical evaluations of derivatives, without a fit to the nonzero-bias sweeps. The expansion explains the observed effect for either sign. A static, homogeneous potential of indefinite duration is an additional assumption.

## What happens on release?

For every bias and both signs we released the reference peak mean v on both initial slices. The alternating amplitudes on those slices were either the original peak or the peak corrected at order Φ² using the two alternating equations above. No force or subtraction maintained the mean. A separate calculation kept the periodic reference. We propagated each linearized pair for 32,768 ticks and also scored the first 4,096. The charged tests used the two stationary lower angular branches plus 129 equally spaced λ values from κ to C/2. Each pair includes its high-frequency partner. Some interior test values may not occur on a particular finite graph.

Measure displacement and velocity as (uₙ+uₙ₋₁)/2 and (uₙ−uₙ₋₁)/h at four-tick intervals. In these coordinates a vacuum four-step matrix has equal diagonal entries by peak reflection. Divide velocity by √(−M₂₁/M₁₂) separately for each uncoupled mode to turn the vacuum motion into a rotation. For the resulting four-dimensional transfer R, the RMS gain over four unit launches is ||R||_F/2. It is one for vacuum. For λ=0, where this normalization is singular, we report the displacement from unit uniform displacement at zero velocity separately.

* The largest unforced charged RMS over all sampled biases and times was 1.0000084 or less with γ=0.001 and 1.0000030 or less in the original rule. In these same coordinates determinant one implies that the largest singular value σ satisfies σ²+3σ^(−2/3)≤4 RMS² by the arithmetic-geometric mean inequality on the remaining singular values. Thus the worst sampled directional gain was below 1.0051. Near-unit gain still permits phase shifts.
* At Φ=0.04 the corrected unforced neutral pair for N=1800 reached RMS 1.84810 through 4,096 ticks and 8.81954 through 32,768. At N=1200 and 2400 the corresponding long-record peaks were 1.0430 and 1.5482. With the offset held, the 1,800-site gain reached 14.21874. A finite gain does not determine an asymptotic exponent for a free mean. At Φ=0.20 the corrected mean changed sign by tick 7,352, so holding it fixed would substantially change this experiment.
* A direct nonlinear, neutral calculation at Φ=0.04 evolved both transverse parity classes at every one of the 1,800 longitudinal positions. We initialized each of the four basis states at amplitude 10⁻⁵, with no projection or force during evolution. The measured RMS peak 8.81958 agreed with the tangent estimate within 0.00045% relative. The negative offset is related by field inversion and exchange of parity classes.
* A separate nonlinear implementation on a 10 × 10 × 20 grid with five residues checked the full gradient. It measured the symmetric difference of opposite perturbations at 0.001 and 0.0001, both angular bands, zero or one longitudinal cycle, both rules and both signs of the initial ordinary peak offset 0.04. The maximum absolute discrepancy from the reduced tangent over all sites and the first 32 ticks was 5.08 × 10⁻⁹ or less.

The tests exclude one proposed failure of the new charged interaction. They leave the neutral resonance intact and do not test whether localized charged packets can feed it strongly, whether the resulting motion is universal, or whether nonlinear stability persists indefinitely.

## Replay

The [main protocol](protocol.md), [unforced test](unforced.md) and [nonlinear control](neutral.md) record the sequence of decisions. Run `python3 run.py` then `python3 check.py` with Python 3 and a C++17 compiler, followed by `shasum -a 256 -c replay.sha256`. These commands need no GPU or external data. Run `python3 crossing.py` for the supplemental expansion. Byte checks depend on floating-point environment.

In results.json launch kinds 0, 1 and 2 are uncorrected, corrected and held. Every mode row contains λ, early peak, full peak and terminal value. The neutral row order is uniform followed by N=1200,1600,1700,1750,1800,1850,1900,2000,2400. For charged modes we store the two clock rows and extrema over all sampled parameters. The direct comparison in check.json stores angular index, longitudinal index, seed, initial mean, γ, λ, worst absolute error and terminal lower coefficient. The direct controls initially revealed two indexing mistakes in the independent test programs, one involving x modulo five and one involving transverse parity. Both were fixed before the reported comparisons. Neither occurred in the spectral or unforced tangent calculations.
