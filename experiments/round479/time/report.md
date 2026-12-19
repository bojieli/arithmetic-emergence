# R479 — Two original-rule clocks in free fall

**Result.** Two native dressed objects accelerate toward one another in the 25-component orig rule with no boost, external force or zero-mode pin. At initial separation 120 the moving object’s carrier slows about 1.29% relative to an isolated object. The partner’s scalar tail predicts most of this. The additional slowdown has the expected sign for motion. Its coefficient remains unresolved. The axial phase gradient provides a second test of motion and agrees with the local boosted-wave prediction to 0.4% across the three relative phases at the finer time step.

## What was supplied

The two objects start at rest from the same R466 native four-harmonic ω=.394591845 profile. Only internal oscillation supplies initial velocities. Counter shifts j=0,±1 on the right correspond to relative carrier phases 0, ±4π/5. The isolated profile gives A=1.45259 from averaging −r⟨X−1⟩ over radii 100–160. The external background estimate is ρ=1−A/D. To avoid the known quench from inserting a vacuum object in a shifted background, scale each core and its radius by the local ambient amplitude as specified in protocol.md. Superpose deviations about vacuum. This preparation builds in the first approximation to a redshifted initial clock. The rest of the motion follows freely. Unscaled pair controls test the effect of that preparation. Standalone controls include a clock in vacuum and a scaled clock in the corresponding uniform background.

The solver evolves all 25 real components on cylindrical grids, fourth-order differences, leapfrog. No field from an imposed mass or prescribed orbit enters the evolution. The boundaries are beyond the continuum light travel time to either detector. No claim about late returns or lifetime. The sensor tracks the counter-2 intensity centroid on axis and reads the phase in the first x cell at that position. Slopes of cumulative phase differences are divided by the isolated clock slope. Predict contributions by integrating −A/D(t) and [1−A/D(t)](sqrt(1−v²)−1), then fitting the same slope. Velocity comes only from measured positions. This is a leading adiabatic model of the companion, ignoring retardation, tidal changes, interpenetration and internal excitations.

## Initial separation and phase

First series, t=40…160, h=1.5 dt=.125. The aperture is fixed ±30 about the launch location. The residual is observed minus the sum of both predicted contributions. Values are fractions of the isolated ticking rate.

| D | j | observed | scalar | kinetic | residual |
|---|---|---:|---:|---:|---:|
| 80 | 0 | −.020111 | −.018875 | −.000315 | −.000921 |
| 80 | +1 | −.018472 | −.018643 | −.000239 | +.000410 |
| 80 | −1 | −.017371 | −.018643 | −.000165 | +.001437 |
| 120 | 0 | −.012230 | −.012212 | −.000048 | +.000030 |
| 120 | +1 | −.012210 | −.012211 | −.000048 | +.000049 |
| 120 | −1 | −.012196 | −.012211 | −.000047 | +.000063 |

At 80 the phase dependence alone exceeds the kinetic contribution, and one preparation fails the .001 agreement threshold. At 120 the residual straddles the kinetic scale in magnitude. Even an unscaled pair at 120 produces −.012354, showing that slowdown survives removal of the initial rescaling. The initial ±30 fixed aperture biases displacement low.

## Longer paths and the position measurement

Follow-up, t=140…320, D₀=120, h=2 dt=.125. Recenter the ±30 aperture iteratively five times on each time slice. Smooth both centroid paths by a cubic Savitzky–Golay filter over 41 samples. Compare the quadratic-fit acceleration to A/D(t)² by fitting the slope of the integrated predicted acceleration. The slightly different weights of these two fits preclude an exact coefficient comparison.

| j | displacement | measured acceleration | acceleration ratio | observed | scalar | kinetic | residual |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 5.419 | .0001150 | 1.033 | −.012937 | −.012714 | −.000306 | +.000082 |
| +1 | 5.420 | .0001150 | 1.034 | −.012969 | −.012711 | −.000306 | +.000048 |
| −1 | 5.364 | .0001123 | 1.009 | −.012914 | −.012711 | −.000299 | +.000096 |

All retained >99% of initial center phase amplitude and phase increments <.392 radians. The in-phase result changes by 1.23×10⁻⁷ in measured rate when refining h to 1.5. Halving dt from .25 to .125 at h=2 changes that rate by 2.91×10⁻⁵. The uniform-background clock deviates from the simple scale factor by −4.21×10⁻⁶ at h=2 dt=.125. The unscaled in-phase pair has residual +.000140. These are short deterministic trials, not independent statistical repetitions.

For the in-phase pair at h=2 dt=.125 the acceleration ratios are .819, .919, 1.008 and 1.028 with fixed half-widths 25,30,40,50. The 50 and recentered 30 measurements agree within .5% in acceleration. Small fixed apertures pull the measured centroid back toward the aperture center. The inferred kinetic term varies from −.000202 to −.000306 over these choices. The phase sweep and the unscaled control together imply a variation of order 10⁻⁴ in the residual. The longer trajectories thus favor an additional negative correction to the scalar-only prediction, but they cannot isolate the coefficient of v². An O((A/D)²) modeling error alone could be comparable to the residual.

## Stationary receiver versus comoving clock

At the same time step and across j, reading the field at the original launch site shifts the rate upward by .000919–.000940 compared with the tracked site. That exceeds the kinetic term by about a factor three. The two detectors sample different portions of a spatially varying phase.

A local boost predicts the axial phase derivative divided by isolated tick rate, −(1−A/D)v/sqrt(1−v²). The least-squares projection of the directly differentiated complex field phase onto this prediction has ratios 1.00116, .99673 and 1.00246 for j=0,+1,−1. RMS discrepancies are .000109, .000138 and .000125. At h=1.5 the in-phase ratio is 1.00111. The derivative and intensity centroid come from the same simulation, using phase and amplitude separately. This corroborates a boosted local carrier even though the time dilation term alone is smaller than several systematic effects.

## Replay

Run `sh go.sh` here. It runs 33 short and 15 long local CPU simulations including controls, using R473's axial kernel and the R466 native profile. Tables score.csv and longscore.csv contain all prepared runs and variants. Aperture −30 means iteratively recentered. fixed.txt is the independent phase-gradient diagnostic. For analysis without evolution run score.py, longscore.py and fixed.py with the interpreter in go.sh. These are classical smooth-limit tests with an assumed common kinetic term and supplied native clocks. They do not demonstrate spontaneous formation, universality across species or tensor gravity.
