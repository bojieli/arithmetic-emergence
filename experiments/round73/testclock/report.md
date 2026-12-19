# Does a long-range static response make clocks run slower?

**The two ordinary weak waves acquired small local phase changes, but their time-averaged frequency shifts vanish at first order in the static potential.** A separate resonance caused amplification and decay. Neither result provides a universal gravitational redshift.

![Signed frequency response of ordinary modes and growth of a resonant mode](clock.png)

## Why this test matters

The [earlier calculation](../../round72/topband/report.md) found a specially tuned alternating wave. A static force on a spatial mode with small Laplacian eigenvalue λ produces a response close to the force divided by λ. The inverse spatial Laplacian also occurs in Newtonian gravity. A separate test is needed to learn whether this field changes clock rates in proportion to the local potential.

Use an imposed source proportional to a cosine around a periodic axis. Its spatial mean vanishes. This is essential because the tuned uniform mode has no bounded periodic response to a net force. We computed the nearby nonlinear periodic state with this source present. The experiment concerns that prepared solution. No gravitational source from matter has been derived.

For spatial periods of 40, 80, 160 and 320 lattice steps, set the forcing amplitude to λ times a signed parameter φ. We tried zero and both signs at magnitudes 0.025, 0.05 and 0.10. The measured static component at a crest agreed with φ to within 0.0034% in all nonzero cases. At the largest amplitude the ratio of response to force rose from about 1.69 to 103 as the wavelength increased. The largest residual from substituting the solution into the field equation was below 1.1 × 10⁻¹².

## Distinguishing a phase change from a frequency change

We used two traveling perturbations with source-free angular frequencies 1.4263 and 2.0339. Each clock consists of two real solutions combined as phase quadratures. We initialized them identically with either sign of the drive and on a source-free background. These are distinguishable weak probe waves. They provide no test of bound, self-sustaining clocks.

The detector compared the local unwrapped phase with the source-free trace. We isolated the contribution that reverses under changing the sign of φ by taking half the difference between the two signs. Divide this by the elapsed time and φ to estimate the signed frequency response. At |φ| = 0.1, the largest absolute value over eight wave and volume combinations was 4.03 × 10⁻⁵ after 64 ticks and 6.19 × 10⁻⁷ after 4,096 ticks. The relative signal magnitude stayed above 0.99985 and the largest residual phase step was below 0.000095 rad.

There is a reason this contribution shrinks. On the alternating background the first change in the clock equation flips sign across neighboring sites and after each four ticks. The ordinary traveling wave scatters into two other waves. For the tested wavenumbers, neither scattered wave is resonant. The phase displacement remains bounded at first order. The [derivation](methods.md) bounds the derivative of local phase by 0.001054 radians per unit φ at **every** four-tick endpoint, independent of observation length. Dividing by elapsed time proves the first-order rate tends to zero. The measured derivative from the two drive signs approaches the analytic expression, with maximum errors 3.99 × 10⁻⁷, 1.04 × 10⁻⁷ and 2.63 × 10⁻⁸ on successive halvings of |φ|, rounded approximately.

Averaging the complex field across opposite checkerboard sites removes the sign-odd contribution by symmetry. The remaining even response at the longest measured endpoint is consistent with quadratic scaling on these tests. It cannot implement a linear clock shift that reverses with the potential. The first-order result takes the small-drive derivative before the infinite-time limit. It cannot exclude different behavior for other clock constructions or nonlinear evolution at arbitrarily late times.

## A new risk for stability

An exploratory search found a resonance between an ordinary wave and a negative-frequency alternating partner. The four-tick restoring coefficients repeat, while the coupling changes sign. This permits the resonance when the two positive vacuum phase advances add to π. At a source period of 40 and incident wavenumber approximately 0.02651056 radians per site, the leading prediction separates one growing and one decaying solution.

For φ = 0.05 the predicted log amplification of a prepared mode after 32,768 four-tick blocks was 1.02095. Direct propagation gave 1.02096, an amplitude factor of 2.776. Reversing the source with the same initial combination gave a factor of 0.360. Moving the input wavenumber by 0.001 gave 1.00117 instead. The drive reversal exchanges which combination grows. It preserves the pair of growth rates.

The test also works with ordinary periodic boundary conditions. On 6,400 sites, source index 160 and probe index 27 give a nearby allowed wavenumber. Direct propagation through 131,072 ticks gave a factor of 2.7616820. A separate reduction to one repeated cell agreed within 3.5 × 10⁻¹³. A Fourier transfer calculation found logarithmic growth and decay rates of approximately ±3.075 × 10⁻⁵ per block, with eigenpair residuals under 5.6 × 10⁻¹⁴. This is numerical evidence for an instability of the driven periodic background. It concerns the first variation and says nothing about the final saturation of a finite-amplitude perturbation.

## The uniform mode has a different response

One further diagnostic found a collective frequency proportional to **the absolute value** of φ. The mode starts at zero frequency without forcing. At period 40, a second-order stiffness calculation predicts angular frequency 0.00645940 |φ| at leading order. The computed frequencies at φ = ±0.05 were both 0.0003229704. This is a mode starting to oscillate. It has no preexisting finite vacuum frequency to undergo a fractional redshift.

The prepared field therefore has a long-range static response, an ordinary clock response constrained by reversal symmetry, and a possible instability of larger periodically forced systems. Those are three separate statements. The model still needs an internally generated source and a common response of physical clocks before this mechanism could support a gravity claim.

[Protocol](protocol.md) · [Derivations](methods.md) · [Independent CPU and GPU checks](replay.md)
