# A driven resonance can increase the energy of all three waves

**A weak seed and both short-wave groups gained free energy together. Reversing only the seed phase made all three lose it.** The high-frequency gain was 31.03 times the seed gain after isolating the response to seed reversal. The interaction correction that worked at long wavelengths left almost all of the imbalance here. The prescribed modulation makes this a driven system.

## Why the signs matter

[R343](../../round343/transfer/report.md) tested pairs of short waves with a common difference of spatial indices. The input bands lost nearly the energy gained by a long wave. Here we use the same lattice rule with a different temporal orientation of each lower tone. Spatial addition still picks the same output within a preparation. The temporal phase test changes.

For a particular pair and the seed, let the three positive temporal angles per four-tick cycle be θ₁, θ₂ and θq. We chose the spatial indices so the three angles nearly total one full turn. The field interacts at every tick. The period repeats the same sequence of four unequal coefficients. The three-wave product can retain nearly the same phase each period and do work in the same direction.

At leading order the [calculation](methods.md) gives the same change of wave action for each partner in a single interaction. Calling that change ΔI, the corresponding free energy changes are θ₁ ΔI, θ₂ ΔI and θq ΔI. Their sum is approximately 2π ΔI. This is why all three signs can agree. The equality of action increments is perturbative and concerns a selected triad. It is not a claim that the energy comes in discrete quanta.

## Numerical test

Five pairs each have upper minus lower index 504 on a 122,880-site ring. Each aligned preparation uses different random lower phases, with matching phases on its upper partners. Three further preparations per batch randomize the five differences independently. A seed on the target mode has one ten-thousandth of the initial free energy of the short waves. We choose its phase from the leading calculation, then repeat with the opposite seed and with the seed deleted. Eight batches for each of eight conditions give 768 trajectories.

![Raw signed free energy changes with the two seed phases](alias.png)

After 16,384 periods, all eight aligned batches gave the same sign change in the two short-wave groups and in the seed. In parts per million of the starting short-wave energy, the mean raw gains were +0.676, +0.678 and +0.0436. Opposite initial seed gave −0.675, −0.678 and −0.0436. The free energies at launch were matched within $4.45\times10^{-16}$ of the reference.

Half the difference between opposite runs isolates the work that changes sign with the seed. The measured seed change was 0.0436145 ppm and the summed short-wave change was 1.35325 ppm. Their ratio was 31.02754, as predicted independently from the selected angles and the one-period response. The total free change was 1.39687 ppm. Adding the ordinary interaction energy or its common long-wave correction left 1.39685 ppm. Both adjustments left more than 99.99% of the discrepancy.

For a further consistency check, the measured total free change differed from $2\pi\Delta Q_q/\theta_q$ by only $4.45\times10^{-7}$ of the change. Subtracting this term gives the seed a large negative energy weight. This check does not restore a positive energy.

## Controls

With the seed deleted, the previously empty mode gained only $4.76\times10^{-12}$ of the starting short-wave energy on average under aligned phases. That was 5.55 times the randomized-phase mean. The seed-reversal comparison amplifies a small interaction through a predictable cross term. Measuring a new harmonic alone would miss the much larger signed effect.

* Shifting each pair by 39 spatial bins left under 0.33% of the magnitude of both main work signals.
* Turning off the periodic modulation left under 0.011% at the original indices. Repeating with nearby indices selected for near-resonance under the unmodulated rule left under 0.0064%. The cancellation within an unmodulated period matters even when all three angles still add to almost one turn.
* Halving or quartering all launch amplitudes reduced the normalized signed work in proportion to amplitude. Reversing the coupling reversed that work. In all four resonant conditions, including randomized phases, errors in each input group's signed work and the seed's work were below 0.038% of the corresponding aligned prediction. Empty-mode energy errors were below 0.0046% on that scale. All of these signals cleared the matched twentyfold coupling-null thresholds.

## What this establishes

Within one driven rule, the same spatial addition constraint supports two different energy balances. Temporal phases distinguish an approximately balanced exchange from an interaction that changes the entire free quadratic. The latter is a direct consequence of the resonance in [the obstruction argument](../../round247/resonance/report.md). The external drive is prescribed. This experiment cannot measure the energy of a larger system supplying it, rule out every possible invariant, or establish that such resonances occur in physical spacetime.

The experiment selected near-resonant modes deliberately. It is a finite-duration, weak-field test on one periodic diagonal sector. Input group measurements do not resolve the energy of each of the ten short waves separately. [The protocol](protocol.md) fixes the controls and thresholds. The first input parser rejected the eighth batch of each file. Correcting its strict upper bound let all batches enter the original score. [Replay](replay.md) preserves both versions.
