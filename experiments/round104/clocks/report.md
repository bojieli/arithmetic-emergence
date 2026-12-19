# Do clocks agree at longer wavelengths?

**The mismatch shrinks, but it remains measurable.** The two internal modes approach a fractional sensitivity ratio near 1.335 in the extended-wave experiment. A common change of clock rate would give 1. Their squared frequencies respond much more nearly alike.

![Long-wave comparison of clock ratios, the additive squared-frequency alternative, and tolerance dependence.](limits.png)

## A prediction before the runs

In R96 two oscillations on different wavelength branches traveled together and gave incompatible clock shifts. Here both oscillations use the long-wave branch. We ask how they respond to the same slowly varying external field when the wavelength increases, the packet broadens, or its center comes to rest.

The measured signal is the phase change averaged over opposite source signs relative to an otherwise identical undriven launch. The earlier response in this rule was approximately proportional to the squared field. Each clock's inferred sensitivity divides that phase change by its vacuum rate and by the time integral of the squared field it samples. When comparing co-moving clocks the same velocity factor appears in both sensitivities and cancels.

At rest, a uniform weak field gives a frequency correction $\delta\omega_r\simeq\beta_r\Phi^2$. The [frozen prediction](protocol.md) gave $\beta_1/\omega_1=0.00016465$ and $\beta_2/\omega_2=0.00012320$, a ratio of **1.33648**. The two vacuum frequencies remain different at zero longitudinal momentum. They are 0.46484 and 0.53757 in lattice units.

## Separating carrier wavelength from packet width

A localized packet has finite momentum width even when its mean momentum is zero. To remove that uncertainty we separately evolved infinitesimal extended clocks on the same microscopic law with a smooth periodic source. Its wavelength grew from 160 to 5,120 sites. The source amplitude was scaled to keep the induced field roughly constant.

At 5,120 sites the ratio was **1.33542** for standing clocks and **1.33527** for one longitudinal oscillation across the box. Both sequences at the last two sizes agreed with the precomputed ratio to within 0.10%, beating the 2% criterion. Halving the source changed either ratio by less than 0.0000008 at the largest size. The smallest sizes differed appreciably and the approach was nonmonotonic. These finite runs support a persistent gap without proving an infinite-volume limit.

The extended calculation uses an exact symmetry reduction of the linearized packet equations around the evolving nonlinear background. An independent full real-field finite difference on a smaller lattice reproduced both carrier and alternating components within $6.7\times10^{-11}$ at probe amplitude 0.001. The extended experiment changes the external source shape and the spatial extent of the clocks.

## Two localized clocks in one nonlinear field

The second experiment launched both harmonics together in three visible dimensions. We matched their measured center velocities using only no-drive launches. The 12 primary settings crossed speeds 0, 0.125, 0.25 and 0.5 with three geometric scales. Box lengths were 72, 96 and 120, and observation times were 38.4, 51.2 and 64. Widths, source geometry and preparation times scaled with the box. These are changes of physical extent at fixed lattice spacing.

At the final observation, the two inferred sensitivities had ratios from **1.305 to 1.387** after accounting for their measured spatial profiles. The dispersion calculation predicted all 12 ratios within 4.15%. Without separate profile averaging the measured fractional phase-change ratios ranged from 1.240 to 1.348. A narrow detector gave profile-corrected ratios from 1.269 to 1.392. The discrepancy persisted under these changes.

The tolerance matters. Allow a separate best common coefficient for each pair. Every pair can agree within 20%, but none agrees within 5%. Even the best coefficient in each pair requires a worst error between 13.23% and 16.22%. A single coefficient shared across all 24 individual clocks requires a worst error of at least 32.84%.

## A different prediction from the same measurements

After observing the extended waves and before collecting any localized data, we [specified another test](squared.md). A common additive shift $\delta(\omega^2)=U\Phi^2$ predicts a larger fractional response for the lower-frequency clock, proportional to $1/\omega^2$. The squared ratio of vacuum gaps is 1.33743, close to the independently predicted fractional sensitivity ratio of 1.33648.

We inferred $U$ for each localized component using twice its laboratory carrier frequency times its measured phase shift divided by its sampled field integral. In the primary grid the ratios of these inferred coefficients ranged from 0.987 to 1.043. All 12 pairs admitted a common value within 5%. The largest pairwise minimax error was 2.09%. A single value common to all 24 components still requires at least 5.91% worst error.

Using the theoretical first-mode zero-momentum coefficient gave all 24 terminal phase shifts within 20%, with a worst error of **19.991%**, barely within tolerance. A separate calibration using just the first mode of the middle-scale standing pair transferred to all 23 held-out components with 2.69% median and 8.90% maximum error. Absolute agreement depends on the detector. For example, the original dispersion model predicted the narrow-aperture ratios accurately but its median absolute component-phase error was 42.35%.

## Time and volume controls

The middle-scale standing ratio was 1.3562. Enlarging only the box changed it to 1.3559. Shortening the observation to 25.6 units gave 1.2335. Observing for 76.8 units in the larger box gave 1.3283. In the primary midtime comparison, 10 of 12 ratios met the 10% dispersion criterion. The largest error reached 12.40%. The endpoint matters, especially before enough clock periods have elapsed.

## Does interaction between the two waves explain the mismatch?

The response odd in source sign peaked at $3.55\times10^{-7}$ radians or less on the broad detector. This prompted [an additional control](interference.md). At the middle scale we reduced both launch amplitudes fivefold or reversed their signs. The signed traces scaled by 0.2 or −1 to within $7\times10^{-7}$ in fitted gain. In contrast, the even terminal phases changed by less than 1.2 parts per million. A separate calculation linear in packet amplitude and quadratic in source strength, with no mutual coupling between waves, reproduced all 24 primary even phases within 0.0095%. This points to a finite-amplitude contribution to the signed signal while leaving the measured even mismatch intact.

The two clock responses approach a simple relation in this long-wave regime. The evidence favors a nearly shared addition to squared frequency over a common fractional rate change. This is a property of the tested dispersion, two internal harmonics and detector choices. It does not imply that the external field is a gravitational potential or that the lattice generates spacetime.

[Equations and controls](methods.md) · [Replay](replay.md) · Localized results (`results.json`) · Extended waves (`plane.json`) · Squared-frequency test (`squared.json`) · Interaction controls (`interference.json`)
