# A neutral long wave can carry a product modulo five

A pair of prepared counter waves feeds the same low-frequency sector that responds to the imposed source in [the critical alternating model](../../round72/topband/report.md). The first allowed term in this geometry is cubic. Traversing a rectangular loop with one wave transfers the product of the side lengths modulo five into the phase of a long wave measurable after averaging over the counter. The loop implements the arithmetic. The unforced nonlinear dynamics transfer the answer to a different observable.

At axial periods 228 and 838 all 25 paths gave the predicted answer at the scheduled observation. These paths produce only five distinct input phases. The demonstration requires a prepared reference wave, a selected background, two distributed plane waves and a spatial Fourier measurement. The phase carries a signed coherent response. No gravitational mass, static isolated object, inverse-distance radial profile or necessity of the arithmetic for all long waves follows.

## The field and the selection rule

Use the positive spatial Laplacian L of the twisted graph with short weight κ = .20890894205034952, five-step weight 1, time step h = .2 and local force F(u) = −u + .1 u log(u²). Each Y step adds x modulo 5 to z. The periodic background is σU with σ = (−1)^(x+y+w) and U repeating A, B, −B, −A followed by the opposite sequence. The two positive samples are approximately 84.79318772 and 35.20998365. With v = u − σU and D = .8 − .2 log |U| the central second difference divided by h² is

    δ²v = −(L+D)v + R
    R = .1 σ v²/U − v³/(30 U²) + O(v⁴).

The computation evolves the exact nonlinear remainder .2[(σU+v) log(1+v/(σU)) − v] for the tested amplitudes. This uses a perturbation variable to avoid round-off from subtracting the large checkerboard. It uses no truncated force.

Take even periods 10 in x and y and even axial period N. Use the exact invariant subspace depending on x mod 5, z mod 5, w and σ. Every edge flips σ. The short Y edges rotate z by ±x. Keeping both parities gives 50N dynamic entries per slice. Let η = 2π/5. Perturb both launch slices by

    ε [a exp(iηz+ikw+iφ₁) + b exp(2iηz+iℓw+iφ₂) + complex conjugates].

The first-order waves have no σ dependence. Their neutral mean vanishes. Their squares can have zero counter index, but at second order the σ factor kills their projection on an ordinary axial wave averaged over both parities. The quadratic modulations are retained when computing third order. This differs from [the neutral pair](../../round73/selfsource/report.md), which starts with both ordinary and checkerboard components at first order.

At cubic order 1 + 1 − 2 = 0 allows the neutral wave at q = 2k − ℓ. Its phase contribution is 2φ₁ − φ₂. Both the local cubic interaction and the two successive quadratic interactions contribute.

## A multiplication experiment with no external drive

Set q = 2π/N, k = m q and ℓ = (2m−1)q. In the C++ experiment we generate each wave on the two initial slices. On the first wave alone we evaluate the pullback along a steps in X, b steps in Y, the inverse X steps and then the inverse Y steps. Here a,b denote the operands. The code walks the edges. Since the two Y legs differ in x by a, the net displacement is ab in z. Thus φ₁ = 2πab/5 and φ₂ = 0. The independent second wave supplies the phase reference. We add no second-order correction in this experiment.

The detector takes twice the complex Fourier component at q of the field after averaging over x,y,z, with analysis factor exp(−iqw). The checkerboard cancels. The cubic prediction gives a negative real coefficient to leading accuracy. Read the phase of the negative observation against 4πp/5, p = 0,...,4. Reject magnitudes below 10⁻⁵ in units of ε³. We used ε = .01.

* N = 228 and m = 5 gave 25/25 at tick 112. Maximum phase error .000984 radians. N = 838 and m = 22 gave 25/25 at tick 416. Maximum error .003481 radians. The predefined limit was .05. Actual field amplitudes were about 3.65 × 10⁻¹¹ and 4.93 × 10⁻¹⁰, respectively, in a background with peak near 85. No noise tolerance is inferred.
* At N = 228 reversing the path order reversed every product. Applying the same path to both waves decoded zero every time. Under a shared shift, φ₂ = 2φ₁, and averaging over z removes the shift exactly. Omitting either wave gave 25/25 abstentions in each case.
* Removing the twist while retaining the prepared profiles gave one identical signal for all inputs. Its magnitude was about 58 times larger than in the twisted experiment. The phase decoder returned a constant nonzero class, coincidentally matching 4/25 products. Magnitude alone is insufficient. The untwisted launch is no longer a pair of matched transverse eigenmodes.

### Protection of the phase

The phase prediction survives beyond the leading interaction. At any fixed finite time in a neighborhood of ε = 0 the update is analytic because the background samples avoid zero. In a Taylor monomial let r,s count signed occurrences of the first and second waves, counting each conjugate negatively. The averaged Fourier output requires

    r + 2s = 0 (mod 5),        mr + (2m−1)s = 1 (mod N),        r + s odd.

Odd parity follows by reversing the perturbation while interchanging the two background parities and reversing the full field. This symmetry holds for the uncorrected launches. A monomial has degree at least |r|+|s|. The first permitted pair for these sizes is (2,−1). Every pair with r = 2 modulo 5 carries the same input-dependent phase. An exhaustive increasing-degree search finds the first permitted different phase at degree 27 for N = 228 with (−4,−23), and degree 83 for N = 838 with (−42,41). This bounds the first possible alias. It neither proves a nonzero alias coefficient nor gives a lower bound on the measured signal.

If 5 divides N, reducing both congruences modulo five forces s = −1 and r = 2 modulo five. There is a stronger exact argument. For p = ab the whole initial state is the zero-loop state translated by 2Np/5 axial steps and (1−2m)p counter steps. The axial shift is even, preserving the background. The dynamics commute with this translation. Every neutral q observation equals the unshifted one multiplied by exp(4πip/5), including beyond perturbation theory. A supplemental N = 440, m = 11 check gave 25/25 and a maximum complex relative residual 1.17 × 10⁻⁷ or less for that identity. The identity relates two signals. Their common magnitude could vanish.

## The cubic prediction

With counter index j the even five-site transverse eigenmodes f solve

    Lⱼ f(x) = κ [2f(x)−f(x+1)−f(x−1)+4 sin²(πjx/5) f(x)].

Normalize mean f² to 1 and take f(0) positive. We use the lowest even eigenmode for j = 1 and highest even eigenmode for j = 2, with eigenvalues .2159182571 and 1.3229679079. The axial eigenvalue is d(k) = 4 sin²(5k/2) + 4κ sin²(k/2). Each wave's full eigenvalue λ adds its transverse and axial eigenvalues. For time dependence solve

    v(t+1) = [2−h²(λ+Dₜ)] v(t) − v(t−1).

The four-step transfer eigenvalue exp(iθ) with θ between zero and π sets the phase per block and v(0) = 1 fixes the waveform. For q = 0 a stationary projected forcing term requires 2θ₁ − θ₂ = 0 on the branch studied. The gap changes sign from −.00000531 at k = .17295 to .00001625 at .17296. The numerical root k ≈ .17295246330457 gives θ₁ ≈ .77040543467, θ₂ ≈ 1.54081086934. We selected the smallest positive root from the scan of nine even branch pairs. Other detected roots and comparison twists are in results.json. The mesh scan does not certify absence of other roots.

For clarity write a and b for the transverse and temporal factors of the two positive waves. Write σc and σg for the second-order amplitudes of the (1,1) and (1,−2) pairs, suppressing their spatial exponentials. Since σLσ = C−L with C = 12(1+κ), solve

    (δ² + C − L₂ − d(2k) + D)c = .1 a²/U,
    (δ² + C − L₋₁ − d(k−ℓ) + D)g = .2 a b*/U.

Use the four-tick multipliers −exp(2iθ₁) and −exp(i(θ₁−θ₂)), respectively, since U switches sign. Each is a complex 20-variable linear system. These are the only second-order solutions needed at the selected output. Initializing those two particular terms on both slices removes their homogeneous transients. Other second-order terms generated by the nonlinear evolution do not contribute to this cubic output by the momentum and counter selection rules.

The complex source waveform H, with the factor of two used by the detector, and its projection K are

    Hₜ = meanₓ[−.2 a² b*/U² + .4(c b* + g a)/U],
    K = mean over four ticks of eₜ Hₜ.

Here e = (1,1−h²D₀,1−h²D₀,1) is the periodic zero-eigenvalue mode. At the first root the real parts of the three terms in K are −3.530489 × 10⁻⁷, +1.127273 × 10⁻⁹ and +1.700531 × 10⁻⁹. The sum is approximately −3.502211 × 10⁻⁷ − 6.82036 × 10⁻¹¹ i. In the untwisted comparison with its eigenvectors recomputed, the scanned resonances pair a constant x mode with a mean-zero x mode, giving zero by transverse orthogonality. This exclusion applies to those branches alone. Replacing the twist by 2 and changing the first charge to its inverse 3 modulo 5 restores the original result, as expected from relabeling.

## Direct checks of amplitude and duration

For q = 0 the predicted mean projected force divided by ε³ over M blocks is the real part of K times exp(i(2φ₁−φ₂)) times the mean of exp(i j (2θ₁−θ₂)) over j = 0,...,M−1. Directly summing the full nonlinear remainder and independently accumulating the change of mean field over adjacent slices give two measurements. In detail, for spatial mean v̄ the discrete Wronskian eₜ v̄(t+1) − eₜ₊₁ v̄(t) changes per tick by h² eₜ mean(Rₜ).

* N = 36 with k = 2π/36 has mismatch .00343045 radians per four steps. At ε = .01 and M = 16 the predicted scaled source −3.50031188 × 10⁻⁷ compares with measured −3.50030517 × 10⁻⁷ and Wronskian −3.50030426 × 10⁻⁷. Shifting the second phase by π reverses the sign. The isolated modes each give magnitude below 10⁻¹⁵. At ε = .1, .01 and .001 over 16 and 64 blocks the worst discrepancy was .110% or less.
* This finite-volume signal beats. At M = 512, 1024 and 2048 the sign was negative, positive and negative. At ε = .01 the latter two discrepancies, 1.59% and 1.44%, exceeded the 1% criterion. The follow-up at ε = .001 reduced each discrepancy below .017%. The perturbative prediction at fixed time has no uniform long-time guarantee.

For nonzero q the Fourier recurrence for the scaled output is

    Z(t+1) = [2 − h²(Dₜ + d(q))] Z(t) − Z(t−1)
              + h² H_(t mod 4) exp(i floor(t/4)(2θ₁−θ₂)).

Start with Z(−1) = Z(0) = 0. At exact resonance the leading periodic particular solution near q = 0 is eₜ K/[d(q) mean(e²)]. This is a linear prediction for a prescribed cubic source. The resonance continues numerically to small positive and negative q, with |K| near 3.50 × 10⁻⁷. The denominator is proportional to q² at small q. On a finite ring the wave numbers are discrete and detuned. At the first slow half-cycle the displacement from zero launch should be approximately twice the particular solution if detuning is small.

We selected (N,m) = (122,2), (228,5), (440,11) and (838,22) using the computed mismatch before running the nonlinear test. Read after 15, 28, 55 and 104 four-step blocks, respectively, by rounding π/θ(d(q)). At ε = .01 and .03 with the two predicted second-order terms included on both initial slices, every complex relative error was below .016% against the recurrence and below 1.50% against the simpler twice-particular estimate. The response magnitude in units of ε³ rose by a factor of about 46.9 between the smallest and largest cases. Omitting the correction at ε = .01 changed the recurrence comparison to at worst .369% error. That remaining agreement motivated the loop experiment with uncorrected launch.

The increasing response is a coherent transient tested over durations growing with box size. An infinite-volume static source at fixed amplitude does not follow. In the uniform case the projected forcing can drive secular motion. In both cases backreaction can invalidate the assumed input waves.

## Replay

Run `shasum -a 256 -c protocol.sha256 waveprotocol.sha256 loopprotocol.sha256`, then `python3 run.py` and `shasum -a 256 -c replay.sha256` in this directory. Python uses only the standard library and compiles direct.cpp with a C++17 compiler. Byte checks are machine dependent. Results use complex pairs [real, imaginary]. In the loop diagnostics the phase error is defined relative to the nominal loop sign and a negative baseline. It is not a success metric for omitted waves or deletion of the twist. The latter controls test abstention and input independence, respectively. Each protocol records the preceding exploratory observations. The long-window weak-amplitude rerun and N = 440 translation identity are supplemental checks.

