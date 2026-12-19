# Which frequencies remain when low-order nonlinearities are removed?

A weak oscillation changes the local slope of the force. If the first change depends on the nth power of the oscillation, its harmonics occur at frequencies n, n−2, … times the original frequency. Each positive harmonic can couple two oppositely rotating perturbations. This predicts a family of potential resonance bands, including a slower pair after the order-3 correction in R86.

## Derivation

Let F be the onsite force. At each signed sample a of the tuned orbit require the original F and F′ and zero Taylor coefficients of orders 2 through n. With displacement e the leading change in F′ is c(a)eⁿ, with c(a) = .2(−1)ⁿ⁻¹/(n aⁿ) for the modified logarithm. Thus the first nonlinear term of F is c(a)eⁿ⁺¹/(n+1).

Use the eigenbasis and eight-step period of [R87](../../round87/secondband/report.md). Write the first-order carrier displacement at intra-block sample j of block k as ε times the real part of wⱼ exp(i k Θ), where Θ is the carrier perturbation phase. The harmonic l of its pth power has coefficient

    H(p,l,w) = choose(p,r) (w/2)^r (conjugate(w)/2)^(p−r),
    r = (p+l)/2,

with H = 0 when r is not an integer between 0 and p. The possible positive harmonics for p = n are n, n−2, … . For each such l, find the spatial mode with unperturbed phase θ = lΘ/2, when it exists.

Use three forced responses starting with zero data over a block. Each uses the tuned linear recurrence, with the forcing added to the acceleration before multiplication by h².

1. For the carrier, use c H(n+1,1,w)/(n+1). Project its final state onto the positive carrier eigenvector and divide by the initial positive carrier coordinate rotated by exp(iΘ). The imaginary part is the carrier phase shift β per εⁿ.
2. For the spatial phase shift use c H(n,0,w) times the unperturbed positive spatial solution. Project onto the positive coordinate and rotate back by θ. Its imaginary part is α.
3. For the coupling use c H(n,l,w) times the conjugate spatial solution. The magnitude of its positive output coordinate is g.

Let G = g |ε|ⁿ and δ = θ − lΘ/2 + (α − lβ/2) εⁿ. The same two-mode averaging calculation as in R87 predicts log singular gain asinh(|G sinh(ms)/s|) for s² = G² − δ² and m blocks. For odd n both first phase shifts vanish by parity. In the n = 3 experiment we added the next phase correction by applying steps 1 and 2 to order 4. This correction does not require order-4 resonant coupling at an odd harmonic.

The leading approximation assumes an isolated resonance, smooth motion in one Taylor neighborhood at each sample, and observation times of order |ε|⁻ⁿ. For a nonresonant harmonic with phase mismatch Δ fixed away from multiples of 2π, geometric sums of its unmodulated factor are bounded by 2/|1−exp(iΔ)|. Summation by parts preserves a bound on finite slow-time intervals for coefficients with bounded total variation. Terms of size |ε|ⁿ⁺¹ summed over |ε|⁻ⁿ steps are of order |ε|. This explains the leading averaging approximation. It supplies neither an all-time bound nor a guarantee that a particular projection g is nonzero.

## Numerical tests

For n = 3 the calculated coupling coefficients at l = 1 and 3 were 20.37698 and 5.77609. The corresponding central wavelengths at zero offset were 3682.52 and 1227.48 sites. At ±.7% and ±1% launch offsets we tested five scaled frequencies for each harmonic over eight predicted growth times. The largest log-gain error divided by eight was 6.63% and 7.98% using the leading centers. The next phase correction reduced these errors to .233% and .134%. For n = 4, l = 2 the corresponding error at ±1% was .250%. This is only one of the order-4 harmonics.

We tested the full nonlinear field at ±1% by adding a sine to both initial samples of the order-3 checkerboard. The first sine of period 3680 was observed for 3,140,800 ticks. Its peak gain at seed amplitude 10⁻⁶ was about 412 at positive offset and 782 at negative offset. The fourth sine on 4910 sites, wavelength 1227.5, was observed for 11,080,160 ticks. Its gains were about 2,134 and 2,119. Changing either box length by ten sites in either direction kept gain below 3.2.

All 24 primary comparisons at amplitudes 10⁻⁶ and 10⁻⁵ agreed with tangent peak predictions within .355%. At amplitudes 10⁻⁷ and 10⁻⁴ the largest discrepancy was below .98%. We measured the sine every eight ticks while tracking local amplitudes every tick. The maximum displacement from a signed sample was below 1.63, inside the corrected force interval. Both signs and all amplitudes use an exact invariant ring reduction without an external source or spatial mean.

## Replay

Run `shasum -a 256 -c protocol.sha256`, `python3 theory.py`, `python3 run.py`, `shasum -a 256 -c nonlinear.sha256` and `python3 nonlinear.py`. The tangent calculation uses C++17. Fresh CUDA reconstruction of nonlinear.log uses `sh launch.sh` on cloudml GPU 2. Each log row contains index, peak sine amplification and maximum deviation from a carrier sample. Row order is amplitude, harmonic, detuning sign and period. The validator compares the 48 physical runs with the frozen integer-period tangent predictions.
