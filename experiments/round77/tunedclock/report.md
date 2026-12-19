# Does a free clock travel on the tuned alternating field?

**Yes, for a limited time and with a specific definition of energy.** Four moving packets kept ticking while more than 67% of their counter-dependent energy stayed inside a fixed-size region following the packet. Their shapes spread. The total signed energy difference from an empty background changed sign, so the simulations do not establish a stable particle with a positive conserved excess energy.

![Clock turns and counter energy retained by moving and stationary wave packets](packet.png)

## Preparation

We use the same tuned law as the [static-response experiment](../../round73/testclock/report.md), now without external forcing. A large alternating field occupies the periodic grid. Every visible point has five internal copies. We add a much smaller Gaussian modulation carrying either one or two cycles of phase around those copies. A chosen spatial phase and two initial slices set its direction and frequency. The source-free law evolves all subsequent slices. The [methods](methods.md) give the full recurrence and definitions.

## What failed first

The [initial trial](protocol.md) used width 8 and lasted 80 time units. The two moving harmonics at amplitude 0.2 traveled 63.25 and 61.39 units. They accumulated 3.71 and 4.43 turns. The disturbance energy after removing terms linear in the background retained at least 81% inside a cylinder of radius and half-length 16. Yet the mean clock rates differed from single-mode predictions by 6.95% and 5.57%, missing our 5% criterion. The failure repeated at one tenth and ten times the launch amplitude. Reversing the first packet reflected its trajectory within 7 × 10⁻¹⁴ model units.

The stationary controls ticked while losing concentration. Only 27% and 35% of the corresponding energy measure remained inside by the end. A counter-neutral traveling wave completed only 1.27 turns. Its measured rate missed the prediction by 27%. In the empty control the positive weight and clock signal vanished, with absolute integrated subtraction noise below 2.3 × 10⁻⁷.

[Additional widths](extra.md) changed the result. Both width-11 and width-14 moving packets passed the original criteria. At width 4 the predicted rate missed by more than 13%. Doubling the duration to 160 on a larger grid, both width-11 packets retained over 54% of the disturbance measure. Their transverse RMS widths grew by factors of 1.59 and 1.56. Over the first 80 units, enlarging the box changed the measured positions by less than 0.0021 and phases by less than 0.0028 rad.

## A better prediction on new cases

A finite packet contains nearby spatial frequencies with different velocities. Their changing relative phases affect both the motion of its center and the phase observed there. We derived a Gaussian dispersion correction after the initial results. The new forecasts (`holdout.json`) used the band, launch shape and observation duration with no measured target velocity. The [held-out tests](prospective.md) changed the width, carrier wavelength, amplitude, volume and duration.

In four new moving cases, the packets covered 72.96 to 76.02 units during 96 time units while completing 4.39 to 5.38 turns. The largest speed error was 0.000072. The largest mean-rate error fell from 5.62% for a single mode to 0.0159% for the finite-width calculation. Stationary controls also had accurate predicted rates but lost localization. Sampling once per background cycle tests the slower phase evolution. The prediction does not establish a universal transformation of time.

## How much energy moved?

The answer depends on what is subtracted.

* **Only the empty background.** The instantaneous Hamiltonian difference for the first held-out moving packet started at +62.82 and ended at −1,105.98. The calculation includes terms linear in the disturbance interacting with the large background. The discrete update does not conserve this Hamiltonian exactly. A positive localized total excess is unestablished.
* **The energy of the counter mean.** At each point average the five field values and their velocities, compute that state's energy and subtract it from the full field energy. This isolates the part lost by removing variation among the copies. Across the moving cases the resulting total varied by at most 0.0761%. At least 67.04% stayed inside the moving cylinder. In the stationary controls only 33.2% and 39.3% remained there by the end.
* **A further test of the signal.** A phase-sensitive quantity conserved exactly in the linearized dynamics changed by less than 7.8 × 10⁻¹⁰ fractionally in these four nonlinear moving tests. This is evidence of a weak, coherent wave.

An independent CPU implementation caught a missing negative long step in the extra counter-energy calculation. We corrected the diagnostic and reran all six extra trajectories. All original field, phase, motion and action outputs agreed exactly. The corrected counter-energy diagnostic matched the small CPU reference to 5.7 × 10⁻¹⁰ absolute accuracy. See the [replay and correction record](replay.md).

The clocks are finite, dispersing excitations. They were prepared on a tuned state, and the observations cover a finite time. Long-term binding, gravitational mass and the response to an imposed potential remain separate questions.
