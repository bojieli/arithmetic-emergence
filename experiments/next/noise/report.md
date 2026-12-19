# When does correcting a physical successor make it worse?

**Result.** For the two-swap counter with 5% rms Gaussian area error, a phase-corrected three-pulse sequence improves the average probability of reading the intended positive count exactly when the correlation between its subpulse errors exceeds approximately **0.66537**, under the independence assumptions below. No input number enters the correction. This is a property of the specified error model and the output measurement. It is not a universal threshold for quantum memory.

## Observable and physical assumptions

An initially localized A excitation advances by one cell per ideal cycle. Bond layers alternate between intracell A–B and intercell B–A dimers. Only a transfer at every layer can reach the rightmost cell N after N cycles. Other sites can have interfering paths. Consequently the probability at cell N is exactly the product of the 2N local transfer probabilities, with no assumption of decoherence. Reachability requires no wraparound and no hopping outside the active dimers. The script uses an open chain whose edges lie outside the light cone.

On each active bond a primitive pulse is

$$
U_\phi(\epsilon)=\cos t\,I-i\sin t(\cos\phi\,X+\sin\phi\,Y),
\qquad t=\pi(1+\epsilon)/2.
$$

The control compares a single pulse, the phases $(0,2\pi/3,0)$ and a duration-matched $(0,0,0)$ triple. We assume phase-controllable couplings and negligible switching cost. Three pulses cost three times the duration at equal drive strength. The correction protects transfer probability, with no requirement on the final phase. This is open-loop composite control. For background on broadband inversion see [Torosov and Vitanov, Smooth composite pulses for high-fidelity quantum information processing](https://www.phys.uni-sofia.bg/~torosov/papers/7.Smooth%20composite%20pulses%20for%20high-fidelity%20quantum%20information%20processing.pdf).

For a common error within one triple the amplitude to stay on the same site is $\cos^3 t-\cos t\sin^2t(1+2\cos\phi)$, where $\phi$ is the middle phase. Choosing $2\pi/3$ cancels the second term. The failure probability becomes $\sin^6(\pi\epsilon/2)$ instead of $\sin^2(\pi\epsilon/2)$. This alone does not justify using the triple under independent jitter.

## Correlation threshold

Let the three errors in layer j be $\epsilon_{jl}=\sigma(\sqrt\rho U_j+\sqrt{1-\rho}V_{jl})$ with independent standard normal variables U and V, $0\le\rho\le1$. All three errors have the same marginal distribution as the single pulse. Errors in distinct layers are independent. The signed pulse area is modeled as Gaussian, with $\sigma=0.05$. Define $r=\exp[-(\pi\sigma)^2/2]$. Then

$$
P_{\mathrm{single}}=((1+r)/2)^{2N},\quad P_{\mathrm{triple}}=((1+D)/2)^{2N},
$$

$$
D=\frac{15r^{3-2\rho}+r^{3+6\rho}}{16}
 +\frac38(r^{2-2\rho}-r^{2+2\rho}).
$$

**Derivation.** Condition on $\alpha=\pi\sigma\sqrt\rho U_j$. A Bloch rotation about a unit equatorial axis e has conditional mean action $v\mapsto cv+(1-c)e(e\cdot v)+s(e\times v)$ with $c=-r^{1-\rho}\cos\alpha$, $s=-r^{1-\rho}\sin\alpha$. Residuals are conditionally independent, so these three mean maps compose. Starting at the north pole, the final z component is $c^3+3(c-1)s^2/4$. Substitute and average using $E\cos(k\alpha)=r^{\rho k^2}$. The negative of this mean is D. The probability of transfer is half of one plus this contrast. Independence along the unique front path gives the powers above.

For $0<r<1$, D increases strictly with correlation. In its first term the derivative has the sign of $30r^{3-2\rho}-6r^{3+6\rho}>0$, and the second term increases as well. At zero correlation $D=r^3<r$. At unit correlation the sixth-power failure law beats the second-power law except at isolated errors. Therefore a unique crossing exists, independent of N for positive N. For small positive noise, expansion of the exponentials puts the limiting threshold at $2/3$. At 5% the numerical root is 0.66536723. The script checks the closed expression against a separate conditional-rotation calculation with exact degree-three trigonometric quadrature at 1,001 correlations.

## Independent real-space test

The C++ code applies complex two-by-two unitaries to neighboring sites throughout the causal cone and measures the entire spatial distribution. It does not use a path probability formula to propagate states. N=32. Each stochastic row averages the exact quantum probabilities of 2,400 independent control realizations. SE is their sample standard deviation divided by the square root of 2,400, conditional on the chosen distribution. There is no simulated shot noise. Rows share pseudo-random seeds, so comparisons across rows need not be independent.

|Control or correlation|Exact target probability|Simulation mean|Monte Carlo SE|
|---|---:|---:|---:|
|Single pulse|0.674646|0.675040|0.000956|
|Triple, ρ=0|0.309315|0.310869|0.000912|
|Triple, ρ=0.50|0.555620|0.556914|0.000820|
|Triple, ρ=0.65|0.662581|0.663676|0.000685|
|Triple, ρ=0.70|0.702653|0.703653|0.000623|
|Triple, ρ=0.90|0.888837|0.889271|0.000263|
|Triple, ρ=1|0.999784|0.999783|0.0000036|
|Same-axis triple, ρ=1|0.031604|0.031720|0.000420|

The correlated and uncorrelated triples have identical single-pulse error distributions. Their ranking against the baseline reverses. A comparison at equal duration rejects the proposition that merely repeating pulses repairs the counter.

## Stress tests and falsification

- **Static spatial disorder.** Assign an independent Gaussian area error to each bond, fixed for all revisits. A forward path visits distinct bonds, giving the same endpoint ensemble probability as the fully correlated triple within independent layers. The distribution away from the endpoint need not agree. For the same-axis control the simulated mean positions were 2.81 under static disorder and 4.17 under temporal layer noise, while the endpoint probabilities both approached 0.0316.
- **One global miscalibration per run.** All layers share a single random error. Average the 64th power rather than taking the 64th power of an average. The single-pulse target probability rises to 0.747240. The code integrates the finite Fourier polynomial under the Gaussian characteristic function.
- **Wrong error channel.** A fixed detuning adds $0.05Z$ to each normalized dimer generator, with no area jitter. Direct propagation gives 0.8521 for one pulse and 0.5290 for the composite control. A pulse that suppresses area error need not control detuning.
- **Laboratory discrimination.** Use blinded, randomized sequences with independent Gaussian layer draws, tuning the common fraction to 0.50 and 0.90 at fixed marginal variance. Verify the covariance on a separate calibration stream. Compare target occupancy with single pulses and the same-axis duration control. A crossover absent under verified assumptions would challenge the transfer model. Record losses, phase slew and unmodeled couplings as distinct failure modes. The study contains no physical measurements.

Run `python3 test.py` from this directory with clang++ and C++17. It compiles walk.cpp in a temporary directory and writes all 33 rows to results.csv. The column mean_wrong_distance is the unconditional mean absolute displacement error. Standard-library implementations of normal_distribution may differ across compilers. The benchmark checks numerical normalization and predicted probabilities within six simulation SE or a floating-point floor. These are software checks, not hypothesis-test p-values.
