# A resting calibration predicts the response of a moving probe

An angular wave packet initially at W zero travels in either direction at 0.64 times the neutral wave speed. A second packet starts at W = 14 on a path displaced sideways by 36 units. The probe experiences a transverse impulse and a shift in its internal phase. Can a prediction calibrated with both waves at rest work for these encounters?

**The source's cycle-averaged spatial strength predicts all 18 moving encounters with a localized source within 2.31% for impulse and 2.09% for phase across two laws.** The calculation uses independent histories of the probe and the source to account for motion and finite propagation. Only its overall scale comes from a stationary reference.

![Directional contrast of measured and predicted transverse impulses for localized sources](transfer.png)

## What the prediction includes

The [R165 study](../../round165/quadrature/report.md) showed that the instantaneous source strength can vanish while its energy remains positive. We use a window of one free carrier period, fixed independently of the encounter. First propagate the measured intensity of a source-only wave through a linear equation for an ordinary field. Compute the effect on an independently evolved moving probe. Normalize this prediction by the source's cycle-averaged spatial bond strength and intensity. Compare the result with a separate run in which both waves are present. The [methods](methods.md) define four alternative normalizations and an uncalibrated microscopic forecast.

The new source wave numbers correspond to 7, 14 and 18 phase cycles around the W direction. For each, we test one traveling temporal sign and two balanced superpositions of opposite temporal signs. The labels in the figure describe relative phase in the balanced states. One of these starts with zero displacement. Probe velocity is calibrated with a separate free-wave calculation. Every moving condition uses the same stationary response calibration within each interaction and readout.

## Two force laws

In the one/four interaction, weighting by the initial free energy fails the 10% tolerance in every one of the 18 localized moving trials. The largest relative impulse error is about 194%. Cycle weighting puts every impulse within 0.025% and every phase shift within 0.015%.

In the full interaction both energy and cycle weighting pass all 18 moving trials. The largest energy-weighted errors are 2.65% for impulse and 2.98% for phase. The cycle-weighted values are 2.31% and 2.09%. A [free-mode identity](../../round165/quadrature/identity.md) explains why energy and averaged spatial strength can have similar effects on this low-frequency branch. Under either law, initial bond strength alone succeeds in twelve cases and fails all six where displacement starts at zero.

## A control uniform along the direction of motion

Replace the localized source envelope along W by a uniform one at matched total energy. The transverse X profile and its gradient remain. With the same nonzero carrier wave numbers, every one of the 18 moving impulse and phase predictions remains within 0.35% under cycle weighting. A separate zero-wave-number control gives two further moving directions per profile.

Including that control, reversing probe direction changes either response in the W-uniform geometry by less than $6.1\times10^{-8}$ of the reference response. In contrast, for localized sources the signed directional contrast $2(Y_+-Y_-)/(Y_++Y_-)$ lies between 1.015 and 1.690 for impulse and between 1.230 and 1.738 for phase. Cycle weighting tracks these contrasts to within 0.0108 and 0.0088 respectively. Motion toward the time-dependent source and motion away from it are different encounters.

## Are phase and impulse reduced by the same factor?

Compare each moving probe with its stationary counterpart at the same W-uniform source. In the one/four law the impulse ratio ranges from 0.795 to 0.803. The phase ratio ranges from 0.719 to 0.726. For full coupling the impulse ratio is 1.351 to 1.372, while the phase ratio is 1.197 to 1.213.

The one/four single-mode estimate $\sqrt{1-0.64^2}\simeq0.768$ and its reciprocal for full coupling put all these ratios within 8.77%. The unchanged-response prediction fails all 20 moving comparisons per law and observable in this geometry. Under localized sources it passes just one of 80 comparisons. The measured phase and impulse ratios differ systematically even where directional symmetry holds. This is a finite wave-packet response to an interaction. These data do not establish a proper-time transformation shared by all clocks.

## Checks and limits

Across all 61 nonblank cases, including the resting reference, the second averaging window stays within 1.95% for both observables and laws. Dispensing with the gain and using the direct cycle multiplier gives worst error below 2.63%. The uncalibrated microscopic calculation agrees within $1.12\times10^{-6}$ relative. Both estimates still require independent field histories.

The repeated resting responses agree with R165 at stored precision. Speed errors on isolated probes remain below $10^{-6}$ in simulation units. Matched energy errors are below $3.4\times10^{-16}$ and direct launch checks below $1.6\times10^{-13}$ in reference units. Relative source and probe action drifts stay below $2.7\times10^{-15}$. The maximum scaled field stays below 0.036, and the probe detector retains at least 59.4% of its launch amplitude. Both source-free controls give zero impulse and zero matched phase.

See the [protocol](protocol.md), [methods and replay](methods.md) and results (`results.json`).
