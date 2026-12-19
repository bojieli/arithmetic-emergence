# One free wave delays and deflects another

**The first packet generated an ordinary field from zero. A second packet, initially separated from it, lagged and gained transverse momentum toward it in all 24 primary encounters.** Accounting for the momentum of the ordinary field reduced the largest imbalance at spacing 0.025 from 12.28% to 0.00141% of the probe impulse.

![Changes in the momentum of the probe, the source and the ordinary field](exchange.png)

## What was free to evolve?

We removed the externally maintained field from the [matched-clock experiment](../report.md). Its original affine equation, sixth-power restoring term, counter geometry and reciprocal scalar interaction remained in place. As before, we compared one interaction using steps of one and four sites with a second using the full propagation weights at steps of one and five. In each case the ordinary field started at zero on both time slices. No source term, mirror, damping or external compensation was applied.

The internal coordinate has five values. Its two angular harmonics let us distinguish a stronger source packet from a weaker probe. They had a gap of three length units between their initial transverse supports, with no initial overlap. Each can generate the ordinary field. Neither was clamped. We separately evolved the probe alone, the source alone and both together. The three histories obey the same dynamics and exchange no data. By comparing the joint and isolated histories we measured the effect of the encounter on each wave.

The primary cases used four probe speeds from rest to 80% of the neutral wave speed, three lattice spacings and both density laws. The source began at rest. The measurement lasted 51.2 time units. The [protocol](protocol.md) specifies the launch, controls and thresholds. Waves spread and the model is invariant along one visible direction. This is a two-dimensional cross-section of a slab. It cannot establish a stationary three-dimensional inverse-square source.

## How large was the effect?

The ordinary field reached peak normalized amplitudes between $1.84\times10^{-6}$ and $2.25\times10^{-6}$. The probe's broad detector measured lags of **2.12–7.21 nanoradians**. The transverse momentum gain per unit action was $1.99\times10^{-10}$ to $6.88\times10^{-10}$. Every primary action center also bent toward the source. These are small differences between deterministic runs. They are not observations of an actual gravitational field.

The test used two independent levels of prediction.

* A carrier calculation used the isolated source's measured field and its gradient, the unforced probe's action profile and the original single-mode frequency sensitivity. It predicted the broad phase within 17.76%, the matched phase within 6.68% and the impulse within 4.82% over all primary trials. All met the specified 20% threshold. The matched phase compares two full-volume wave histories. It requires a reference that a single local detector does not supply.
* A more detailed calculation applied the interaction operator from the source-only field to the measured probe-only wave at every tick. The predicted matched phase and impulse agreed with the nonlinear joint results to $2.82\times10^{-8}$ and $1.10\times10^{-7}$ relative error. These numbers concern a weak perturbation and common equation, with independent input histories. Relative errors this small also require the cancellation tests below. They do not imply a clock and a momentum can be predicted using only two point locations.

## Why momentum appeared to be missing

The two angular packets do not receive equal and opposite impulses at each instant. The ordinary field carries momentum too. For each sector we subtracted the isolated motions from the joint motion. The ordinary term has a factor of two relative to the angular terms fixed by the five-state Fourier normalization. No coefficient was fitted.

At spacing 0.025 the maximum absolute sum of the two angular momentum changes, divided by the maximum probe change, ranged from 3.22% to 12.28%. Including the ordinary contribution gave 0.000304–0.001409%. Using the same centered translation derivative, the worst residual across speeds and both laws fell from 0.02090% to 0.00544% to 0.001409% as the spacing halved twice. Only discrete translations are exact graph symmetries. The [derivative test](translation/protocol.md) distinguishes the accuracy of the momentum estimate from changes in the field dynamics.

## Controls for a very small signal

* With the source removed, the maximum probe phase difference was below $3.85\times10^{-17}$ radians, and the change in probe momentum was exactly zero at recorded precision.
* Halving source amplitude reduced the lag and normalized impulse to one quarter within $8.43\times10^{-8}$ relative discrepancy. Halving probe amplitude instead changed these observables by less than $8.27\times10^{-8}$. These scalings follow from a quadratic source and linear probe response at weak coupling.
* Reflecting the source preserved lag and reversed impulse within $4.63\times10^{-8}$ relative error. Reversing longitudinal probe speed changed them by less than $3.07\times10^{-8}$. Increasing the visible box side from 160 to 200 changed them by at most 0.0245%. The larger-box case independently adjusts the free wave number to the same speed target. This matched comparison cannot exclude every periodic return.
* Interchanging the two harmonics changed the lag and impulse by up to 4.54%. Moving the source with the probe at 68% of the neutral speed changed the lag by −43.93% under the one/four law and +4.35% under the full law. The impulse changed by −11.92% and +63.77%, respectively. The source energy, initial W offset and field history also change here. The single-mode estimate of the **broad** phase missed by 40.44% and 37.97% in these two controls. The successful primary comparison cannot be extended to every aperture and trajectory.
* The primary detector never fell below 59.2% of its starting amplitude. The largest primary speed error was $1.20\times10^{-6}$. The monitored bound on each scaled real field remained below 0.03011. The finite observation does not establish long-term bounded motion.

## What remains of the clock tradeoff?

At 80% of neutral speed and spacing 0.025, divide the clock lag by the measured detector rate and integrated ordinary field. Divide the transverse impulse by the launch action, carrier frequency and integrated gradient. In units of the common resting coefficient, the one/four density gave **0.860 for timing and 0.333 for impulse**. The full density gave **2.578 and 1.019**. The distinction between the scalar laws persisted. The one/four coefficient for timing came less close to unity here than in the held-field test. The simple limiting clock formula missed by as much as 22.0% across primary cases. The shape and time dependence of the field, aperture weighting and the probe spectrum all enter this experiment.

The additional spacing 0.0125 cases covered rest, 68% and 80% of the neutral speed. In the fastest one/four case the measured impulse per action was $1.9834\times10^{-10}$ versus $1.9853\times10^{-10}$ at spacing 0.025. The full-density case gave $6.6291\times10^{-10}$ versus $6.6404\times10^{-10}$. The largest remaining momentum imbalance in the finest subset was 0.000241%. A [separate velocity experiment](matrix/protocol.md) tests which parts of this response can be predicted before propagation when *both* waves move.

This model permits a distinction between a generated field and an imposed one. A local scalar term specified in the equation can generate, transport and mediate momentum exchange without further forcing. Its existence and sign were built into the potential. These tests supply no mechanism selecting that interaction from the arithmetic alone, and no evidence that a universal spacetime metric emerges from it.

[Mathematics and measurements](methods.md) · [Reproduction](replay.md) · Recorded results (`results.json`) · Control comparisons (`audit.json`)
