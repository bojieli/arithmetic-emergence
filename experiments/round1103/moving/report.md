# R1103 · A moving core retains a bit, and its timing depends on the launch

**A rotating Gaussian in the commuting model self-concentrates and moves.** At speed .2 the interacting run retains 82.0% of its launch energy inside radius 100 and correctly reads chirality on 21 of 21 late probes. The free wave retains 4.7% and has no late probe above the decoder threshold. Yet the free wave easily passes the ±500 ppm timing target. The primary interacting run misses it by 17 ppm. A follow-up that reduces the moving amplitude by 1.02% passes at +77 ppm.

This experiment uses the ideal [R1101](../../round1101/memory/report.md) preparation on [R1099](../../round1099/commute/report.md)'s Z25 × Z5. Every x label sees the same y-dependent trajectory. That five-field restriction is exact under the imposed homogeneous continuum operator. Axisymmetry still allows radial concentration and translation along z with the transverse divergence appropriate to three dimensions. This leaves open independent x perturbations, nonaxisymmetric instabilities, the actual microscopic spatial medium and indefinite survival. We ran to 8,000 units, one fifth of the R1101 radial duration.

## Original test and controls

The [protocol](protocol.md) fixes a rotating width-70 Gaussian of peak amplitude .009208151015845567. Motion adds a carrier gradient and envelope velocity, leaving the initial width and amplitude unchanged. All distances and speeds below use speed-one units. The cloud has no prepared equilibrium profile or neutral tail. No clock drive acts after launch. The base time step is .1 and mesh spacing 1.

Energy entries below are medians over 6,000–8,000 at stride 100 inside a sphere following z=vt, divided by the corresponding total initial energy. The two timing slopes use unwrapped phase at transverse radius ten on this same track from 2,000 through 8,000 at stride one. The residual is 10⁶(γ Ω_moving / Ω_rest − 1) at equal lab times. The age column evaluates the rest slope at times divided by γ. The tolerance applies to the lab column.

| Preparation at .2 | Rest E100 | Moving E100 | Lab ppm | Age ppm |
|---|---:|---:|---:|---:|
| Interacting, primary | 82.53% | 82.02% | −516.7 | −529.8 |
| Free, same fields and velocities | 4.35% | 4.75% | +18.1 | +8.5 |
| Interacting, half dt | 82.53% | 82.05% | −520.8 | −534.1 |
| Interacting, h = 2/3 | 82.53% | 82.02% | −516.6 | −529.8 |
| Wider absorber placement | 82.50% | 81.98% | −510.7 | −525.4 |
| Symmetric axial boundaries | 82.48% | 82.00% | −484.8 | −505.9 |
| Amplitude adjusted, primary box | 82.53% | 82.60% | +76.6 | +63.4 |

The two primary interacting late chiralities measure 12.80 and 12.85 times the rest launch reference at their medians. The free medians are .022 and .025. The sign never reverses in either primary model, so the amplitude threshold is consequential. Both free signals remain above the distinct 5% minimum amplitude requirement for measuring phase. Reversing b and the spatial phase gradient together gives the expected conjugate moving field, with maximum phase discrepancy below 5 × 10⁻¹³ radians after correcting the sign. This follows from the y reflection and is a numerical check.

The moving interacting energy inside radii 50 and 150 is 66.5% and 85.7% of launch, compared with 0.64% and 14.2% free. Maximizing the radius-100 energy over nearby centers instead of following the nominal path changes the primary moving fraction by less than .01 percentage point. The initial moving fraction inside 100 is 74.7%. Rest and moving late energy within 100 each exceed their initial local value by about 10%. This supports assembly and persistence over this experiment. It does not establish a permanent bound state.

At rest, the late median E100 is 11.555, compared with 11.557 in the R1101 spherical code. Maximum absolute discrepancy over 81 common samples is .023. The analytic launch integral (`analytic.log`) agrees with numerical energies to 17 ppm. Independent free Fourier evolution (`freecheck.log`) with continuum space predicts +12.04 ppm at continuum time and +18.15 ppm at the discrete time step. The discrepancy between the latter and the simulation is .012 ppm.

## Detector motion and reference age

The nominal phase slopes are .40746427 at rest and .39902555 in motion. The axial intensity centroid on the ρ=10 line moves at .200287, consistent with a radius-150 energy centroid at .200284. The intensity peak gives .200293. Substituting the peak's fitted dilation factor **alone** changes −516.7 to −455.6 ppm. Sampling the peak trajectory as well gives −516.5 ppm. Its +61.1 ppm kinematic correction cancels a −60.9 ppm phase shift from moving the detector.

This cancellation can be checked directly at the intensity centroid. Near the track, the measured phase gradient of q averages .083264. The shift in the unwrapped clock advance is approximately minus this gradient times the displacement of the probe. The measured time-dependent gradient predicts a slope change of −59.75 ppm, compared with −59.65 ppm observed and +59.88 ppm from the velocity correction. The corrected result is −516.47 ppm. Changing the velocity only in the comparison can produce a spurious pass.

Matching rest phase to accumulated age from smoothed centroids gives −529.8 to −530.0 ppm over three smoothing windows. Nominal age comparison by endpoints instead gives −490.5 ppm. The rules disagree near the target, with more [interval checks in R1106](../../round1106/age/protocol.md). The brightest point can move between opposite sides of a transient shell near 1,800, making its inferred proper-time history sensitive to smoothing. Even the symmetric rest run has a maximum 30.73 units off center then, so the supplemental prediction of sub-.01 peak drift fails over the entire run. Its centroid stays within 8 × 10⁻¹³ and the peak stays within 3 × 10⁻¹¹ after 2,000. The asymmetric primary box permits a late rest drift up to 1.35 units.

## Energy intervention

The original launch sets the same peak amplitude and width in both frames. Its moving energy is 14.58319, exceeding the γ-scaled rest energy of 14.28889 by 2.06%. The dominant carrier term in the launch integral scales as A²γ² at fixed spatial volume. The [supplementary comparison](follow.md) multiplies A by 1/√γ, leaving the width and motion rule untouched. This gives 14.28855, within 25 ppm of γ times the rest value. It changes the internal state and does not impose a Lorentz-transformed core. At .2 this adjustment raises the comparison from −517 to +77 ppm. The centroid proper-age slope is +63.5 ppm and the nominal age endpoint gives +50.7 ppm. The adjustment was proposed after observing the primary miss.

## Transfer without retuning

The [supplementary protocol](transfer.md) specified wider and half-step repetitions plus a new comparison at speed .3. Both .3 runs used the same new reference at rest, walls at ±4000, radial extent 2400 and absorption in the outer 800 units. These results preserve the original timing and energy definitions.

| Launch | Moving E100 | Lab ppm | Age ppm | Timing |
|---|---:|---:|---:|---|
| Adjusted .2, wider box | 82.57% | +84.7 | +70.0 | Pass |
| Adjusted .2, half dt | 82.60% | +72.5 | +59.2 | Pass |
| Original .3 | 81.47% | −1,184.4 | −1,231.1 | Fail |
| Adjusted .3 | 82.75% | +222.9 | +176.2 | Pass |

All four passed the late chirality test on 21 of 21 samples. The first-order .3 forecasts were −1,210 and +179 ppm, so the actual residuals were 26 and 44 ppm higher. Fitted intensity centroids had velocities .300482 and .300471. Measured-path age corrections changed the corresponding nominal age results by less than one ppm. On these long windows the movement of the probe does not account for the large difference between preparations. The 500 ppm result covers a fitted slope over 6,000 time units. It alone gives no such bound for shorter intervals.

An [exploratory binding estimate](scaling.md) assumed that the rest frequency deficit below the massive continuum scales as the square of the enclosed rest energy. This diagnostic uses observed late E100 divided by γ. It predicts −1,454 ppm for the original .3 launch, capturing the sign and most of the observed discrepancy. For the adjusted launch it predicts −119 ppm, the wrong sign. Increasing the aperture to 150 changes that prediction to +164 ppm. The sensitivity (`scaling.log`) prevents a unique attribution to binding energy. Matching leading energy also changes integrated rotation and local amplitudes. [R1107](../../round1107/strain/protocol.md) compares different preparations at the same leading energy.

## Reproducibility

See [methods](methods.md), measurements (`results.log`), trajectory diagnostics (`track.log`), centroid comparison (`centers.log`), compact data (`compact`), finite-data checks (`validation.log`) and [replay](replay.sh). All 19 launches ran on cloudml2 in the designated GPU set alongside existing jobs. They used at most 1.85 GB of explicit GPU arrays per run. Input hashes separately preserve the primary, secondary and post-primary comparison designs.
