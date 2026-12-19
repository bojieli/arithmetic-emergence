# How far do locally prepared clocks transfer?

Both derivative-based preparations keep both clocks and their difference within 500 ppm for three times the initial test duration at 0.2 and 0.447 of the model speed. Both miss that target at 0.7 and 0.85. In every case the most diffuse packet has under 66% of its initial energy left within radius 24 by the end of the run. The timing criterion alone would overstate the evidence for a persistent material clock.

The [protocol](protocol.md) fixes the two [R1206 corrections](../../round1206/local/methods.md) and the rigid control. The first changes both rest and moving velocities using envelope curvature. The second approximates the evolving rest solution using derivatives through third order at launch and preserves the original stationary calibration. Both use the prescribed observation path. For each harmonic invert the measured rest phase to infer an age. Compare elapsed ages over every interval of at least 20 proper time units sampled every .125 laboratory units through 180. Report the largest absolute difference divided by proper duration in ppm.

| Speed fraction | Rigid | Both velocities | Local expansion | Both velocities, limiting equation | Local expansion, limiting equation |
|---|---:|---:|---:|---:|---:|
| .2 | 1326 | 141 | 126 | 141 | 126 |
| 1/√5 | 2207 | 380 | 373 | 384 | 370 |
| .7 | 2374 | 754 | 767 | 798 | 722 |
| .85 | 2462 | 1108 | 1319 | 1135 | 991 |

The first three columns use the compensated lattice with h=1/16, Ωh=.8. For the two corrected preparations the largest individual error across either harmonic at the four speeds is respectively 141, 414, 895 and 1474 ppm. Over just the final 60 units both corrected methods pass at .7. Discarding early intervals would change the conclusion. The minimum energy fraction in the moving or stationary aperture is taken over both species and both states. The stationary packet alone can spread. This minimum does not show that every moving packet loses 35%.

## Numerical checks

The [lattice code](transfer.cpp) changes the [original](source.cpp) domain to length 768, observation duration and speed. Center phases use the same local interpolation. The first 60 units at the original speed reproduce the independent R1207 scoring to .001 ppm or better. At that speed halving the step at h=1/8 changes interval errors by under .001 ppm. All lattice windows (`transfer.csv`) · [Scoring](score.py).

After observing strong grid effects at high speed, a [supplemental check](extension.md) solves the smooth equation directly with an eighth-order Laplacian, retaining the nonlinear site force. This separate model omits the evolving bond variables. We use only its phase traces, since the nearest-neighbor diagnostic energy in that program does not correspond to the higher-order operator. Halving its mesh from 1/4 to 1/8 changes all interval rates by less than .67 ppm. Extrapolating the lattice ages as (4 fine − coarse)/3 before maximization agrees with the direct smooth calculation within 11 ppm on every interval at .85 and .4 ppm at all other speeds. This estimates discretization sensitivity without certifying the continuum limit. The higher-speed failures survive the change of equation. All checks (`limit.csv`).

Run sh replay.sh here. Cached trajectories are used if present. Moving the data directory aside regenerates them. The two limiting-equation meshes have the same nominal time-step ratio as the main runs. The large signed peak can change sign when two competing extrema exchange order.
