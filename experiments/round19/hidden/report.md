# Can a local observer tell whether the spectrum has four or five dimensions?

A fixed smooth detector on the internal circle makes **both** candidate spectra approach a local exponent of three at the shortest scales. Measurements at intermediate scales can distinguish the two candidates if the detector resolves enough internal variation. With sufficiently broad averaging, even an observer who knows the calibration can do little better than guess.

## What is measured?

At the origin of the three base coordinates, prepare and read out the same angular profile on the internal circle. Consider the local spectral correlation obtained by weighting each spatial eigenvalue λ by $e^{-t\lambda}$ in the measured spectral power. Equivalently it is the covariance of white initial fluctuations after heat smoothing for time t/2. This is a synthetic measurement of spectral power at several filter scales t. It does not presume that heat diffusion is the actual wave equation. A real detector with a common raw time series would generally have correlated errors across t.

For the rotor subtract the known squared rest frequency one before applying the filter. The magnetic phase clock already has zero rest floor. This distinction is essential. Without subtraction the gap itself would distinguish models even in the neutral sector. The observer here receives the processed spectral data without the gap information.

Take a wrapped Gaussian preparation of angular width s radians. The squared Fourier coefficient for harmonic r relative to the neutral harmonic is $w_r=e^{-s^2r^2}$. With $\alpha=\pi/6$ the two local heat traces have the form $G(4\pi t)^{-3/2} F(qt)$. Here G is the unknown gain and q rescales the internal squared frequencies. For positive r the contributions of the two signs give
$$
F_R(x)=1+2\sum_{r\ge1} w_r e^{-\alpha^2r^2 x},\qquad
F_M(x)=1+2\sum_{r\ge1} w_r \frac{\alpha r x}{\sinh(\alpha r x)}.
$$
The rotor expression follows from three independent continuous momenta. For the magnetic case the W direction gives a one-dimensional Gaussian factor. The planar oscillator levels $(2n+1)\alpha r$ have degeneracy $\alpha r/(2\pi)$ per area. Summing over n and dividing by the neutral planar trace gives the hyperbolic sine factor. A constant anisotropic acoustic tensor in the plane multiplies the magnetic squared frequencies by the square root of its determinant, absorbed by q. Changes to the base density multiply the signal by a constant, absorbed by G. Unknown internal radius or scale calibration can likewise change q. The test cannot distinguish these causes.

## Why local dimension can be misleading

Both harmonic factors lie between zero and one and tend to one at short time. For any fixed square-integrable angular profile the weights are summable. Dominated convergence gives the same finite short-time limit for both F functions. Thus the measured trace scales as $t^{-3/2}$ in both models. With nonzero neutral overlap the long-time exponent is also three. An ideal point probe in the circle has weights one for every harmonic, outside this summable class. Such a probe recovers the global exponents four for the rotor and five for the magnetic model.

At width 0.08 and unit scale, the exponent $3+2\log_2[F(t)/F(2t)]$ is 4.939 for magnetic and 3.991 for rotor at t = 2. At $t=10^{-8}$ both values lie within 0.000001 of three. Uniform access only to r = 0 gives exactly the same trace for every t after gain calibration and rest subtraction. A neutral detector has no information about the other harmonics in this linear experiment.

## Blind prediction

For each candidate and width, simulate 350 independent trials at 12 training scales $t=2^j$ for j from −6 through 5. Reserve five shorter scales from $2^{-7}$ through $2^{-11}$ for prediction. Use additive independent Gaussian noise of standard deviation 0.03 on the log signal. Draw log gain uniformly between −3 and 3 and log q uniformly between $-\log(1.6)$ and $\log(1.6)$. The fitter knows the neutral power $t^{-3/2}$ and the candidate families. Remove the common power from all log readings. Search 61 logarithmically spaced widths from 0.05 to 3 and 25 scale factors from 0.5 to 2 for each candidate. Fit log gain by matching the mean training level. Select the smallest squared error unless improvement over the neutral model is less than 18 times the noise variance, in which case report neutral. This threshold is a decision convention and has no assigned statistical significance. Use the selected gain and model unchanged to predict the five held-out scales.

* At widths 0.08, 0.25 and 0.65 both models were identified in all 350 trials per configuration. At width 0.25 the log RMS prediction errors against the noiseless held-out response were 0.0144 for magnetic and 0.0208 for rotor. With noise raised to 0.10, 699 of 700 labels remained correct at this width.
* At width 1.5, correct classifications fell to 282/350 for magnetic and 251/350 for rotor. At width 2.5 every trial was classified as neutral. Every truly neutral trial was also classified as neutral. A neutral decision cannot prove that hidden modes are absent.
* For an exponential filter $w_r=e^{-s r}$ with s = 0.25, fitting the Gaussian family recovered every model label. Yet rotor prediction error rose to 0.112 in log units. Label accuracy can coexist with poor quantitative predictions.
* At width 0.65, fixing q to one during fitting led to 48 magnetic records out of 350 being mistaken for rotor. With true q = 0.15 outside the fitted interval, 270 of 350 rotor records at this width were assigned to the magnetic model. The observed data may be incompatible with both fitted families. The algorithm does not reject all such cases.

## A detector-independent limit for the specified data

For two equally likely models with fully known parameters, common independent Gaussian log noise σ and Euclidean distance d between noiseless log vectors, the optimal probability of a correct binary decision is $\Phi(d/(2\sigma))$. This follows by projecting onto the line joining the two means and comparing with its midpoint. At q = 1, equal known gains, width 2.5 and σ = 0.03, the twelve training scales give $d=0.00154688$ and success at most 51.03%. At width 3 this falls to 50.066%. These are limits for the stated observations. Additional measurement scales, repeated independent records or a different detector can change the bound.

Run python3 run.py with a C++17 compiler. The code truncates decaying harmonic sums after exponent 36 or negligible response and separately computes Gaussian reference slopes with 512 harmonics. In results.json, model codes 0, 1 and 2 denote magnetic, rotor and neutral. Conditions 0 through 4 denote baseline, higher noise, exponential filter, out-of-range scale and fixed fitted scale. The width field for neutral trials is a placeholder. The C++ standard library's normal variates may vary across implementations. All evidence concerns synthetic continuum spectra within the tested families.
