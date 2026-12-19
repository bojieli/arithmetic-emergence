# R537 | Relative synchronization from misaligned cell histories

**The R515 original force can align independently timed records from 20 cells on both tested starts.** With local tick .05 and additive field noise RMS 10⁻⁵, the refined fit recovered 95% of relative offsets within .00052, about 1% of a tick. Even when 19 clocks also carried unknown rate errors of order 0.1%, the 95th percentile offset error stayed below .00084 and rate error below 83 ppm. The observer uses a known interaction law, an overlap interval and an offline comparison of records. The result does not derive absolute simultaneity.

## What the observer receives

Each record contains all 625 field values per cell on that cell's own ordered ticks during local time [0,4]. There are no velocities, common timestamps, initial condition, or simultaneous neighbor snapshots in the input to the fit. Each record at local t samples hidden global time .5+t+δᵢ, with δᵢ independently uniform in [−.25,.25]. The estimator sets cell zero's offset to zero. Truth is δᵢ−δ₀. R515’s unpinned orig periodic 20-cell geometry, 48-entry force stencil and coefficients are given. The mixed start uses fresh seed 537. The wave is R515’s deterministic coherent start. Simulated histories are generated from a finer common leapfrog sequence by cubic interpolation, then sampled independently and perturbed. The local sampling instants were not rounded to the integration grid.

## Method

At trial offsets dᵢ, evaluate each local spline at t−dᵢ. In three windows centered at 1.25, 2 and 2.75, with half-width .65 and local normalized coordinate s, test the equation x''=F(x) by integrating against ψ=(1−s²)⁴. Since ψ and its derivative vanish at each boundary, the residual is

    ∫ [ψ''(t)x(t) − ψ(t)F(x(t))] dt.

The irrelevant common factor .65 is omitted in computation. Integration by parts avoids differentiating noisy observations twice. Use Gauss–Legendre quadrature. Differentiate this residual with respect to each offset using spline derivatives and the exact R515 force derivative. An independent finite-difference check agrees within 4×10⁻⁷ relatively. Solve all 19 shifts from zero by Gauss–Newton. Use 125 of 625 component equations per cell for fitting and another 125 for held-out residuals. The equations share neighboring input fields, so held-out residuals are diagnostics rather than independent experiments. No field interpolation is allowed outside the supplied histories.

Eight independent collections of offsets and noise per state give 152 relative shifts per panel. The underlying physical trajectories repeat, so quantiles are empirical errors over these clock settings. Baseline uses six updates and 16 quadrature nodes per window. Extensions allow ten updates and increase quadrature. All clean baseline Jacobians have rank 19. Median condition numbers were 19.7 mixed and 22.2 wave.

| Setting | Mixed 95th absolute error | Wave 95th absolute error |
|---|---:|---:|
| Clean, dt=.0125 | .00000855 | .00003672 |
| Clean, dt=.00625 | .00000213 | .00000919 |
| Clean, tick .1 at finer dt | .00000205 | .00000894 |
| Noise 10⁻⁵, 16 nodes | .001908 | .003182 |
| Noise 10⁻⁵, 48 nodes | .000496 | .000514 |
| Noise 10⁻⁵, 96 nodes | .000501 | .000514 |
| Noise 10⁻⁴, 16 nodes | .22052 | .23117 |
| Noise 10⁻⁴, 48 nodes | .00914 | .01177 |
| Noise 10⁻⁴, 96 nodes | .00893 | .01155 |

The 10⁻⁵ setting passes the .005 target even in the baseline. The noisier 10⁻⁴ setting fails at every resolution tested. The 16-node rule underresolves noisy splines, and both iteration cap and quadrature changed in the follow-up. The 48 and 96 node tests agree closely. With clean inputs the baseline median held-out residual fell from .00543 to 3.07×10⁻⁷ mixed, and .00330 to 5.66×10⁻⁸ wave. At 10⁻⁴ noise, a smaller held-out residual and apparently better Jacobian condition number did not guarantee accurate offsets.

## Controls and clock skew

* A raw waveform alignment baseline minimizes squared differences from cell zero over offsets −.5 to .5 in .025 increments. Its clean median offset errors were .0119 mixed and .535 wave. A translating waveform carries physical spatial phase as well as clock delay. This simple comparison is not an optimized competing estimator.
* Overstating the spatial-gradient force by 10% gives 95th errors .00224 mixed and .0231 wave on clean inputs. Unknown local rate shifts with RMS .001 ignored by the fixed-rate fit give .00510 and .01192.
* For a separate joint fit, constrain only cell zero's rate to its calibrated value, with all other rates 1+εᵢ drawn independently at RMS .001. Search local times t−dᵢ−(t−2)bᵢ with 38 unknowns. True bᵢ=εᵢ/(1+εᵢ) and dᵢ=(δᵢ−δ₀+2εᵢ)/(1+εᵢ). The 48-node Jacobian has rank 38. Clean 95th errors are .00000220 and .00000535 at the midpoint, with 1.71 and 1.33 ppm in b. At 10⁻⁵ noise they are .000483 and .000830 offsets and 29.2 and 82.3 ppm in b. The fixed-rate and joint tests differ in reference calibration and quadrature.
* Reversing each clean history negates fitted offsets to within 4×10⁻¹⁴. Constant records yield rank zero. With intercell interactions removed, freely drifting fields give residuals below 1.4×10⁻¹⁴ for both zero and arbitrary offsets. A uniform common origin shift cannot be detected by an autonomous force law. Choosing one reference fixes this gauge.

## Limits and replay

The reconstruction assumes known labels and communication of entire records to a joint solver, a shared local temporal orientation, simultaneous readings inside each cell, enough temporal overlap, a stable affine local clock model and an accurate force with a simultaneous neighbor convention. Physical units or one clock rate remain calibrated. The solver has only been tested near a coarse synchronization, offsets within half a unit, and no globally unique alignment is proved. This provides a way to infer relative timing from the rule's dynamics, not a new causal protocol for distributed record exchange.

Run setup.py from this directory with NumPy to import the original R515 stencil and background generator. setup.npz is also archived. Copy the folder to the CPU host in host and run sh run.sh with g++, NumPy and SciPy. rows.csv contains per-offset baseline data and results.txt its panels (last two diagnostic values per panel refer to its last trial). summary.txt aggregates all baseline trials. extended.txt and quad.txt give rate, negative and precision controls. No GPUs were used.
