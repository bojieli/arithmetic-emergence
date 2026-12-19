# Acceleration by a wave of the same field

A moving transition in the common field drives both clock phases with no further forcing after the initial data. At one-sixteenth amplitude the largest interval error across three transitions is **106.2 ppm** at spacing 1/8. At the original amplitude it reaches **22,062 ppm**. A single traveling background permits an exact explanation at linear order in the clock fields.

## Preparation and prediction

Use the five-label [compensated lattice](../../manuscripts/06-exchange.md), the mixed width-12 Gaussian of [R1211](../../round1211/together/report.md), and the [frozen initial conditions](protocol.md). The common field ρ has value one at the clock. A smooth step of spatial length 64 approaches from the left at c=√.95. Behind it the field is r=.8, .95 or 1.25. A second step 384 units farther left restores unity and stays away from the clock throughout. All fields and bonds evolve under the same Hamiltonian. We initialize the common velocity with the derivative of a continuum traveling wave, so finite lattice dispersion can distort it.

Write u=t−x/c, v=t+x/c. On the aligned solution X_j=ρ(u) the internal differences vanish. In the smooth continuum linearization, an internal eigenmode of squared mass m² obeys

    4 q_uv + m² ρ(u)² q = 0.

Define U by U′=ρ² and U=u ahead of the wave. This reduces the equation exactly to 4 q_Uv + m² q = 0. Thus a free solution Q evaluated at T=(U+v)/2 and X=c(v−U)/2 supplies the disturbed solution. On the predicted center X=0, T=v, dx/dt=c(ρ²−1)/(ρ²+1), and dT=ρ√(1−(dx/dt)²/c²)dt. This statement holds for any internal eigenvalue. It assumes matching initial data. The Gaussian overlaps the initial front only through its small tail. [Independent comparison](../../round1220/null/protocol.md).

The coordinate change also makes the two-dimensional metric ρ² du dv flat. This is a one-directional wave in one spatial dimension. Its exact timing relation by itself gives no evidence for spacetime curvature or a mechanism selecting c.

## Full nonlinear run

Read each internal phase at the predicted path and invert its unforced rest calibration. The initial clock amplitude is .009208151015845567 times the listed scale. All errors refer to the largest absolute rate discrepancies in ppm over the entire 256 units, quarter-unit sampling and at least 32 predicted elapsed units per interval. The velocity is fitted to the center of energy after subtracting the common kinetic and spatial energy, between 184 and 256. The detector uses the predicted path throughout.

| r | Scale | Predicted final v/c | Measured v/c | First | Second | Pair |
|---|---:|---:|---:|---:|---:|---:|
| .8 | 1/16 | −.21951 | −.22118 | 106.2 | 84.3 | 29.6 |
| .95 | 1/16 | −.05125 | −.05166 | 21.8 | 18.4 | 6.2 |
| 1.25 | 1/16 | .21951 | .22152 | 92.0 | 76.6 | 23.3 |
| .8 | 1 | −.21951 | −.22956 | 22029 | 21818 | 801 |
| .95 | 1 | −.05125 | −.05348 | 4975 | 5053 | 156 |
| 1.25 | 1 | .21951 | .22786 | 22062 | 21902 | 579 |

At r=1.25 and scale 1/16, over the final 72 laboratory units the formula gives 87.80488 elapsed units. The phases give 87.81014 and 87.81039. Values above 72 include the increased frequency in the new background. The spatial motion alone would slow the clock.

## Full-amplitude discrepancy

Even the resting clock changes its local mean field by up to .0691 at full amplitude. In an [exploratory comparison](measured.md) we used the measured field magnitudes to match integrated time on the moving path to integrated time in the stationary record. This uses both measured backgrounds and no fitted parameters. It cannot serve as an independent prediction from the incoming pulse alone.

Using the root mean square field, the largest individual errors fall to 1071, 201 and 757 ppm respectively. Only the .95 case passes all 500 ppm checks. The mere agreement of the two phases can hide a shared bias. Adjusted results (`measured.csv`).

## Reproduction

Run sh replay.sh with cached records or move data aside to regenerate. Primary measurements (`scores.csv`) · Audit (`audit.log`) · [Dynamics](wave.cpp). A tolerance of 10⁻¹⁰ includes exactly 32-unit windows missed by floating-point differences. This altered five counts relative to initial scoring (`initial.csv`) and no peaks. Spatial refinement shifted peak magnitudes by less than 4.47 ppm. Halving the coarse time step at full amplitude shifted them by less than .31 ppm. Relative total energy drift stayed below 6.22×10⁻⁸.
