# The 13 inadmissible intervals came from the clock launch

**Initializing the correct free frequency separately at every axial momentum eliminated all 13 inadmissible intervals in every one of the 12 conditions.** All 2,880 intensity-centroid increments at the original cadence were below the neutral speed. A compact first-derivative correction also removed every violation in eight follow-up cases.

This repairs the position estimator for these launches. The strongest nonlinear clock still misses the elapsed-time test. At γ=.25 and amplitude .25 the maximum discrepancy reached 1.89% even after the improved launch. At amplitude .1 it stayed below .55%.

## What changed?

The [original clock](../../round134/clock/report.md) adds two free transverse harmonics inside a polynomial pulse \(f(X)=(1-X^2/64^2)^4\) for \(|X|<64\). Both positions and centered momenta had the same shape. For carrier p they were proportional to \(f(X)e^{ipX}\) and \(q(p)f(X)e^{ipX}\). For the free four-step transfer matrix M(k), the desired frequency branch has

\[
q(k)=\frac{e^{-i\theta(k)}-M_{11}(k)}{M_{12}(k)},\qquad
\cos\theta(k)=\tfrac12\operatorname{tr}M(k).
\]

A finite pulse contains a band of momenta. The old preparation assigned q(p) to every k in that band. We kept the positions fixed and imposed \(\widehat P(k)=q(k)\widehat U(k)\) on a zero-padded periodic grid before cropping back to the fixed simulation box. Each Fourier component then starts on one free temporal branch. This statement applies at initialization. The subsequent nonlinear interaction can generate other components.

The evolution, [R137 parameters](../../round137/gainclock/protocol.md), pilot momenta, initial phases, boundary conditions and common intensity centroid are unchanged. In particular, the wave numbers were never retuned after changing the launch. The original scalar solver is patched in memory by [run.py](run.py). Only the momentum assignment and its diagnostics change.

## An independent diagnosis of the position oscillation

For one projected clock harmonic with initial Fourier data U,P, its opposite-frequency component at launch is

\[
U_-(k)=\frac{P(k)-q(k)U(k)}{\overline{q(k)}-q(k)}.
\]

For the moving carrier-only launch the ratio of summed squared opposite to desired amplitudes was .000303 to .000409 in the two strong control reruns. The exact branch choice reduced this to below \(4.4\times10^{-29}\) after cropping in the moving runs. These are amplitude norms. They are not calibrated energy fractions.

A small second component can affect the intensity centroid through interference. In the narrow-band continuum approximation each harmonic with carrier frequency Ω and group speed v begins with

\[
X(t)\simeq v\left[t-\frac{\sin(2\Omega t)}{2\Omega}\right],\qquad
\dot X(t)\simeq v[1-\cos(2\Omega t)].
\]

The derivative begins at zero because a common initial phase rotation leaves the intensity shape stationary to first order. The apparent speed can later approach twice the group speed. This approximation identifies the mechanism but overpredicts how long the oscillation lasts.

To retain finite bandwidth, let Y(k,n) evolve from unit position with initial centered momentum q(p), or q(k) for the revised launch. The Fourier transform of the real, even envelope is real. The derivative of that transform therefore drops out of the imaginary part in the Fourier first-moment identity

\[
X_n=-\frac{\sum_r\int |\widehat f(k-p_r)|^2\operatorname{Im}\left[\overline{Y_r}\partial_k Y_r\right]\,dk}
{\sum_r\int |\widehat f(k-p_r)|^2|Y_r|^2\,dk}.
\]

[predict.cpp](predict.cpp) evolves Y and its momentum derivative in the free two-component transfer, independently of the real-space solver. Discrete spectral quadrature reproduced the archived free positions to \(1.12\times10^{-12}\) and predicted **exactly** the 13 inadmissible increments, zero-based indices 8 through 14 and 31 through 36, at both refinements. Its largest speed was 1.323c. With the revised launch the free speeds were nearly constant at .680535c and .680558c. The spectral and real-space positions agreed within \(1.62\times10^{-10}\). No inference of faster-than-light communication follows from an intensity first moment.

## How noncompact is the new momentum?

The position vanishes outside the original radius. The spectral momentum has tails extending beyond it. At most \(3.60\times10^{-12}\) of its squared norm lay at \(|X|\ge64\) for moving packets and \(4.74\times10^{-11}\) at rest. The corresponding tail peak relative to the full momentum peak was below \(9.65\times10^{-6}\) moving and \(3.46\times10^{-5}\) at rest. Less than \(10^{-27}\) of the squared norm reached the fixed outer cells or extended beyond the box. Doubling the padded length in the strong cases changed the common positions by less than \(3.1\times10^{-13}\) and phase samples by less than \(1.21\times10^{-13}\) radians.

We tested two compact alternatives at γ=0 and .25, both amplitudes and both refinements.

* Truncating the spectral momentum at the original radius preserved admissibility in all eight cases. The largest change in the normalized age-calibrated error was below \(4\times10^{-9}\).
* A local launch using \(e^{ipX}[q(p)f-iq'(p)f']\) also had zero inadmissible intervals. This uses only the known envelope and a derivative of the carrier calibration. The moving opposite-branch norm ratio fell below \(6.55\times10^{-7}\). Its largest apparent speed was .723c. The normalized age error changed by at most .000215 from the spectral launch.

Thus opening the momentum tails was unnecessary. The first-order variation of quadrature within the occupied band matters even when the envelope and its first derivative have compact support.

## What elapsed time do the clocks report?

Use the same common position samples every .2 through time 48 and sum \(.2\sqrt{1-(\Delta X/.2c)^2}\). Infer clock age by inverting each measured rest phase curve by linear interpolation at the moving phase. Report the maximum absolute time discrepancy along the entire trajectory divided by the final accumulated path time. No intervals were clipped. For the exact branch launch the largest observed speed was .72244c.

At d=8, amplitude .1 and zero coupling, the accumulated path time was 35.1693. The clocks reported 35.0794 and 35.1002. The phase advances in the first and second halves differed by less than \(2\times10^{-5}\) radians, although finite width still biased the rate. At γ=.25 and amplitude .1 the path time became 35.0703 and the clocks reported 34.8871 and 34.9084. At amplitude .25 it was 34.4689 and they reported 33.8172 and 33.8441. The two readings stayed within .0269 time units of one another, even as both departed from the path prediction.

The maximum age-calibrated errors at γ=.25 were .5484% and .5224% at amplitude .1 for d=4 and 8. They rose to 1.8512% and 1.8908% at amplitude .25. At d=8 in the stronger case the moving phase drifts were −.819 and −.948 radians, compared with −.968 and −1.124 in the corresponding rest histories. Fitting one straight-line rate still gave errors below .84%. The discrepancy in accumulated time survives the launch repair. Earlier coarse-cadence numbers used a different preparation, so these results do not retroactively validate its inadmissible intervals.

## Replay and scope

Run `sh replay.sh`. data.jsonl (`data.jsonl`) stores launch diagnostics and paired lab-time samples. results.json (`results.json`) gives phase and path metrics, and predict.json (`predict.json`) records the spectral test. Mode 0 is the old launch, 1 the exact free branch, 2 the cropped branch and 3 the compact derivative. FFT padding factors 2 and 4 are rounded up to powers of two. The control reruns at γ=.25 and amplitude .25 matched the old common positions exactly.

A broad, transversely repeated two-mode packet still requires a supplied common-center measurement, time samples, phase unwrapping and rest calibration. This test does not establish a bound observer or a universal proper-time law.
