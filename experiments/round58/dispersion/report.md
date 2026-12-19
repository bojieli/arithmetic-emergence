# Can the lattice predict the rates of two written clocks?

**For the wider writes, an early speed measurement and a stationary calibration predicted both later rates within 0.1% in 66 of 72 trials.** Simple relativistic slowing passed 22 of the same 72 trials. An additional calculation using the tag's internal spatial pattern passed all 72. These are tests of a specified lattice and a supplied recording apparatus.

## What was predicted

A three-dimensional pulse carries a neutral oscillation. At time 60 an external writer copies a spatially restricted oscillatory signal into it, choosing either sign. The copied signal, called the tag, varies over the five internal residues at each site. We then observe both phases for 120 units without further writes. The writer uses a separate moving wave to prepare its input. Forecasts use the neutral center's prewrite speed and the two rates measured in independently simulated stationary records.

Our [earlier experiment](../../round57/jointclock/report.md) suggested a correction for finite lattice spacing. To test it prospectively, we excluded the original nominal launch speed 0.35. We crossed four launch speed settings, three directions, five radii of the write region and two signs. [The protocol](protocol.md) designated radii 6, 8 and 10 as the wider subset. We froze rate predictions before running the moving writes. These are 120 related deterministic cases. Opposite signs share the underlying calibration and are not statistically independent replicates.

One candidate multiplies both stationary rates by $p=\sqrt{1-v^2/c^2}$. The primary alternative accounts for the fact that a hop couples displaced parts of a Gaussian profile. Their overlap depends on hop length, width and direction. The moving profile is assumed to contract longitudinally. For each rest frequency the resulting approximate dispersion determines the wave number k associated with measured speed v. The rate along the moving center is $\omega-kv$. Thus the two predictions use one measured speed while permitting frequency-dependent corrections. See [derivation and readouts](methods.md) for the equations.

## Signal failures and rate errors

![Joint clock results by direction, nominal speed and writing radius](outcomes.svg)

Across all radii 94 of 120 cases passed the signal checks. All 24 radius-four comparisons failed. At radius five, two of 24 failed. No wider case failed screening. A stationary radius-four tag lost 1.994 turns relative to the uninterrupted reference and approached zero amplitude. Such a phase cannot support the same precision claim as the large-radius records. All 94 usable cases also passed the additional check requiring fewer than a quarter turn of relative phase change at rest and in motion.

The primary forecast passed 86 of 120 cases, including 86 of 94 usable cases. Kinematic slowing passed 26 of 120. The plane-wave and fixed-width alternatives passed 22 each. With no slowing, no pair passed. At the lowest launch setting, 0.20, all four moving models passed every usable case. That setting alone cannot discriminate between them.

For the wider writes, mean absolute carrier and tag rate errors were 0.0300% and 0.0320% under the contracted model, versus 0.302% and 0.293% with kinematic slowing. The two directly observed moving-to-rest rate ratios differed by less than 0.090% across those writes. Their close agreement therefore coexisted with a measurable error in the proposed common slowing law.

## Why direction matters

All eight usable misses of the primary forecast involved the tag at nominal speed 0.50 along X. Its fitted rate was about 0.110% to 0.133% below prediction. The carrier rate was about 0.095% below prediction. Replacing the early speed by the later measured speed repaired those eight comparisons but lost eight on the diagonal. The [retrospective check](velocity.md) does not replace the original score.

An ordinary X hop moves the tag between neighboring values of its five-site profile q. The profile overlap is
$$
\chi=\frac{\sum_j q_jq_{j+1}}{\sum_j q_j^2}=0.741612.
$$
The tag-sensitive [supplement](bands.md) multiplies the ordinary X hopping contribution by this value. A five-step hop restores the same internal profile, and W motion does not change it. The calculation has no fitted coefficient. The supplementary forecasts were frozen during acquisition, before inspecting moving outcomes. They were separate from the earlier primary forecast.

This change passed **94 of 120 cases, all 94 with adequate signal**. The worst usable tag error was 0.0929%, below but near the 0.1% cutoff. A second calculation allowed the profile to follow the lowest linear band as wave number changed. It passed 86 of 120 and failed eight diagonal cases. Across usable tags its mean absolute error was slightly lower than the fixed-profile correction, 0.0278% versus 0.0293%. The fixed profile gave the more consistent result at the stated threshold. The data do not establish that the profile remains exactly fixed.

## Accurate average rates do not guarantee a readable sign

A sign test now counts one matched pair of positive and negative writes. Success requires adequate magnitude and both signs correct. The three sparse decision times are +96, +108 and +120 relative to writing. A stricter test scores every late tick from +96 through +120.

A stationary written reference triggered at the same laboratory age and replayed with the contracted model passed the sparse test in 15 of 60 pairs. Triggering that reference at the inferred internal age of the moving packet instead raised the count to 57 of 60. Only 26 of the 60 passed every late tick. Replaying the age-adjusted reference with the simple kinematic factor gave 40 sparse and 18 continuous passes.

Direct access to the separately evolved moving pilot gave 58 sparse and 48 continuous passes. Among the 36 wider pairs, that pilot passed both tests in every case. The age-adjusted stationary reference with the contracted model passed 35 sparse and 21 continuous tests there. A phase estimate can drift or fluctuate near a zero even with a small average frequency error. Reporting only the sparse test would conceal those failures.

## What this establishes

A finite-radius write can preserve two readable oscillations on this three-dimensional graph. At this mesh, knowing both the envelope and its overlap between graph sites helps predict their rates. Agreement of the observed slowing factors does not by itself imply the relativistic formula for either one. The projected calculation assumes the shape, contraction, lattice transport, stationary reference and detailed internal mode. The pilot is an external resource at writing. We have tested a specific wave model over a finite time, with no evidence here that arithmetic alone produces spacetime or that all clocks follow these equations.

See [methods](methods.md) and [reproduction instructions](replay.md). All reported moving cases and their controls are retained.
