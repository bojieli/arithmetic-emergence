# Can a predicted phase suppress the generated second harmonic?

**Yes, for the selected mode and target times in the unmodified rule.** In nine matched groups, using the predicted background displacement reduced the remaining amplitude by factors from 412 to 39,931 relative to a fixed-background phase choice. The residuals were small but measurable. Four separate forecasts failed when the global mean acceleration was reversed.

## What changed

Two products of input waves drive the initially empty spatial frequency 2q. The first is the square of a long wave at q. The second is the product of the conjugates of two short waves whose indices sum to −2q. [R311](../../round311/pairs/report.md) measured the two complex contributions. Here the question is whether their phases and magnitudes can be chosen in advance to make them cancel.

We chose input amplitudes to match the predicted contributions at the endpoint. The remaining phase of one short wave selects destructive interference, constructive interference, a quarter-turn control or a cancellation phase calculated with the background held fixed. The first three settings target the complex outputs 0, 1 and (1+i)/2 after division by the predicted constructive amplitude. All four settings use the same input powers. The free-energy spread never exceeded $4.45\times10^{-16}$ of its matched reference. The scaled potential spread remained below $1.48\times10^{-27}$ on that scale.

![Signed output and residual amplitudes](cancel.png)

## Results and failures

At each of three resolutions we used three predicted phase drifts and four phase settings. The [predeclared limit](protocol.md) was an absolute complex error of 0.001 in constructive units. All 36 original-law endpoints passed, with the largest error under 0.000100. For the nine destructive settings the remaining amplitudes were 0.000000468 to 0.0000867. Each exceeded its own conservative leakage threshold of twenty times the peak measured in the matched coupling-null launch. The fixed-background phases left 0.0187 to 0.147 of the constructive amplitude.

We repeated the same preparations without retuning under three interventions. All 36 coupling-null and 36 canceled-mean endpoints passed. Reversing the mean gave 32 passes out of 36. The four failures were all at n=60 and target drift −0.20. They covered the four input phases with errors from 0.00146 to 0.00154. The largest leakage threshold across all groups was 0.00000106. Halving the quadrature resolution changed the forecasts by at most 0.000000120. Neither diagnostic explains the failures. The calculation approximates the time evolution of the background and the source magnitudes. We have not isolated which error dominates.

The phase chosen for cancellation under the original rule produced substantial output under changed forces. At n=60 the remaining amplitudes were 3.33–34.33% with the mean acceleration removed and 6.70–68.53% with it reversed. The calculation concerns one temporal component of one spatial mode at a specified time. [The time-window test](../../round319/window/report.md) addresses how quickly it reappears. No loss of total energy follows from this cancellation.

[Derivation](methods.md) and [replay](replay.md)
