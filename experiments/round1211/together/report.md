# Two readings of one accelerated field

Two internal phases of one field recorded **77.9204 and 77.9191** units of elapsed time during 80 laboratory units of free travel. Their measured path predicts **77.9243**. A localized change of potential accelerated the initially stationary field. The experiment supplied neither a moving profile nor a target velocity. It supplied the speed scale, external force, initial modes, reference calibration and common detector.

## Setup and primary test

The [protocol](protocol.md) adapts the [separate clock experiment](../../round1209/drive/protocol.md). Use both k=1,2 harmonics simultaneously in the five-cycle of the compensated lattice, B=.95, Ωh=.8. With θ=2πj/5 for label j, initial displacement from unit vacuum is F(x)(cos θ + σ cos 2θ), velocity F(x)(m₁ sin θ + σ m₂ sin 2θ), mₖ²=(1−cos kθ₁)/4 where θ₁=2π/5. F is Gaussian of width 12 and amplitude .009208151015845567. Set σ=1 initially and equilibrate the bond variables. No spatial phase twist. Calibrate both phases on an otherwise identical mixed field at rest.

From t=0 to 128 multiply the on-site potential by a=1−g or a=(1−g/2)² where g=x exp(−x²/(2·96²)) sin²(πt/128)/128, with a quintic taper from |x|=240 to 288. Then restore a=1. Compute the center by weighting positions by energy with bond contributions split equally between endpoints. At this point interpolate both internal Fourier components and convert their unwrapped phases to ages by monotone inversion of the corresponding rest phase. The path prediction sums √(Δt²−Δx²/B) at .25 cadence. Compare changes in each age to this prediction and to each other, dividing errors by predicted elapsed time.

All 18 primary comparisons (`scores.csv`) passed on all 17,955 eligible pairs of endpoints between 128 and 208 with at least 32 proper time units. These overlapping intervals are correlated. The comparisons include two force profiles, two meshes, amplitudes scaled by 1, 1/4 and 1/16, a relative sign change at full amplitude and time-step controls. The nominal h=1/8 first drive yields speed .2263√B. Switching from h=1/4 to 1/8 changes the largest individual error for the second mode from 147.27 to 143.69 ppm. Halving the step alone on the coarse grid changes it by .03 ppm. Independent integration (`../../round1212/independent/audit.csv`) reproduces the pass and finds sensitivity to shortening the interval threshold.

## Additional checks after the primary result

The [extended experiment](extension.md) increases the domain length from 768 to 1280 and duration to 360. Here are the largest absolute errors in ppm at h=1/16. The straight detector uses only the release center and velocity B times field momentum divided by energy at release. The displacement detector weights by squared deviation from the unit vacuum.

| Force profile | Shared detector | Through time | First | Second | Pair | Minimum energy fraction within radius 24 after release |
|---|---|---:|---:|---:|---:|---:|
| Linear | Energy | 208 | 172.6 | 142.8 | 102.2 | .746 |
| Squared | Energy | 208 | 76.3 | 40.8 | 50.4 | .762 |
| Linear | Energy | 360 | 172.6 | 142.8 | 102.2 | .575 |
| Squared | Energy | 360 | 142.1 | 148.3 | 59.7 | .594 |
| Linear | Straight | 360 | 172.6 | 142.8 | 102.2 | .575 |
| Squared | Straight | 360 | 142.0 | 148.3 | 59.7 | .594 |
| Linear | Displacement | 360 | 7179 | 5961 | 1896 | .212 |
| Squared | Displacement | 360 | 6998 | 5626 | 1951 | .211 |

Both energy and straight detectors pass on all 318,003 eligible post-release intervals through 360 for each drive. For the linear drive the predicted elapsed time is 225.98048 and the two readings are 225.98688 and 225.98170. The alternate detector (`long.csv`) moves along a different path and eventually samples a region with little energy. The 50% retention threshold is weaker than the 80% threshold used in other material clock experiments. Neither drive establishes persistent matter.

## What happens while the force acts?

This is an exploratory inference after examining the post-release data. Multiplying the potential by a changes the small-amplitude squared frequencies by the same factor. A local approximation therefore integrates √a times the path increment. This assumption about how the external force couples to the clocks is explicit in the equations.

During the linear pulse the path alone predicts 126.5182 while both phases read about 125.81. Including the frequency factor predicts 125.8235. Over the entire 0–360 record (`whole.csv`) the largest individual discrepancy falls from 14,174 to 359.5 ppm for the linear drive and from 13,877 to 177.7 ppm for the squared drive. Each reference uses its own 32-unit interval threshold. The pair comparison remains close even when both readings disagree with the path. See drive-only data (`during.csv`). This is evidence for a common response to the chosen potential in a restricted regime. It does not establish universal relativistic time or dynamical gravity.

Run sh replay.sh here. The [generator](generate.py) edits a frozen copy of the original solver. [Scoring](score.py), [extended solver](extra.py), [alternate detectors](evaluate.py) and traces (`traces.csv`) accompany the report. Cached data can be moved aside for a fresh simulation.
