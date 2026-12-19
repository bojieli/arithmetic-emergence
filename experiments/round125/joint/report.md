# A rotating clock detects a modular product in the same freely evolving field

**At reduced time .8 the neutral signal returned all 150 expected products with or without the clock. At time 3.2 the spatial variation of the clock phase also returned all 150.** Its average phase shifted but was insensitive to the first operand by symmetry. The weakest successful phase modulation was about 1.9 × 10⁻¹² radians. A detector requiring 10⁻¹⁰ radians recovered only 30 of the 150 cases.

## One trajectory for all three excitations

Use the [period-five tile](../../round121/lift/report.md) in x,y,z,W. It embeds in the full 25-counter graph by repeating every residue. Each short Y step changes z by qx. On this tile the fifth links have vanishing differences. The unit-edge Laplacian weight is K=.20890894205034952 ε², the fifth weight is H=1+.20890894205034952−K, and C=12(K+H). Let P average over counters, T=I−L/C and r be the deviation from the undriven carrier divided by ε. Define s=TP r and v=(I−P)r+s. The [affine bond law](../../round119/affine/report.md) uses γ=.001 and normalized saturation s/√(1+s²).

We include the [local quartic potential](../../round124/local/report.md) in physical units, Σ S⁴/4 with S=εs. It contributes −ε² T(s³) to the normalized acceleration. There is no coefficient set by the box size. A uniform normalized .1 offset at ε=1/8 changed the first mean update by −6.249999998 × 10⁻⁷ against the predicted −6.25 × 10⁻⁷ relative to the quartic-off control. This verifies its implementation. These short, initially neutral-mean-free launches do not establish its long-time stabilizing effect.

Write δ=2π/5. On the previous and current normalized slices add the [original arithmetic signals](../../round121/slow/protocol.md)

    A = .1 1{x=a,y=0} cos(δz),
    B = .1 1{y=b} cos[δ(z+W)].

The second input selects a row. The five b=0 pairs in each grid overlap at the first column. The other twenty pairs start disjoint. In addition, put a freely rotating probe in the second counter harmonic. For q=±1 its complex shape is

    ψ = χ(y) exp[2iδ(z−qxy)],
    χ(0)=1,    χ(1)=⋯=χ(4)=(√5−1)/4.

The positive Laplacian eigenvalue is K(5−√5)/2. For the untwisted control q=0 use exp[iδ(2z+y)] with that same eigenvalue. The shape is invariant under the shear that moves the first input between columns.

Let M be the four-step transfer of the free clock mode, obtained by multiplying the centered-step matrices with first row (2+.04(f′(Uₙ)−λ),−1) and second row (1,0). Choose θ=arccos(tr M/2), c₀=.1 and c₋₁=.1(exp(iθ)−M₀₀)/M₀₁. Add Re(cₙψ) on those two slices. This initializes the positive rotating branch of the free linear problem. All later evolution is the nonlinear scalar recurrence with no forcing or resetting. The solver checks the eigenvector and transfer relation before running. All 706 primary trajectories stayed inside the affine interval, with physical peak at most .301.

## What the counter symmetry permits

The real field decomposes exactly into a counter mean and two complex pairs,

    r = m + Re[F exp(iδz) + G exp(2iδz)].

Every graph shift preserves each pair. On an edge the counter average of the squared difference of v equals

    (Δs)² + ½ |Δ₁F|² + ½ |Δ₂G|²,

where Δⱼ includes the edge's counter rotation in harmonic j. There is no direct product of F with G. The two charged components each obey a linear equation when the neutral history is held fixed. Their coupling occurs through that shared history. In particular, it is incorrect to evolve them with independent neutral fields and add the resulting trajectories.

The launch shear maps (x,y,z,W) to (x+a,y,z+qay,W−qab). It preserves ψ and maps the a=0 launch to the a launch. Hence the clock profile as a function of W translates by a known number of residues. Its average cannot distinguish a at fixed b. An axial first harmonic gains the phase qabδ. Rotation can break the reflection that makes the zero-column coefficient real. The accuracy of the doubled phase under rotation is therefore a test, beyond the exact translation identity.

## What is measured

For a real five-sample profile f define Z(f)=(2/5) Σ f(W) exp(−iδW). When |Z| exceeds threshold the readout is three times the nearest fifth-turn of arg(Z²), reduced modulo five. Apply this rule separately to the following profiles.

* The neutral profile averages the normalized deviation over x,y,z at each W.
* The local clock projection c(W) is twice the scalar field projected on ψ at each W divided by the squared norm of ψ there. Write c̄ for its mean over W. The clock phase profile is arg[c(W) conjugate(c̄)].
* The clock intensity profile is |c(W)/c̄|². Its constant background drops out of Z.

These readouts require the specified mode shapes, orientation, axial phase, synchronized sampling and a transverse average. Each uses only its own trajectory. To diagnose a change in the average clock phase we additionally compare c̄ with the clock-only trajectory at the same time. This comparison never enters a product decision.

## Primary measurements

The [protocol](protocol.md) uses reduced time t=.2εn at tick n. The main grid tests a,b=0,…,4 at ε=1,1/8,1/32,1/64 with q=1, plus all pairs at ε=1/8 for q=−1 and q=0. The 150 targets are thus 100 ordinary products, 25 negative products and 25 zeros. The 282 clock controls comprise 66 omissions with coupling and 216 interaction-off records including omissions.

* At t=.8 the neutral signal passed 150/150 in the joint experiment and 150/150 with no probe at both thresholds 10⁻¹² and 10⁻¹⁰. The minimum normalized joint magnitude was 4.85 × 10⁻¹⁰. The largest complex change on adding the clock was below 4.73 × 10⁻¹⁶ in the scalar implementation. At that same time the clock phase harmonic gave 150 blanks and the intensity harmonic recovered 90/150 at 10⁻¹².
* At t=3.2 the two clock observables each gave 150/150 at threshold 10⁻¹². The weakest phase modulation was 1.902 × 10⁻¹² radians and the weakest relative intensity harmonic 1.206 × 10⁻¹². No clock control activated. At 10⁻¹⁰, phase and intensity gave 30/150 and 90/150 respectively. At the separately scheduled t=6.4, ten intensity readings again fell below 10⁻¹².
* Relative to the clock alone, the average clock phase changed by −5.91 × 10⁻¹⁰ to −1.25 × 10⁻⁹ radians at t=3.2 for q=1. The maximum difference between the joint shift and the sum of the two single-writer shifts was below 2.68 × 10⁻¹⁹ radians in the residual solver. That tiny difference is a numerical diagnostic. The closure relation for the full nonlinear problem does not assert exact additivity.

## Testing the mechanism independently

The [second solver](modal.md) evolves the exact counter-mode equations. It stores the clock departure from its freely rotating solution, avoiding subtraction of two order-.1 fields. The neutral bond density is assembled from the three separate squares above. With z(W) the fractional complex correction to the free clock, its normalized residual is (z(W)−mean z)/(1+mean z). The phase and intensity changes can then be measured directly without differencing two large intensities.

At t=3.2 this solver agreed with every primary scalar decision at 10⁻¹². The largest absolute clock phase harmonic difference between implementations was 2.25 × 10⁻¹³. The largest doubled-angle discrepancy from the product for the scalar phase readout was .0414 radians and for the direct residual formulation below 6.76 × 10⁻¹¹. The distinction matters near the detection threshold. The scalar calculation alone does not support many significant digits for these small effects.

For a separate leading-order calculation, first propagate the arithmetic component freely. Its neutral forcing is γT times one quarter the sum of weighted squared first-harmonic differences. Propagate that source with the free neutral operator and call the resulting filtered field s₁. The clock response to it has edge forcing

    γ Σⱼ kᵢⱼ (s₁ᵢ+s₁ⱼ) Δ₂G_free.

Since s₁ is proportional to γ and quadratic in the write amplitude, the phase shift begins at order γ² times that amplitude squared. At t=3.2 this calculation missed the average phase shift by at most 1.69 × 10⁻¹⁸ radians in the main tests. It predicts no leading product contribution to the spatial average because the cross term of A and B carries W frequency one.

For ε=1/8, a=b=2 the average shift was −5.99638 × 10⁻¹⁰ radians. Halving γ or halving the arithmetic amplitude reduced it to −1.49909 × 10⁻¹⁰. Doubling γ gave −2.39855 × 10⁻⁹. Reversing γ preserved the shift and reversing the clock spin reversed its sign. Doubling the probe amplitude or changing its initial phase by .731 radians left the shift unchanged at the displayed precision. The receiver can distinguish a product-dependent spatial modulation even when the aggregate phase is largely additive.

This is evidence for an indirect response in a prepared rotating mode. The study has no moving observer, local clock comparison, noise model or proof of universal time dilation. In particular, the small phase shift alone cannot establish gravity.

## Reproduction

Use `sh replay.sh` for saved observations or `sh replay.sh --fresh` to compile and rerun both C++17 solvers with Python 3. The primary archive follows acquire.py case order, with six binary64 samples per launch containing tick, peak, rotation angle and five values each of the neutral, real and imaginary clock profiles. The modal archive follows modal_acquire.py order and contains exact and perturbative records with six samples each of the neutral and two fractional correction profiles. Both archives are little endian. The full clean replay matched all saved checksums.
