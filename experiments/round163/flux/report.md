# Equal free energies can generate unequal attraction

A pair of low-frequency waves can carry energy while their momenta cancel. This lets us change a source's internal motion without giving it net axial momentum. Does a nearby probe respond to the source's energy, or to the spatial differences appearing in the microscopic force?

**The answer depends on the interaction.** For the one/four law, energy weighting fails every one of 27 moving-source tests at a 10% tolerance, even after accounting for spreading and propagation with the measured source intensity. Weighting the same calculation by the source's initial spatial differences puts all 27 impulse predictions within 0.030%. For the full law both weightings pass all 27.

![Measured and predicted transverse probe impulses at matched free energy and zero net momentum](flux.png)

## A direct comparison with no net source momentum

The source and the probe are distinct low-frequency angular modes. Initially their centers are 36 units apart in X. An ordinary wave emitted by one packet affects the motion of the other. We measure transverse impulse per unit probe action by subtracting the isolated probe trajectory from an independent joint simulation.

Start with a resting source. Then prepare equal waves traveling in opposite directions along W with a shared envelope, spatial wave number 0.71 and the same total free Floquet energy. Both preparations have zero net axial momentum. The two waves can separate during the encounter.

- Under the one/four interaction, the impulse falls from 3.367 to 0.867 in units of $10^{-10}$. An independent calculation following the intensity of the evolving source predicts 2.585 if energy sets the normalization. The same calculation weighted by initial one/four spatial differences predicts 0.867.
- Under the full interaction, the impulse falls from 4.022 to 2.966 in the same units. The energy-weighted prediction is 3.071 and the spatial prediction is 2.986.

The initial one/four spatial strength falls to about 33.54% of its resting value despite matching the free energy. The full spatial strength remains at about 97.24%. This difference helps explain why the two laws give different answers. A successful energy approximation in the full law cannot distinguish two nearly proportional predictors.

## How the comparison controls for motion

The auxiliary calculation uses the isolated source's **actual intensity history**, propagated with the ordinary linear equation. It then computes the effect on an independently evolved probe. All three source weightings share this shape and propagation calculation. Only their integrated normalization changes. Each is calibrated once at the centered resting source, for the chosen interaction and observable. A fourth test ignores shape altogether. The [methods](methods.md) give the equations.

We test three nonzero wave numbers, three current mixtures and three offsets at fixed free energy. A second ensemble uses the same geometries with amplitudes chosen to match the one/four spatial strength. The same launch is used for both interactions. The two ensembles test different amplitude constraints on related preparations. Their results are correlated.

With energy fixed, the one/four energy-weighted impulse errors have median 87.21% and maximum 198.28%. The full-law errors have median 2.98% and maximum 3.54%. Using the appropriate spatial strength improves all 27 impulse predictions under each interaction, with worst errors of 0.030% and 1.04% respectively. Weighting by signed angular action passes only nine cases per law. Omitting the shape calculation leaves zero and seven passes respectively.

The matched phase, measured against the isolated probe wave, gives the same allocation of successes. At fixed energy the one/four energy prediction fails all 27 with maximum error 198.24%. The full-law energy calculation is within 4.05% throughout. The corresponding spatial predictions are within 0.017% and 1.43%.

## Holding the one/four strength fixed

At wave number 0.71, the centered balanced source must be given about 2.98 times the resting energy to recover its original one/four spatial strength. Its measured impulse rises to 2.584 in the same units, in line with the change in amplitude. This still falls below the resting 3.367 because the packets move apart. Under the full law the same amplified preparation gives an impulse of 8.846. There is no change to the interaction during a test.

Across the other ensemble's 27 trials, the selected spatial weighting again improves every impulse prediction relative to energy weighting. With one/four coupling, energy passes zero cases and spatial weighting passes all. Under full coupling both pass all 27. The errors repeat almost exactly across the two ensembles, as expected for a response quadratic in the source amplitude.

## Flux controls

The measured axial momentum fraction tracks the selected current mixture to within $10^{-15}$. Reversing both the offset and the direction in 18 matched comparisons changes the transverse impulse by at most $5.62\times10^{-8}$ of its resting value. In the primary trials the balanced source response differs from the mean of its two traveling constituents by up to 0.90% for impulse and 0.82% for phase.

For twelve further mixtures of unequal constituent amplitudes, a prediction from the two endpoint powers alone is within 0.817% for impulse and 0.722% for phase. Including the interference term measured on a third, balanced source reduces those maximum relative discrepancies below $1.54\times10^{-7}$ and $7.09\times10^{-8}$ respectively. This is a separate interpolation using three response measurements at the same wave number, offset and normalization.

## What survives the controls?

We repeated selected encounters with source widths 7 and 13, exchanged harmonics and both coarser and finer spatial and temporal resolution. Across all 128 nonblank preparations including the four reference cases, spatial weighting predicts impulses within 0.119% in the one/four law and 2.48% in the full law. The respective largest errors in matched phase are 0.059% and 2.80%. The energy model passes only ten one/four cases, all at zero wave number. It passes every full case, with worst errors of 4.77% for impulse and 5.60% for phase.

A separate uncalibrated microscopic prediction uses the actual isolated ordinary field and the full discrete interaction on the isolated probe. Across both laws, its relative errors are below $2.58\times10^{-7}$ for impulse and $1.09\times10^{-7}$ for phase. These figures measure agreement within a shared weak-coupling numerical model. The [R133 initial quotient product](../../round133/packet/free/matrix/report.md) compares the two laws directly and predicts their impulse and phase ratios within 5.38% and 1.92% respectively.

The spectral and direct initial sums agree to $3.4\times10^{-13}$ relative. Energy or bond matching errors are below $5\times10^{-16}$. The source-free control gives zero impulse and matched phase. The broad phase residual is below $4.2\times10^{-17}$ radians. Both charged actions stay within $5.6\times10^{-16}$ relative of their launch values. The scaled field remains below 0.051 and the probe detector retains at least 59.2% of its initial amplitude.

This study uses one slab sector, weak scalar coupling, a particular free energy and a finite encounter. It establishes a difference between two choices of interaction. Even a successful energy normalization does not establish universal free fall. The [single-carrier limit](limit.md) explains why internal motion affects the two spatial strengths differently. See the [protocol](protocol.md), [methods](methods.md), [replay](replay.md) and results (`results.json`).
