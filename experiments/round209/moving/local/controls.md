# Which measurements distinguish clocks?

The main comparison in this study changes a launch prescription while keeping the graph and propagation law fixed. A global and a local observer can infer different velocities for the very same solution. The following checks address whether that freedom of observation can make a weak clock look good. None addresses how an autonomous physical system would choose a waveform library, identify the correct internal harmonic or supply the assumed space and time units.

## The timing residual can be insensitive to observer error

For a boosted radial scalar and straight center, the first variation of calibrated elapsed phase age equals the first variation of the path proper time. [The variation calculation](variation.md) derives the second derivative, including the effect of a phase-origin error from an off-center initial sample. Centered finite differences at perturbation size .0005 on the continuum waveform gave maximum absolute errors 5.59×10⁻⁹ for the aligned first derivative, 1.44×10⁻⁸ for the H-calibrated derivative and 1.34×10⁻⁸ for the aligned second derivative. These are continuum internal checks on the formula. A spatially distributed finite-volume lattice waveform need not satisfy the same identities.

At d8 L120 in free propagation, the largest absolute first variation measured over the three path directions and four selected subintervals was below .00064 for the directly phase-aligned boost controls. It ranged from .0485 to .1101 in the corresponding translations. For H calibration the discrepancy from the predicted variation was below .0016 on each boost. Even the most accurate observer here still uses a discretized stationary waveform. At d2 L60 the maximum discrepancy increased to .0507 on boosted .35. The controls use the prescribed nominal center to test a formula. Their trajectory is not used for the actual local clock.

## A fitted trajectory can defeat the endpoint test

For a continuous phase trace that does not acquire extra windings, elapsed endpoint age depends on the endpoints. The path proper time also depends on the intermediate motion. Concavity of the time-dilation factor in velocity implies that bending a straight interpolation reduces its proper time. An adversary can sometimes use the endpoint reading itself to pick a sine bend and force agreement. This procedure is an intentionally invalid operator test.

At d8 L120, every translated launch failed the independent local clock but passed the endpoint and maximum age-error cutoffs under this manipulation. The fitted .20 path required a maximum bend of .279, the .35 path .456. They respectively passed only 47 and 52 of the 99 individual delay tests. The held-out .275 path passed 51. The reverse .20 run mirrored the corresponding positive case. A single scalar terminal reading is therefore inadequate evidence for uniform timing.

![Timing and derivative checks](timing.svg)

The [phase derivative check](covector.md) uses the local time and spatial derivatives of the phase age. Along an ideal straight center their expected values are Γ and −Γv/c². We also check the associated unit Lorentz norm. All 100 samples of all four d8 L120 boosted straight lines passed each of the three relative comparisons. The worst discrepancy relative to the size of the motion corrections was .0208 with the canonical derivative. Translation passed jointly on six or seven samples. A post-hoc fitted translation passed on none. Fitting a bend to an already accurate boosted case reduced its successes to between 28 and 30. Agreement with the accumulated timing score does not imply agreement with its local derivatives.

The smaller free boxes demonstrate a failure. At d8 L60, boosted .20 passed only 34/100 joint derivative checks versus 100/100 at .35. Using finite differences in time gave 33 and 100. Fixed L=60 refinement is therefore insufficient evidence of a universal large-volume limit. The independent time difference uses future samples and belongs only to the diagnostic controls.

## A missing phase and an unknown registration age are different problems

A constant complex gain cancels in the calibrated derivative ratio H. In the [narrow calibration](phase.md) a two-unit age interval removes competing roots on these records. A fixed starting age of 29.4 gave 17–18 of 99 relative passes on the d8 L120 boosts despite a good terminal reading. Raw nearest-phase alignment passed at only one of 16 tested phase offsets per boost.

The [broad calibration](register.md) discards that age interval. With all 15 units of the stationary library each of the 24 d8 L120 moving starts, including the delayed crops, has three possible ages from H alone. A second local datum W=√(φₜ²−c²φₓ²) picks the best matching branch. The recovered age agrees with the narrow rule within 4×10⁻¹⁵ on each original free d8 L120 record. Repeating the registration and local center estimate after removing one or two time units at the start, all four signed boosts pass all remaining 89 and 79 delay comparisons respectively, and every translation passes none. These comparisons use the same simulated packets at different starting times. They are not independent random replications.

For the frozen binary-valued stationary library, [the rational branch check](certificate.md) verifies that all 24 preferred branches persist when H and W each change independently by up to .001 in the model's units. This bound is for the exact linear interpolation rule on the observed library. It does not account for field measurement noise, errors in the library itself or the conditioning of the resulting time estimate. A stationary monochromatic scalar would give no unique age at all from these two data.

## Receiver noise

[The noise protocol](noise.md) perturbs the projected moving readings while holding the stationary reference exact. The independent circular Gaussian noise model is a synthetic measurement control. Reported counts describe the deterministic seeded trials under this model. There is no claim that their distribution represents physical environmental errors.

For the d8 L120 free boost .20 all 256 trials pass all delay checks through relative RMS 10⁻⁵. At 10⁻⁴ all pass at the endpoint, but only 139 pass throughout. At 10⁻³ no trial passes throughout and 239 still pass the endpoint criterion. In the matching translations at 10⁻³, 16 false endpoint passes occur. At .35 the stronger delay is easier to resolve. At 10⁻⁴ the boost still has 252 complete passes. Even there the largest tested noise reduces complete passes to ten.

A wider cubic derivative stencil lowers the theoretical white noise gain from 38.01 to 5.01 on the fine grid. The median absolute speed perturbation for boosted .20 falls from .00190 to .00033 at 10⁻⁴. Complete passes increase only to 153. The paired outcomes include 42 gains and 28 losses. Improving one derivative leaves individual frame noise in the accumulated phase. No statistical significance claim is made about a modest improvement in a single count.
