# Recovering a drifting phase from the first frame

**The early record contains its own calibration for small phase differences.** On the original 50 × 25 × 5L graph with a five-state counter, the corrected reading recovered 600 of 600 products for the planned small slopes. The previous reading recovered 161. No extra wave, signal library, operand label or phase measurement at launch was supplied. The receiver still needs the wavelength, orientation, initial tick, common measurement origin across frames and transverse summation. It also needs a prior bound on a relative phase.

## What changed?

Use the [three-column preparation](../../round101/phase/protocol.md) with possibly unequal phases α₀, α₊, α₋ at columns a, 20, 35. Let D = 2α₀−α₊−α₋. In the linear drift test D = (2a−55)g. With δ = 2π/5, the [contact calculation](../../round101/aliases/report.md) gives the measured combination of three Fourier phases at contact as

    C ≈ δab + 2D      modulo 2π.

One tick after launch the separate waves have already experienced the nonlinear force. The average over the five counter values removes the fundamental and leaves a fifth harmonic. Let U be the Fourier coefficients of that early average summed over all transverse positions, using the same normalization as the contact detector. Define

    P = arg[U₄² conjugate(U₃₄ U₋₂₆)] ≈ 5D     modulo 2π.
    answer = nearest integer to (C − 2P/5)/δ, reduced modulo five.

Both combinations cancel the origin because their signed frequency sums vanish. The common phases also cancel. Use the principal value of P in (−π, π]. Division by five therefore introduces a branch choice. If 5D crosses π, the correction shifts by two residues. The observer cannot infer its branch from these two combinations alone. For example replacing D by D+δ and ab by ab−2 leaves both ideal readings unchanged. The [exact early symmetry](../../round104/slope/report.md) gives a related obstruction even with all early samples. This argument places a limit on a particular observer.

## Uniform bound after the experiment

For L divisible by 12 and at least 36, assume |D| ≤ 0.55 radians with a consistent choice of phase representatives. At L = 60 also require |α₊−α₋| ≤ 0.15, as in the planned small-slope study. Then every product is recovered even if each real **summed profile sample** has an arbitrary additive error of magnitude at most 1.875 × 10⁻¹². This concerns observation error. It does not bound errors in the update or position of a launch.

At tick one the linear terms vanish on counter averaging. B has period L/3 in this projection, so its Fourier coefficients vanish at 4, 34, −26. Each separate A column contributes F(.25 cos u) averaged over the counter. For F(r) = .008 r log|r| the expansion of log|2 cos u| gives signed coefficients of cos((2n+1)u) proportional to (−1)^(n−1)/(2n(n+1)) for n ≥ 1. Only orders 5j with j odd survive. The leading coefficient is −1/6000. The absolute coefficient ratio for order 5j is 24/(25j²−1). The negative signs cancel in P.

For target k and input m only terms with jm congruent to ±k modulo L can enter. No target is self-conjugate. The script bound.py checks these congruences using rational sums over odd j from 3 to 999 for the 114 allowed lengths below 1395. The tail for all three inputs is at most 3/1000 by comparison with the integral of 1/x². For L > 1394, no alias through j = 39 is possible since 34 × 40 + 34 = 1394 and none of the three indices is an odd integer multiple greater than one of another. The same integral from 40 bounds the total by 3/40.

The only coincident leading bins are 34 and −26 at L = 60. Their sum has magnitude 2 cos(5(α₊−α₋)/2) in leading units, greater than one under the extra condition. Its squared phase gives the required sum of pilot phases because the origin is an integer site displacement. With opposite pilot phases in the fifth harmonic this argument fails.

Each alias radius is at most .102, with weighted sum (weights 2,1,1) at most .300. Each calibration coefficient incurs at most 2 × 1.875 × 10⁻¹² × 6000 in additional relative error. The force cutoff below 10⁻⁵⁰ changes the force by at most .008 × 10⁻⁵⁰/e. The phase deviation in a unit disk of perturbations of radius r is bounded by arcsin(r), here below 1.01r. The total P error is below .31 radians. Thus |5D| + .31 ≤ 3.06 < π, and the calibration amplitudes exceed the 10⁻⁵ gate.

At contact use the [joint alias bound](../../round101/aliases/report.md) of .141 in units of the leading amplitude H. It uses absolute coefficients so independent phase shifts do not alter the estimate. Parseval bounds the Euclidean norm of the three measurement errors by √2 × 1.875 × 10⁻¹², below .052H even at H = 5.12 × 10⁻¹¹. No earlier detection can exceed the 10⁻¹¹ gate. At first contact each active component is within .193H of its ideal value, so the magnitude ratio test passes. The weighted error of C is bounded by

    (2 × .141 + √6 × .052) / √(1 − .193²) < .418.

The corrected phase error is below .418 + .4 × .31 = .542 radians, strictly less than π/5. The same magnitude bounds separate missing columns at the first event. This proof assumes exact initial profiles and exact evolution with the stated logarithm floor.

## Results and scope

The [planned sweep](protocol.md) had 1,000 active and 440 omitted launches. At |g| = .012 the corrected detector recovered 120 of 200. At .015 it recovered none of 200. All 1,000 results agreed with the predicted branch choice. No omission triggered. L = 84 used full updates and independently matched all reduced decisions. The other lengths used the exact zero projections of the isolated waves and direct nonlinear evaluations at the calibration and first contact frames.

The [additional test](extra.md) admitted unrelated phases subject to the D bound. All 150 active trials passed at zero noise and again with independent uniform noise up to the bound. All 66 corresponding omissions stayed quiet at both settings. At ±10⁻¹⁰ only 34 of 150 were correct at the scheduled time and eight omissions fired. The L = 60 cancellation control abstained on all 25 noiseless inputs. Full trajectories were used at L = 48 and 156. The remaining lengths used the reduced calculation. These counts are deterministic design checks and illustrative noise realizations.

Replay with sh replay.sh. The first two scripts import the archived phase reader and compile its C++17 simulation. In results.json each row gives L, slope (null means randomized), active, old correct, corrected correct, false controls, mistimed, worst calibration error, worst corrected phase error and branch matches. In extra.json the three noise settings list correct, wrong, mistimed, silent and false controls.
