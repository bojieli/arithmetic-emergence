# What energy can a single detector recover?

Six noisy center traces from the logarithmic rotor recovered the reduced force and predicted the energies of six new launches, subject to calibration. At noise standard deviation 0.01, the median relative RMS error was 0.0631 percent when the test launch state was supplied and 1.967 percent when the detector also had to estimate the state and spatial normalization. The same center histories are compatible with an eightfold increase in total energy if the spatial speed and width are both doubled.

## Exact reduction and energy convention

Take the continuum version of the round 18 Gaussian equation on three-dimensional space times a circle of length 12. Write c for the base propagation speed. Set c to one for the inference experiment. In the invariant family
$$
\phi(x,s,t)=\exp[-\alpha |x|^2/(2c^2)]\,\exp(2\pi i r s/12)\,A(t)
$$
the spatial quadratic terms from the Laplacian and logarithm cancel. The resulting exact center equation is
$$
A''=-(b+k r^2-a\log |A|^2)A,\qquad
(b,k,a)=(1+3\alpha,(\pi/6)^2,\alpha),\qquad\alpha=0.1.
$$
The nominal input coefficient one in the field equation was hidden from the fit. A varying absolute value of A gives an oscillation in density at fixed spatial width. This experiment permits no other deformations.

Use the two real quadratures as coordinates, take the conjugate momenta to equal their velocities and set the vacuum energy to zero. Differentiating the following reduced energy with respect to the coordinates gives minus the acceleration,
$$
H=\tfrac12\left[|A'|^2+|A|^2\big(b+k r^2+a-a\log|A|^2\big)\right].
$$
The full energy per unit internal length is $E=(\pi c^2/a)^{3/2} H$. This follows by integrating the field energy in round 18 with the base gradient term multiplied by $c^2$. The spatial gradient and the spatial part of the logarithm each add $3a/2$ to the coefficient of $|A|^2$. The same spatial factor multiplies the reduced action, so a canonical momentum for E includes this factor. Midpoint integration with 256 and 512 radial shells out to nine Gaussian widths reproduced the factor to relative error below $10^{-12}$.

## Inference from local traces

The observer knows sampling times, absolute field units, which two quadratures to read, the harmonic label of each preparation and a family of trial forces. The detector sits at $x=0,s=0$. We fit three free parameters without enforcing $b=1+3a$. The six training launches use r equal to 0 and 1. At each harmonic we start at magnitudes 0.65, 0.95 and 1.35 with distinct radial velocities and angular speeds. Six test launches use harmonics 2 and 3 and initial magnitudes 0.39, 1.13 and 1.95. The initial tuple in the JSON file is harmonic, initial magnitude, radial speed divided by magnitude, angular speed and initial phase. All runs stay within single harmonics. The study neither tests stability under mixing nor infers unknown harmonics.

We used fourth-order Runge–Kutta with internal step 1/160 over times zero to 12. The maximum sampled relative energy drift was below $10^{-10}$. Halving the step changed sampled complex amplitudes by less than $6.2\times10^{-9}$. We sampled every 0.05 and added independent Gaussian errors to each real quadrature. Each noise level uses the same 100 seeded noise realizations, except for the noise-free condition.

We avoided numerical second derivatives of noisy signals. In each 2.4-unit window multiply the equation by $w=\sin^4(\pi t/2.4)$ using local window time. Since w and its first derivative vanish at both ends, the integrated acceleration is $\int w'' A\,dt$. Composite Simpson integration, shifting windows by 0.6, supplies linear equations for b, k and a. We fit the real and imaginary parts together by least squares. Continued use of the same samples in overlapping windows induces correlations. Our reported error percentiles are across fresh noise realizations of the fixed preparations. They are not confidence limits for a population of systems.

## What the test predicted

At noise 0.01 the mean estimates of b, k and a were 1.30011, 0.274077 and 0.0999997. Each trial reports the RMS of relative energy errors over the six test launches. Given the test launch coordinates and velocities the median error in H was 0.0631 percent. For comparison, fitting a linear force gave 3.157 percent and replacing the logarithmic term with a cubic force gave 2.589 percent. These alternatives integrate to their own reduced potentials. They are controls at the center equation level. In noise-free tests, relative RMS errors of the complex test trajectories stayed below 0.000085 for the log fit and exceeded 0.057 for both alternatives.

For the local-only condition we estimated A and its velocity at time six by a quartic least-squares fit to 21 samples spanning one time unit. At noise 0.01 the median error in H was 1.577 percent. Estimating E using the recovered a and known c gave 1.967 percent median and 3.476 percent at the 95th percentile. At noise 0.03 the corresponding errors in E increased to 6.076 and 10.789 percent. More accurate force parameters cannot compensate for an inaccurate velocity measurement.

## What is invisible to the detector?

* On unit-amplitude circular orbits the logarithmic regressor is identically zero. The data do not separate a from the hidden bare coefficient. At one harmonic alone b and k also cannot be separated. Both noise-free rank failures are checked directly.
* The base speed c drops out of every center equation if the Gaussian width is $c/\sqrt a$. Choosing c equal to 0.5, 1 or 2 gives the same A and relative energies 0.125, 1 or 8 per unit circle length. A second detector at radius three would see magnitude ratios 0.16530, 0.63763 or 0.89360. Given a and a calibrated separation, this extra measurement identifies c within the family. This is an exact counterexample and a noiseless control.
* Multiplying the action by any positive constant rescales physical energy without changing trajectories. A constant offset also leaves accelerations invariant. Recovering a normalized generator from local dynamics therefore presupposes the kinetic convention, time units and the energy reference.

Run `python3 run.py` with the Python standard library to regenerate the JSON results.
