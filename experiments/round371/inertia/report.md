# Changing one coupling reverses the moving-clock discrepancy

The coefficient d measures the response of long-wave speed to the scalar background relative to the resting clock response. It also sets the weak static ray angle in the [R362 comparison](../../round362/rod/report.md). A leading-order calculation for a weakly bound, uniformly translating envelope predicts a conflict. To give that particular clock the ideal rate requires d=0, whereas the reference bending needs d=2. The same obstruction extends to several positive-energy scalars with a common speed, subject to the assumptions in the [derivation](derivation.md). This is a conditional result about the reduced dynamics. It does not establish a general impossibility for an algebraic model.

## Intervention

We changed d in the gradient energy and its derivative in the microscopic force. All vacuum linear waves, initial data and arithmetic links stayed fixed. The resting frequency as a function of uniform background stayed fixed too. The moving packets began as in [R369](../../round369/motion/methods.md), with a phase gradient along W. No speed, boost or contraction was supplied. We fitted a phase slope from the moving aperture divided by the phase slope of a separately evolved resting packet. Each speed u comes from the action centroid on the same second half of the run.

For action A and binding magnitude B at rest, let x=B/(mA), γ=(1−u²)⁻¹ᐟ². The stationary-envelope calculation predicts the ratio

    y = [1/γ − 3x γ⁷ (1+(d−1)u²)⁴] / (1−3x).

The normalized excess slowdown is (1/γ−y)/u². In the small-speed limit it tends to 12dx/(1−3x). We set x from the initial R366 profile. The distinct treatments of the static scalar source and momentum carried by the moving scalar field are essential. The response formula was developed after seeing d=2 data. The [protocol](protocol.md) specified the other d tests before the sweep.

## Completed panels at radii 16 and 20

All six comparisons across two initial sizes and three launch gradients ordered the normalized discrepancy by d, with the sign reversing at negative d. The zero-response intervention improved agreement relative to d=2 in all six. For example at R=20 and launch gradient .10 the observed speed, measured ratio and speed-only prediction were

| d | Speed | Ratio | Speed prediction | Normalized excess |
|---|---:|---:|---:|---:|
| −1 | .28559 | .96390 | .95835 | −.068 |
| 0 | .26991 | .96279 | .96289 | .001 |
| 1 | .23748 | .96153 | .97139 | .175 |
| 2 | .17809 | .96386 | .98401 | .635 |
| 3 | .15247 | .97058 | .98831 | .762 |

![Timing by response](timing.svg)

The quantitative approximation has mixed performance. Across the twelve new moving cases at R=20, median absolute phase-ratio error fell from .00627 for speed alone to .00592. At R=16 it rose from .00657 to .01356. At R=20, d=2, k=.15 the formula gives .93360 versus .93392 measured, but the longitudinal width relative to the resting run was 1.066 versus .781 predicted. A single accurate phase is insufficient evidence of stationarity.

Some measurements do not represent durable clocks. At R=20, d=−1, k=.10 the packet RMS radius grew to 2.24 times the initial value. At the same launch with d=0 it reached 1.93. The R=20 k=.15 moving measurement sphere entered the damping layer for d=−1 and 0. All cases are retained. The [compactness test](../compact/protocol.md) uses larger boxes. This scan fixes initial gradient, not observed speed or final state. A comparison at matched speeds is a separate experiment.

## Does the model help predict speed itself?

An [exploratory calculation](momentum.md) used k as momentum per action. Solving the single-branch momentum equation improved median absolute speed error from .0393 to .0101 at R=16 and .0306 to .0114 at R=20 over all fifteen moving cases at each radius. It improved the d=1,2,3 groups and worsened d=0,−1 at both radii. We do not assume exact continuum momentum conservation or that all momentum resides in the moving core.

## Files

Run bash check.sh to reproduce the CPU analyses on cloudml. Clock scores (`scores.txt`) include all measured speeds, point checks, confinement, first-to-second-half speed changes, budget errors and margins. Momentum scores (`momentum.txt`) include the free and binding-based speeds. The first table in that file lists R, d, k, measured speed, free speed, predicted speed, measured ratio and free fixed-k ratio. Variational test (`variational.txt`) checks the analytic formula by unconstrained numerical minimization over two Gaussian widths. The GPU wrapper remote.sh records the original cloud allocation deadline. Reproduction of raw trajectories requires a new deadline and an available GPU. The R=28 extension is a separate finite-size test.

## R28 extension

All three gradients retained the ordering of normalized slowdown with d, the negative sign at d=−1, and a closer rate to proper time at d=0 than at d=2. For the 12 settings excluding the original d=2, the stationary correction decreased median absolute rate error from .005226 to .002215. The momentum approximation decreased median absolute speed error from .03311 to .01559 over all 15 movers, again worsening the nonpositive d groups. Some apertures at k=.15 overlap the damping zone and these diagnostics must not be counted as compact-clock confirmations.
