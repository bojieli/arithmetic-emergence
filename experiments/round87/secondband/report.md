# Removing the first resonance leaves another

For the [order-2 law](../../round86/curvature/report.md) the second derivative vanishes at the four signed samples. A small carrier displacement no longer changes the linear force coefficient at first order. However, squaring an oscillation produces a constant and an oscillation at twice the frequency. This predicts a new resonance with roughly half the original wavelength and a growth rate proportional to the square of the detuning.

## Calculation

Over eight ticks of the tuned orbit let Θ be the phase of an amplitude perturbation of the alternating carrier. Let θ(λ) be the phase of a mode of positive spatial eigenvalue λ. As in R82, use the two-by-two transfer for the tangent recurrence. Write a positive-phase eigenvector as (z,1) and project any (x,y) onto that coordinate by (x − conjugate(z)y)/(z − conjugate(z)). The coefficient Θ is .02698517156 radians.

The order-ε carrier perturbation at sample j of block k is the real part of wⱼ exp(i k Θ) times ε. To obtain w, project the equal launch displacement (A,A) onto the positive mode at λ = 15, double it and propagate through the block. At sample value a the corrected slope perturbation is −.1 times the squared displacement divided by a². Its constant Fourier coefficient per ε² is −.05 |wⱼ|²/a² and its positive second harmonic is −.025 wⱼ²/a².

The constant term shifts the spatial phase by α ε². Multiply that term by the positive spatial solution at each step, solve the driven tangent recurrence with zero initial data over the block, project the result onto the positive mode and remove the factor exp(iθ). Its imaginary part gives α. The second harmonic instead acts on the conjugate spatial solution. The magnitude of its projected response is the coupling g. The cubic correction to the carrier orbit has fundamental coefficient −|wⱼ|² wⱼ/(80 a²). Its analogous phase projection divided by the launch coordinate gives β.

At θ = Θ this gives α = 20.4004861, β = −.0691276 and g = 7.9110424. In the rotating coordinates the mismatch is δ = θ − Θ + (α − β) ε². The two-mode generator has imaginary diagonal entries ±iδ and conjugate off-diagonal entries of magnitude G = g ε². With s² = G² − δ², its predicted log singular gain after m blocks is asinh(|G sinh(ms)/s|). This averaging formula is a finite-time approximation.

## Two tests

At five scaled offsets in and outside the band and both detuning signs, the largest absolute log-gain discrepancy divided by eight was .254%, .961%, 2.164% and 3.579% at 1,000, 2,000, 3,000 and 4,000 ppm. Each test used eight predicted growth times. The unshifted band center corresponds to period 1841.24. Inverting the shifted prediction for period 1850 gave a launch offset of 2,498 ppm.

We then tested actual nonlinear waves for 1,296,464 ticks, with no external source. The ring uses an invariant subset where the opposite transverse parity is obtained by reflecting x and negating the field. Both initial samples include the same sine. At period 1850 both detuning signs gave more than 2,092-fold peak amplification at initial amplitudes 10⁻⁷, 10⁻⁶ and 10⁻⁵. The tangent predicted about 2,100. At periods 1840, 1860 and 3680 all gains stayed below 1.44. The order-3 law stayed below 1.04 at all four tested periods. This last observation does not imply absence of resonances at other launch offsets or durations.

Run `shasum -a 256 -c protocol.sha256`, `python3 theory.py`, `python3 run.py`, `shasum -a 256 -c nonlinear.sha256` and `python3 nonlinear.py`. The first simulation uses a C++17 compiler. The second replays nonlinear.log with rows ordered by launch amplitude, sign, correction order and period. Each row records index, measured maximum sine gain and maximum displacement from a signed sample. CUDA reconstruction uses `sh launch.sh` on cloudml GPU 2. The GPU saves gains every eight ticks, which can give slightly smaller peaks than measuring every individual tick.
