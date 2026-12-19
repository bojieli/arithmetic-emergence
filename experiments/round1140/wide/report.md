# R1140 | Does a smaller time step change the W70 clock result?

**Halving the time step preserved the speed-dependent result at h=1.** The W70 preparation met the 500 ppm inverse clock criterion at speed .3. At .5 it missed that criterion despite retaining local energy and rotation. Its worst error fell from 856 to 785 ppm. The largest error after refinement uses two exact lattice sites and survives changes in sensor interpolation.

| Speed | dt | Worst absolute ppm | Lab endpoints | Pairs outside ±500 ppm | Worst ppm over ≥3000 | Full endpoint ppm |
|---|---|---:|---|---:|---:|---:|
| .3 | .05 | 404.07 | 2174–3256 | 0 / 12,263,628 | 128.26 | +8.37 |
| .3 | .025 | 381.89 | 2175–3261 | 0 / 12,263,628 | 118.39 | +3.91 |
| .5 | .05 | 855.60 | 2393–3548 | 67,703 / 11,744,281 | 442.63 | +79.37 |
| .5 | .025 | 785.28 | 2394–3646 | 66,429 / 11,744,281 | 424.74 | +74.92 |

Each worst interval gives a positive error. Every interval of at least 3000 nominal proper units passes at both speeds and time steps. A single long interval can miss shorter departures from the predicted timing.

## Design

The [protocol](protocol.md) fixes the k=2 rotating Gaussian on the commuting graph, phase π/7, positive chirality and W=70. The same preparation is launched at rest and at nominal speeds .3 and .5. Axial contraction and the corresponding advective term are included at launch. Each run spans t=0…8000 at h=1 and dt=.025. A stationary receiver at cylindrical radius 10 reads the rest signal. Moving receivers sample the corresponding nominal z=vt, with no tracking. The domain extends to radius 4800 and |z|=6000 for rest and .3, |z|=7000 for .5. The undamped equations are the symmetry-reduced continuum model discretized in cylindrical coordinates.

The source audit (`audit.log`) matches [R1128](../../round1128/width/protocol.md) at rest and .3 and [R1132](../../round1132/speed/protocol.md) at .5 by specializing the axial wall and W. The only solver source change relative to [R1136](../../round1136/convergence/protocol.md) is width. These runs use the same spatial grid as the dt=.05 references. Reducing dt cannot rule out spatial dispersion, errors in preparation or detector-path dependence. Two time steps alone give no measured order of convergence.

## Scoring

Take the negative unwrapped argument of the complex second harmonic, subtract the initial phase and use the monotone rest record to map phase to elapsed age by piecewise cubic Hermite interpolation. For each pair of integer laboratory endpoints i,j in 2000…8000 with nominal duration (j−i)√(1−v²) at least 1000, compute the signed difference of inferred and nominal durations divided by nominal duration in ppm. Report the largest absolute value and a second comparison requiring duration ≥3000. Overlapping intervals are strongly correlated. A 500 ppm pass requires every primary interval to meet the threshold and the signal and retention conditions to hold.

The initial-state check (`check_launch.log`) independently sums the discrete launch energy. On each ring, the five internal phases are equally spaced, making the first and second harmonics orthogonal. The kinetic and gradient sums factor into radial and longitudinal Gaussian sums using the solver’s fourth-order derivative stencil and cylindrical axis weight πh³/4. This [calculation](energy.py) agrees within 5.1 × 10⁻¹³ relative error with the stored totals. At .5 the continuum integral is higher than the grid sum by approximately 171 ppm of the continuum value. Both time steps start from the same discrete energy and initial complex displacement and velocity. The [audit](audit.py) also checks the window scorer on synthetic signals against a vectorized all-pairs calculation.

## Control measurements

All six records passed retention and signal checks (`trajectories.csv`). The dt=.025 late E100 fractions were .60021, .60879 and .62524 at rest, .3 and .5. Every record passed all 21 current checks over 6000…8000. The minimum phase increment was positive and the maximum below π throughout. No scored amplitude fell below twice the initial amplitude. The finer-step same-lab slope residuals were +366.00 and +1325.96 ppm. Comparing at matched nominal ages (`pairs.csv`) gave −5.37 and +82.19 ppm. The two fitted statistics answer different questions from the all-interval inverse test.

Matched differences (`differences.csv`) compare signed errors over the very same intervals before taking absolute values. The maximum and RMS changes were 32.16 and 4.65 ppm at .3, and 135.97 and 12.44 ppm at .5. Subtracting the two separate maxima would understate the largest change because the maximizing interval moved. The two-step comparison tests sensitivity, and supplies no bound on remaining continuum error.

Two sampling controls (`sampling.csv`) checked sensitivity to the nominal path interpolation. At .5, restricting both endpoints to exact lattice sites retained the 785.28 ppm maximum and 16,562 failures in 2,936,676 intervals. Reconstructing the raw detector values with 16 points instead of eight shifted no signed interval error by more than .065 ppm at .5 or .006 ppm at .3. These checks concern spatial interpolation of the measured phase. The evolution still uses a spatial grid and the detector still follows the prescribed path.

## Reproduction

The launch record (`launch.log`) and monitor (`monitor.log`) document three isolated cloudml2 devices, source checks, completion and reduction. The small archives (`compact`) contain modal and energy data. Run `./replay.sh` here for the primary intervals (`intervals.csv`), both time steps and interpolation controls. The script verifies the analysis hashes (`analysis.sha256`), validates the nominal source against the references and checks remotely generated hashes for downloaded arrays. Raw binaries remain under `/dev/shm/r1140` on cloudml2 while that host persists. The [spatial and temporal refinement](../../round1150/wide/protocol.md) evaluates h=.5 separately.
