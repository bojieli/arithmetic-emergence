# Which response stays constant as the clocks move?

**Changing which spatial differences enter one scalar interaction exchanges two properties. One law makes the fractional slowing of a moving clock nearly independent of its speed. The other makes transverse impulse per unit carrier energy nearly independent of speed. Neither gives both at once in these tests.**

![The normalized clock and impulse responses of two localized moving harmonics for both scalar interactions](responses.png)

## What was changed

The model has five real field values per visible site, arranged around an internal cycle. A step in one spatial direction shifts the internal label by the integer coordinate in another direction. Two angular harmonics provide distinguishable clocks. We prepared both as localized waves traveling together in the same field. The speed was set by an independent calculation of the unforced motion of each packet.

The free equation always uses steps of one and five sites. The scalar interaction couples an ordinary field to weighted squared differences of neighboring field values. The **full density** uses the free equation's edge weights. The **one/four density** uses steps of one and four with positive weights in a four-to-one ratio and the prescribed short-step scale. On a pattern repeated every five sites, a fourth step acts like a reversed unit step. The two interactions then agree. A packet traveling along the lattice has additional spatial variation and can distinguish them.

We used the [R129 affine equation](../../round129/active/report.md) in the exact sector independent of one visible coordinate, retaining all five internal values, the complete backreaction and the sixth-power restoring potential. The one/four interaction is unchanged from that study. An externally sustained, weak sinusoidal ordinary field supplies an offset and a transverse gradient. For each law the drive is calculated to give the same field in the absence of packets. It leaves the packets' additional ordinary response unconstrained. This primary experiment tests a prescribed field. The [separate free encounter](free/protocol.md) removes that drive.

## The prediction before the runs

Let $\beta$ be speed as a fraction of the soft ordinary wave speed and let $s=1-\beta^2$. Define the clock coefficient as the lag divided by the unforced detector rate and the integrated field. Define the impulse coefficient as transverse momentum change divided by carrier energy and integrated field gradient. The carrier energy is launch action times the frequency $\Omega$ of the unperturbed carrier. Each coefficient is divided by the same low-frequency resting scale $g\simeq0.00100000618$.

For a single wave, the local dispersion predicts a shift $-R\Omega\phi$ and momentum gain per action $R\Omega\,\partial_X\phi$. Relative to a detector traveling with the wave, the fractional timing change contains an additional factor $\Omega/\nu$, with $\nu$ the unforced rate along that path. In the low-frequency limit $\nu/\Omega\simeq s$. The one/four density weights the internal frequency gap more strongly relative to the traveling gradient. This gives $R/g\simeq s$. The full density gives $R/g\simeq1$. Consequently the [frozen predictions](protocol.md) for the two normalized readouts are

* **One/four density** gives clock coefficient 1 and impulse coefficient $s$.
* **Full density** gives clock coefficient $1/s$ and impulse coefficient 1.

The two limits are equal at rest. At $\beta=0.8$ they separate to 1 versus 2.778 for the clock, and 0.36 versus 1 for the impulse. The [detailed derivation](methods.md) describes the finite-spacing predictions, which were evaluated without fitting to driven observations.

## What the simulations measured

The primary tests cover three spacings, four speeds and two harmonics for each law. Both waves in a pair share the same nonlinear history. The 24 component measurements per law are dependent deterministic outcomes. We used half the difference between opposite field signs, with an independent no-drive history. Every primary phase lag and transverse impulse had the predicted sign. At spacing 0.025 and speed fraction 0.8 the results were

* **One/four density** gave clock coefficients 0.979 and 0.984 and impulses 0.352 and 0.353. The actual lags were 63.9 and 74.1 microradians.
* **Full density** gave clock coefficients 2.780 and 2.781 and impulses 1.007 and 1.005. The actual lags were 181.6 and 209.5 microradians.

At the separately retained spacing 0.0125 the same speed gave clock coefficients 0.978–0.984 and impulses 0.352–0.354 with the one/four density. The full density gave clock coefficients 2.776–2.777 and impulses 1.005–1.007. The separation survives refinement. Macroscopic width, duration and box size stayed fixed.

Across all primary cases, the finite single-mode prediction had worst clock and impulse errors of 1.47% and 2.06% for the one/four law, and 3.18% and 1.30% for the full law. Both passed the 15% criterion. At spacing 0.025 the limiting predictions gave worst errors of 3.57% and 2.41% for the one/four law, and 1.30% and 1.30% for the full law. Both passed the 10% criterion. Applying each limiting formula to the other law failed the 10% test on every moving primary component.

An additional check used the positive linear energy of the entire launch spectrum, including the two temporal rotation signs and all transverse bands. At spacing 0.025 and speed fraction 0.8, the resulting impulses were 0.3484–0.3509 for the one/four law and 0.9979–0.9984 for the full law. The full law's worst discrepancy from constant response was 0.621% over the primary set. The [energy diagnostic](energy.md) was added after seeing primary observations. It does not redefine the main forecast.

## Numerical and experimental checks

* Maximum speed error was below $10^{-8}$ after matching the vacuum center with an independent Fourier calculation. The measured detector rate was 0.88–1.90% higher than the carrier estimate $\Omega-vq$. The observed impulse-to-clock coefficient ratio, divided by $\nu/\Omega$, lay between 0.9776 and 1.0063.
* Every primary detector retained at least 96.2% of launch amplitude. The largest primary phase excess was below 0.000216 radians. Action drift was below $7\times10^{-16}$ relative. The scaled field bound stayed below 0.031 and the ordinary residual below $2.39\times10^{-6}$. This bounds the observed finite runs.
* Reflection reversed the impulse while preserving the lag. Reversing the motion and reducing the wave amplitudes fivefold each changed the phase and impulse by less than one part in $10^7$. Halving the applied field halved them within 0.0082%. Narrowing the width from 12 to 8 changed these readouts by up to 7.64%, showing that finite spatial extent matters.
* Independent projection of a full real five-counter update agreed with the GPU propagation to $4.17\times10^{-17}$ absolute field error over 18 small fixtures. Relative to the small interaction increments the worst discrepancy was $1.05\times10^{-7}$. The spectral action calculation agreed with the measured launch actions to $5.31\times10^{-14}$.

## What follows

At fixed applied field the same frequency derivative sets the phase response and the transfer of wave number in the single-mode approximation. The two observations divide by different quantities, the phase rate on a moving path and the laboratory carrier frequency. That distinction accounts for the apparent tradeoff in this model. These tests concern a scalar interaction, an assumed graph and a specific assignment of clocks. They do not identify the interaction with gravity or derive the spatial graph from arithmetic.

[Replay](replay.md) · Primary data analysis (`results.json`) · Controls (`checks.json`) · Kernel checks (`kernel.json`) · Spectral comparison (`energy.json`)
