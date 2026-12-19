# A compact source delays a separate local clock in three dimensions

**A freely evolving packet delayed a second packet's local oscillation.** At separations 24, 32 and 40, the delay per unit time after arrival fell approximately as the inverse distance. This result required careful preparation. With another source shape, direct interaction could advance some crossings when the source was weak.

The [planar test](../../round362/generated/report.md) used a source extending over an entire plane. Here both packets have compact support along all three spatial axes. All five labels at every lattice site evolve under the same nonlinear Hamiltonian. There is no imposed gravitational potential, trajectory or maintained source.

## What is measured?

The initial field displacement is zero. One initial velocity packet is centered at the origin. The other, called the clock, is centered on the w axis at distance d. Both have half-width ten in each coordinate. They are spatially disjoint, with no axial phase gradient. At the clock center, the detector reads the difference in displacement between two labels at that one site. Their choice is fixed by the largest initial probe contrast.

We compare the nth upward zero crossing to the nth crossing of the same clock launched alone. A positive time difference means the clock is delayed. This requires a source-off calibration and external simulation time. The local measurement uses neither a separately subtracted source trace nor reconstruction of the surrounding field.

Let E be the initial source energy divided by the five labels. In a weak-field, slowly changing point approximation the predicted delay at a calibrated time t>d is

    δt ≈ E(t−d)/(4πd).

The sign comes from the nonlinear inertia. A charged oscillation generates a negative long-wave field, which reduces the local frequency of the probe. The [derivation](methods.md) explains the approximations. No inverse-distance law is inserted into the dynamics.

## The first source failed at low amplitude

One reflection exchanges the two detector labels. It preserves the source and reverses the clock. The source by itself therefore gives exactly zero detector signal. With initial source velocity scale .01 and clock scale .0001, all five late crossings at d=24 were delayed. The linear control with the same packets gave shifts below 2.2×10⁻¹⁴ in magnitude.

Reversing the source velocity changed the individual shifts substantially. At one quarter of the original source strength, one of five late crossings advanced for each source polarity. The detector could reject the source alone while still accepting terms proportional to the product of source and clock amplitudes. Such terms can overwhelm the expected effect proportional to the square of source strength. Averaging opposite source polarities restored the predicted sign, at the expense of requiring two runs.

## How one trajectory rejected the unwanted interaction

We changed the source's transverse carrier to be odd under x reflection. The clock remains even in x. A simultaneous reversal of x and y is an exact symmetry of the graph. It now reverses the source while preserving the clock and the detector. Consequently the detector response is exactly even in source amplitude. This rules out the term linear in source amplitude. The symmetry by itself does not specify the sign of the remaining effect.

With this second preparation and the same source-off calibration, all five late crossings were delayed at **each** of the four source amplitudes .0025, .005, .01 and .02. Normalizing delays by source energy changed each result by less than .1% relative to the .01 run on the same grid. Source reversal left the delays unchanged. Turning off the nonlinear inertia gave an absolute shift below 1.5×10⁻¹⁴. Another clock carrier also showed a delay.

The effect was less reliable when the symmetry was broken. At the weakest amplitude, adding the original source carrier with one tenth the amplitude of the new one gave delay ratios from .91 to 1.20 relative to the point estimate. At half the amplitude the ratios ranged from .30 to 1.71. Thus accurate timing is sensitive to preparation, even for the same total energy scale.

## Size and distance checks

In the higher-order time integration at d=24 the five late delays ranged from .000351 to .000629. Their median ratio to the point prediction was 1.030. The largest early shift through t=12 was below .00000034. Increasing the volume from 70×70×104 to 100×100×144 spatial sites on the standard step changed the normalized shifts by less than .18%.

On the larger volume we tested each distance using all calibrated crossings with 12≤t−d≤24. At the finer step the median values of δt/(t−d) were

* 2.760×10⁻⁵ at distance 24, five crossings.
* 2.064×10⁻⁵ at distance 32, five crossings.
* 1.649×10⁻⁵ at distance 40, four crossings.

All fourteen shifts were positive. Fitting the logarithms of the three medians against log distance gave slope **−1.008**. At the coarser step it was −1.010. The median ratios to the point estimate were 1.039, 1.036 and 1.035 respectively at the finer step. Three distances spanning a factor of 1.67 provide a short-range scaling check. They cannot establish the asymptotic exponent.

## Numerical and physical limits

The main second-order step .125 gave a final relative energy discrepancy of about 2% in the symmetric run. Halving the step reduced this to .36%. The higher-order composition at step .0625 reduced it to .0027% or less. Its median timing ratio at d=24 was 1.030, compared with 1.041 for the finer second-order step. Accuracy of the absolute delay is at the percent level in these tests. Replacing the weak-field polynomial by the exact velocity factor changed the original source's recorded displacements by less than 10⁻¹⁷. No spatial continuum limit was taken.

The simulated clock disperses and the source evolves. The measured quantity is the shift of a local oscillation over a finite interval. It supports a source-generated effect consistent with an inverse-distance clock delay in a symmetric channel. It does not establish an inverse-square acceleration, permanent clocks, preparation-independent universality, a fully internal comparison of proper times, or Einstein gravity. The direct interaction seen with the first preparation remains a barrier to interpreting every clock as measuring a common spacetime.

[Initial protocol](protocol.md) · [First controls](follow.md) · [Symmetry test](symmetry.md) · [Distance test](distance.md) · [Refinement](refine.md) · [Equations and replay](methods.md) · Checks (`verification.log`)
