# Can a moving clock pass the test on the wrong path?

Yes. A clock reading at two endpoints alone is insufficient. This package contains two ways to catch the problem on the same finite-volume wave records. The first compares the elapsed readings throughout the interval. The second asks whether spatial and temporal phase derivatives agree with the proposed clock velocity.

## What was measured

The free packet is a positive-frequency solution in the second character of a period-five arithmetic graph. The visible torus has physical side L=120 and spacing .025 in each direction, with exact spectral evolution of all five occupied transverse bands. The fractional intensity and signed charge in a radius-four sphere come from unprojected spatial reconstructions, normalized by full-volume sums. The moving timing signal uses the complex projection on a central transverse tile. Each preparation has a laboratory focus at 34.35. Observations span 29.4 to 39.3 at spacing .1. The stationary launch supplies the clock calibration.

The boosted preparation explicitly applies the Lorentz transformation to the rest spectral weights. The translated preparation shifts all wave vectors by a common axial increment instead. The local observer uses one simultaneous axial aperture and its canonical momentum to estimate position and velocity at 29.4. It then follows that straight line. The unknown constant phase is handled through H, a ratio of logarithmic derivatives calibrated against the stationary record. There is no velocity label used in the inference. These are diagnostics with a chosen metric, a reference waveform and coherent access to the charged field. They do not demonstrate a receiver with finite communication speed.

## Straight paths and deliberately fitted curves

The measured delay divided by the velocity-based delay should be near one, with a ±5% tolerance. The timing score also bounds the maximum accumulated age error by 1% of the predicted endpoint age. The enclosure floor is above .5548 for all four straight-line comparisons, including their stationary counterparts. These observations apply to the specific free d=8 preparations.

| Launch | Nominal speed | Delay ratio | Relative checks passed | Phase derivative checks passed |
|---|---:|---:|---:|---:|
| Boost | .20 | 1.00377 | 99/99 | 100/100 |
| Boost | .35 | 1.00405 | 99/99 | 100/100 |
| Translation | .20 | 1.13957 | 0/99 | 7/100 |
| Translation | .35 | 1.13576 | 0/99 | 7/100 |

With a continuous phase lift, a path with the same endpoints can have exactly the same elapsed phase while bending shortens the predicted proper time. The adversarial comparison uses the measured endpoint itself to fit a sine bend. This procedure deliberately leaks the target answer. Both translated cases then satisfy the endpoint and absolute-error cutoffs. Only 47 and 52 relative checks pass respectively, and neither passes a single joint phase-derivative check along the fitted curve. The bends lack sphere inventories in the free archive. Their scores concern timing only.

A second problem comes from first-order insensitivity. For a perfectly boosted radial wave, the first-order change of phase age along a perturbed trajectory equals the first-order change in the predicted path time. A wrong trajectory can therefore have a surprisingly small timing residual. The [variation calculation](variation.md) derives the next term and the additional error from unknown-phase calibration. Centered numerical variations at displacement .0005 agree with the continuum coefficients to within 1.5×10⁻⁸ in absolute terms. This numerical statement compares two continuum calculations. The finite lattice has additional errors.

Writing A for the inferred age and Γ for the factor associated with the instantaneous trajectory velocity v, the [derivative check](covector.md) tests Aₜ=Γ, Aₓ=−Γv/c² and √(Aₜ²−c² Aₓ²)=1, normalizing discrepancies by the scale of the motion effects. The derivative of the inferred age is estimated locally from the measured phase derivatives divided by the stationary phase derivative at the inferred age. This condition catches the fitted curves. It is also sensitive to sampling and finite volume. For example, a separate L=60 free box with d=8 and boosted speed .20 passed only 34/100 joint checks. That smaller-box record is outside this package.

## Measurement noise

[The noise experiment](noise.md) adds independent circular Gaussian errors to moving probe samples only. In 256 deterministic repetitions per level and case, the primary observer at boosted .20 passes every relative check on all 256 trials through RMS 10⁻⁵ of the starting aperture maximum. At 10⁻⁴ it passes them on 139 trials. At 10⁻³ it passes them on none, even though 239 endpoint-timing scores still pass. The translated .20 preparation at that largest error has 16 spurious endpoint passes. These are counts for a stipulated error model with an exact reference. There are no new propagation runs or noisy sphere checks.

A cubic least-squares derivative on a fixed .4-wide interval reduces the spatial derivative noise amplification from 38.01 to 5.01. At RMS 10⁻⁴ the median absolute speed change on boosted .20 drops from .00190 to .00033. The number of complete timing passes increases from 139 to 153. A better spatial derivative leaves the individual noisy phase measurements and clock calibration exposed.

## Replay

Run `sh replay.sh scores` and optionally `sh replay.sh noise` in this folder with Python 3. The first checks SHA-256 digests, recalculates the continuum variations and scores the archived complex apertures and sphere sums. The second regenerates the receiver errors and repeats the paired estimators. The software is offline. The original propagation, spatial synthesis and initial spectral optimization are outside the replay. The broader studies in [primary.md](primary.md), [protocol.md](protocol.md), [phase.md](phase.md) and [nonlinear.md](nonlinear.md) include other grids, speeds and coupled records beyond these two free comparisons.
