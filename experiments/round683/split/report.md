# R683 — An open boundary for the generated neutral field

**Damp only deviations from the internal mean, and give the mean an outgoing condition.** The common R654 sponge returns a strong neutral signal into the interior. Treating the mean as a free radial wave beyond R800 removes that signal. A cheap local boundary reproduces the extended scalar calculation well on the selected Gaussian. It still leaves finite-radius errors from damping the massive modes.

## Early return test

The baseline reproduces [R680](../../round680/charge/report.md) using the R654 E14 rotating Gaussian at h=1 and dt=.0625. For the shell centered at r=120, the following errors are averaged over 680≤t<1500 relative to R680 free propagation out to R1800 with no sponge. Columns describe the inferred monopole amplitude A, the weight-integrated source S and smooth energy E. See all three radii (`early.txt`).

| Treatment at R800 | Mean ΔA | RMS ΔA | Mean ΔS | Mean ΔE |
|---|---:|---:|---:|---:|
| Common sponge | −3.1375 | 3.8435 | .001662 | .02987 |
| Split sponge, reflecting mean | +.52485 | 1.6949 | −.000129 | −.00291 |
| Split sponge, local outgoing | +.0000103 | .0000309 | −8.3×10⁻⁹ | −9.6×10⁻⁸ |
| Split sponge, scalar extension | −4.1×10⁻¹⁰ | 4.5×10⁻¹⁰ | 2.9×10⁻¹² | 6.7×10⁻¹² |

The outward phase control changes the conclusion about attainable accuracy. With phase coefficient .1 the scalar extension at R800 gives ΔA=−.04309 and ΔE=.0000234. Moving the sponge start from 400 to 600 and the boundary from 800 to 1200 reduces ΔA to −.0000151 and ΔE to 7.3×10⁻⁹. Removing direct mean damping cannot restore sources lost when massive radiation reaches the absorber.

## Implementation

[CPU solver](split.cpp) mode 1 continues the mean of r(X−1) beyond R800 on the same one-dimensional wave stencil. Mode 2 uses a centered outgoing ghost at the last point. Both leave the original nonlinear acceleration intact and damp only the transverse velocity. [CUDA equations](cuda.md) include the corresponding Cartesian correction and [notes](notes.md) give the discretization and replay instructions. The solver and tests here ran locally on CPU.

## Through t=41000

Validation (`validation.txt`) checks six complete radial trajectories. The common-sponge run reproduced R654 sharp aperture energies to within 3.4×10⁻¹¹ at matched samples. The local outgoing condition agreed with the extended mean to within 1.32×10⁻⁶ in E100 across every saved time. Comparing to the archived R684 CUDA pilot (`../../round684/outgoing/pilot.txt`) gives maximum E100 error 7.38×10⁻¹¹ across 1627 common samples through 40000. A longer scalar buffer also passed its t=5000 check. See cross-checks (`cross.txt`).

Late averages (`budget.txt`) use 10-unit sampling on [30000,40000). Radius 120 is the center of the smooth shell for E, S, Q and A. The last column instead follows R654, taking the median E100 of 21 samples spaced by 500 including both endpoints.

| Treatment | E | S | Q | A | Mean E100 | Median E100 |
|---|---:|---:|---:|---:|---:|---:|
| Common, dt=.05 | 11.45451 | 11.49455 | 11.48860 | 11.08659 | 11.34338 | 11.31762 |
| Extended, dt=.05 | 11.46185 | 11.50747 | 11.50150 | 11.80524 | 11.35139 | 11.34109 |
| Local, dt=.05 | 11.46185 | 11.50747 | 11.50150 | 11.80524 | 11.35139 | 11.34109 |
| Local, dt=.1 | 11.45935 | 11.50679 | 11.50081 | 11.80573 | 11.34863 | 11.34058 |
| Local, dt=.1 R1200 onset 600 | 11.45502 | 11.50322 | 11.49719 | 11.83666 | 11.36290 | 11.33296 |
| Local, dt=.1 R1200 onset 400 | 11.45418 | 11.50173 | 11.49574 | 11.78154 | 11.35716 | 11.30428 |

The common sponge biases A down by .71865 (6.09%) relative to the extension over this window. Its mean E100 difference is −.00801 (−.071%). The corresponding ΔA across shells 60, 120 and 180 gives inferred background displacement shifts −ΔA/(4πr) of .000485, .000477 and .000474. The actual near-center mean shift is .000508. The approximate radial independence is consistent with a slowly varying background shift. Shell comparisons (`offset.txt`) show that the effect remains after the first return.

The outgoing treatment removes the dominant neutral bias. It does not equate A with Q. The exterior source and the time dependence of the field still contribute. Increasing R at dt=.1 changes mean E100 by .0085–.0143 and the 500-cadence median by −.0363 to −.0076. This is comparable to the common-sponge energy bias. Coarse samples also respond to the breathing phase. For late stability comparisons, report a dense mean as well as the original 500-cadence median. Keep an independent larger-box control when measuring sub-percent changes. The finite-time tests alone place no bound on first loss over millions of time units.
