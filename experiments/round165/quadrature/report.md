# A clock source can attract even when its initial displacement is zero

A wave at the instant of zero displacement can have nonzero velocity. Its spatial differences all vanish at that instant, while the next time step reconstructs the wave from the previous slice. In this model a nearby probe still detects an impulse.

**Averaging spatial bond strength over one independently chosen period predicts all 24 balanced-source impulses within 0.035% for the one/four interaction and 0.91% for the full interaction.** Using the instantaneous launch value succeeds in only 12 of 24 cases for each law at a 10% tolerance.

![Changing temporal phase alters the launch displacement and the predictions for impulse](quadrature.png)

## Why vary temporal phase?

In [R163](../../round163/flux/report.md) the launch spatial strength predicted attraction accurately for predominantly positive temporal waves. That test changed the spatial phase gradient. Here we change the relative phase of two opposite temporal signs. The balanced states have zero signed action, even though their positive free Floquet energy is fixed to the resting source's value. None of the source states requires a new force law.

At zero spatial wave number and centered W position, changing from maximal temporal displacement to zero initial displacement changes the one/four impulse from 3.364 to 3.370 in units of $10^{-10}$ per probe action. The full values are 4.031 and 4.012 respectively. A forecast proportional to instantaneous spatial strength predicts zero in the second case. A forecast proportional to signed-action magnitude predicts zero in both.

A different relative temporal phase also changes the evolving source. At $\pi/2$ and $3\pi/2$ the respective one/four impulses are 3.244 and 3.490 in the same units. A common phase rotation of both launch slices supplies a separate control. It leaves the relative temporal phase fixed.

## One window chosen before the encounter

For each initial wave number and resolution we calculate the isolated free carrier's period from the four-tick dispersion. The first window starts at launch and spans exactly one such period. The second is the next period, fixed at the same time. Both are computed in the separate source-only run. Neither changes with the probe trajectory.

The auxiliary calculation propagates the measured intensity of the isolated source through the ordinary linear wave equation and computes the effect on an independent probe. All calibrated comparisons use this same evolving shape. They differ only in the normalization assigned to it. The centered positive, resting source sets one scale per law, resolution and observable. This calculation uses isolated wave histories, so its accuracy is not evidence that one initial scalar determines the encounter.

## Balanced-source results

The 24 primary trials span three physical wave numbers, two offsets and four relative temporal phases at resolution 4. The calibrated average of spatial bond strength meets the 10% threshold in every trial for the matched phase as well as impulse. Its maximum phase errors are 0.018% and 1.28% under one/four and full coupling respectively. Using the second period instead keeps the maximum errors below 0.96% across both readouts and laws.

Using only the magnitude of signed action as normalization fails all balanced trials. Positive free energy is more informative. Under one/four coupling the energy-weighted shape succeeds in just eight cases, all at zero spatial wave number. Maximum impulse error reaches 195.3%. Under full coupling the same normalization succeeds in all 24, with maximum errors of 3.24% for impulse and 3.27% for phase.

A separate calculation uses the measured bond average divided by average intensity as the absolute multiplier of the intensity forecast, without any resting gain. Its worst impulse error is 0.040% for one/four and 0.98% for full. The corresponding phase errors are below 0.025% and 0.80%. This agreement is a feature of these weak, prepared sources.

## Why energy nearly works in the full interaction

For a free mode of spatial eigenvalue $\lambda$ and four-tick phase $\theta$, the full spatial strength averaged over long times satisfies an exact identity,

$$
\frac{n^2\overline J_L}{E}=\frac{2\lambda}{\theta}\frac{d\theta}{d\lambda}.
$$

The [derivation and standalone numerical replay](identity.md) show that this ratio tends to one on the tuned low-frequency branch, regardless of signed temporal action. For balanced wave packets its largest departure from one falls from 0.0758% at resolution 2 to 0.0195% at 4 and 0.00490% at 8. The short first-period values can differ from one by over 3%. A period chosen from the central carrier need not cancel interference throughout the packet.

Before nonlinear data collection, a [separate spectral calculation](limit-protocol.md) predicted the full spatial strength over both windows using free propagation. Comparing these values against both nonlinear laws across all 81 nonblank preparations gives a largest relative discrepancy below $1.50\times10^{-9}$. The interaction is so weak here that it barely changes the source itself. The identity concerns the integrated free quadratic and does not guarantee a universal law for a finite-time probe.

## Additional controls

Across all resolutions, the impulse at zero initial displacement ranges from 99.92% to 102.39% of the corresponding maximal-displacement impulse for one/four and 99.28% to 100.24% for full coupling. The two states agree closely despite their very different instantaneous bond strengths. A common rotation of both temporal slices changes neither measured impulse nor phase by more than $1.37\times10^{-8}$ of the reference. Reversing the temporal sign at centered geometry changes neither by more than $5.41\times10^{-8}$ of the reference.

For six biased temporal mixtures, interpolation from the two pure temporal powers alone gives maximum errors of 3.75% in impulse and 5.76% in phase. Adding the independently measured balanced cross term reduces the respective maxima to $1.10\times10^{-7}$ and $2.65\times10^{-8}$ relative. This check uses three reference responses per geometry. It tests approximate quadratic behavior without identifying an energy law.

Across all 81 nonblank cases, including the resting references, the first-period calibrated prediction stays within 0.036% for one/four and 1.28% for full coupling across both readouts. The separate microscopic forecast from the isolated ordinary wave and probe stays within $2.27\times10^{-7}$ relative. The numerical comparison shares one solver and weak coupling. It does not establish that precision in independent experiments.

The matched energy error is below $5.6\times10^{-16}$, with independent launch sums within $3.1\times10^{-13}$ in reference units. Both source and probe action drifts are below $8\times10^{-16}$ of their standards. The balanced primary action magnitude is below $4.3\times10^{-16}$ of the positive reference. Peak scaled field stays under 0.042. The probe detector retains at least 59.2% of launch amplitude. Removing the source gives zero impulse and matched phase.

See the [protocol](protocol.md), [methods](methods.md), [replay](replay.md), results (`results.json`) and spectral residuals (`limit-errors.json`).
