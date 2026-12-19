# Which center measures transport?

The earlier intensity centroid moved faster than the neutral wave speed c on 13 of 240 intervals, even for two free packets. **Interference between the two frequency signs explains those 13 jumps.** We retained the original initial data and tracked the center of an exactly conserved charge. Every measured segment was subluminal. Ten of twelve runs passed both clock tests. The strongest two still failed.

## Where the apparent jumps came from

The [R134 launch](../../round134/clock/report.md) multiplies a traveling sinusoid by a compact real envelope. Its initial momentum uses the sinusoid's quadrature at a single central wave number. The envelope introduces neighboring wave numbers. Each requires its own quadrature to rotate entirely in one direction, so a small counter-rotating component remains.

For the first R137 case (`../../round137/gainclock/path.log`), γ = 0 and ε = 1/4, we Fourier transformed the exact initial envelope. At each wave number k we used the four-tick transfer M(k) and its eigenvectors (1,q₊) and (1,q₋), with q₋ = conjugate(q₊). If the launch uses quadrature q₀ and amplitude U, the counter-rotating part is U₋ = U(q₀ − q₊)/(q₋ − q₊). Each part was evolved by its own transfer eigenvalue and independently transformed back to real space.

The counter-rotating shares of summed squared amplitudes were just 0.0405% and 0.0303% across the two harmonics. These fractions are not energy fractions. The cross term in |U₊ + U₋|² is first order in the small amplitude. It redistributes intensity across a broad envelope. Consequently the first moment can change rapidly even when neither component travels that fast.

* Including interference reproduced the archived path within 1.44 × 10⁻¹² position units. The measured segment speeds ranged from 0.00885c to 1.32255c, with 13 violations.
* Adding the intensities of the two evolved signs separately, removing only their cross term, gave 0.678945c throughout.
* Keeping only the positive-frequency part gave 0.679424c throughout.

These two controls use a spectral decomposition available in the free problem. The main test below uses the unmodified real fields including both signs. [Spectral calculation](split.cpp) and output (`split.log`) are separate from the worldline solver.

## A local charge fixed by the symmetry

Let Aᵣ(W,x) be the discrete Fourier coefficient of the normalized real deviation u in the counter z, with factor exp(−2πirz/5)/5. Let Pᵣ be the corresponding coefficient of canonical momentum. At fixed neutral mean the [R129 interaction](../../round129/joint/report.md) is quadratic in charged deviations. The mean-dependent coefficient is independent of z. Translation in z commutes with all links. Summing over z pairs each r only with its complex conjugate. Thus the transformations Aᵣ → exp(−iθᵣ) Aᵣ for r = 1,2 independently preserve the potential including the scalar feedback. The affine restoring force and charged kinetic terms have this symmetry as well.

The associated signed charge at W, omitting a common Fourier normalization, is

    ρᵣ(W) = −Im Σₓ conjugate(Aᵣ(W,x)) Pᵣ(W,x).

We sum the two densities with equal generator weights and measure X = Σ W ΔX ρ(W) / Σ ρ(W), with ΔX = .2 ε. This is a choice of one conserved linear combination. Other relative weights also define charges. Every transverse x state enters before the phase projection. A rotation of one projected eigenvector alone need not be a symmetry of the interacting dynamics.

The drift adds a real multiple of P to A, leaving this charge unchanged pointwise. During the kick, the transverse contributions cancel at each W. For a forward axial link i to j = i + ℓ, define the directed current

    Jᵣ(i,j) = (gₙ²/ε²) Σₓ aᵢⱼ(x) Im[conjugate(Aᵣ(i,x)) Aᵣ(j,x)].

Here gₙ is the four-tick background factor, K = .20890894205034952 ε², H = 1.20890894205034952 − K and b is the local saturating scalar coefficient. The three link coefficients are

    ℓ = 1      K [1 − .8 γ (bᵢ + bⱼ)]
    ℓ = 4      −.2 K γ (bᵢ + bⱼ)
    ℓ = 5      H.

A kick of duration δ transfers δJ from i to j. The first moment increment therefore equals δ Σ ℓ ΔX J over forward links. We accumulated this independently of the measured charge centroid at every microscopic kick. Integer-time momenta average the incoming and outgoing half-step momenta. Equivalently we subtract half the current kick's moment increment from the post-kick measurement. At launch we subtract the entire initial half-kick to recover the centered input. These are simultaneous position and momentum samples on the leapfrog grid.

Across all moving and rest histories the largest relative charge drift was 1.49 × 10⁻¹⁴. The largest absolute discrepancy between the normalized first moment and integrated current was 3.82 × 10⁻¹³. The largest fraction Σ max(−ρᵣ,0)/Σρᵣ at sampled times was 0.02354%. Charge is signed. Neither positivity nor a pointwise speed bound follows from conservation, and c is the low-momentum neutral speed. These cases give empirical worldlines, with no general causal theorem.

## Repeating the clock tests unchanged

For each of the twelve original inputs we tracked X every .2 time units for 48 units and evaluated both projected phases at that same X. We kept the independent rest runs. For each segment we formed β = ΔX/(c Δt) and accumulated Δt √(1 − β²), with no clipping. We converted each moving phase to elapsed time in two ways. The constant method uses total rest angle divided by 48. The equal-age method inverts the full strictly increasing measured rest phase by linear interpolation. Each score is the maximum absolute cumulative discrepancy over the path divided by its final predicted time. The threshold is 1% for each method and each clock.

The original intensity paths still gave thirteen invalid segments in every case. All 2,880 common-charge segments were within 0.66864c and 0.71410c. In particular,

* At ε = 1/4, γ = .001 and amplitude .1, the predicted elapsed time was 35.14762. The two equal-age readings were 35.05764 and 35.07089, with maximum errors 0.263% and 0.222%.
* At γ = .25 and amplitude .1, both resolutions passed. The worst equal-age discrepancy was 0.532%.
* At γ = .25 and amplitude .25, both resolutions failed. At ε = 1/4 the worst constant and equal-age scores were 2.237% and 1.891%. At ε = 1/8 they were 2.440% and 1.930%. In that finer case the predicted 34.47382 units compared with equal-age readings of 33.80847 and 33.83849.

Spacing the path samples by 1, 2, 4 or 8 also gave ten passes in each test. The residual at high gain survives a conserved position definition. The observer still requires external position tracking, a calibrated rest history and continuous angle unwrapping. We have not shown that the position is unique, that the packet remains bound or that other internal clocks obey a universal timing law.

## Reproduction

Run `sh replay.sh` here with a C++17 compiler and Python 3. It checks the [protocol](protocol.md), regenerates [wave.cpp](wave.cpp) from a local copy of R134 and [build.py](build.py), and compares both computations byte for byte in a temporary directory. Results (`results.json`) include the archived inputs' measured intensity and charge paths, the phases, continuity diagnostics and the scores at all five spacings. Summary (`run.log`) lists d = 1/ε, amplitude, γ, old invalid count, new speed range, final predicted time, the two tuples (constant score, equal-age score, equal-age reading) and the primary verdict.
