# Conserved action travels without a persistent compact core

A charge distribution can move at the calculated speed, retain its total signed action, and lose almost everything from a fixed-size cylinder following the same center. The packet on the upper branch held .835 of its initial action after 1,600 steps on the smaller box. By step 7,232 the fraction on the main box was only .086. Both the coupled and uncoupled equations gave this result. The lower branch spread more strongly in the transverse plane, with large finite-volume effects.

![Motion, width and action](packet.svg)

## Calculation

Use the ε=1 affine law of R129 with a neutral mean and a first counter harmonic. [The reduction](action.md) is exact within the interval monitored at every site and tick. The comparison with R115 concerns different amplitudes and onsite laws. Its amplitude 70 is outside this affine interval. It cannot serve as evidence for a persistent packet under the present law.

The [original plan](protocol.md) fixed lattice pitch and timestep .2, width 9.5, amplitude .2, Bloch phase .16, direction W or X, and the upper checker or lower smooth branch. The upper group velocity is negative. The motion is on a periodic lattice with m²×2m base sites, five residues per site and axial size 2m. A complementary [larger-volume test](volume.md) and [amplitude test](amplitude.md) followed the first short records. The main horizon is 7,232 updates, or 1,446.4 physical time units.

The center is the unwrapped first circular moment of charged intensity along the launch axis. Core is the signed action inside a cylinder of radius and half-length 19 following this center, divided by total launch action. Widths are root-mean-square transverse and axial distances relative to their initial values. A confinement pass required core ≥.75 over the last quarter, final widths ≤1.6 and ≤2.6 respectively, reliable center and final-quarter speed within 10% of the launch prediction.

## Active trajectories at γ=.001 and amplitude .2

| m | Branch | Direction | Final core | Transverse width | Axial width | Predicted speed | Last-quarter speed |
|---:|---|---|---:|---:|---:|---:|---:|
| 500 | Upper | W | .085608 | 4.030 | 3.562 | −.21112 | −.21131 |
| 500 | Upper | X | .086153 | 4.035 | 3.527 | −.20949 | −.20975 |
| 500 | Lower | W | .000141 | 6.379 | 2.363 | .79906 | .79222 |
| 500 | Lower | X | .000103 | 6.380 | 2.357 | .79505 | .78817 |
| 800 | Upper | W | .091745 | 4.690 | 3.562 | −.21112 | −.21100 |
| 800 | Upper | X | .092093 | 4.705 | 3.528 | −.20949 | −.20934 |
| 800 | Lower | W | .031865 | 7.006 | 2.373 | .79906 | .79156 |
| 800 | Lower | X | .034104 | 7.004 | 2.365 | .79505 | .78752 |

Every active and free main trajectory failed confinement. At m=500 and tick 7,232 the largest absolute core difference between the two laws was .00000471 and the largest relative width difference .0000222. The coupling control at tick 1,600 passed on both mesh sizes and branches. The 320-to-500 comparison at the same time passed on the upper branch. It failed on the lower branch because the transverse widths differed by 22.96% and 23.28%. At m=800 the final lower transverse widths were about 9.8% larger than at m=500. This narrowly misses the [forecast](volume.md) of a difference above 10%. The corresponding final core values changed by factors of over 200, starting from near zero. Axial spreading was much less sensitive. At the final time, 90% of the lower W intensity lay within axial distance 24.33 on the main box and 24.29 on the larger one, even though relatively little lay within the full cylinder. The upper W values on the main box were 16.14, 39.26 and 61.74 for 50%, 90% and 99%.

For the upper launches, enlarging the box from m=500 to m=800 changed neither core by more than 2×10⁻⁸ at tick 1,600. The early width changes were below .14%, within the specified 5% limit. At tick 7,232 the transverse widths increased by 16.37% and 16.59%, while the axial widths changed by less than .017%. In both directions even the larger box fails the confinement test by a wide margin. The independent free calculation predicts the four m=800 normalized axial profiles with L¹ differences below 1.9×10⁻⁵ from the coupled records.

[The image experiment](images/report.md) explains the main lower W case. The quadratic part of the transverse frequency predicts a translation by half a period near step 7,199, proportional to m². We found 95.46% of the intensity in the opposite transverse quadrant. A distinct box and a prediction of the return time corroborated this mechanism. A moving center and a short-time return do not establish nonlinear binding.

## Motion and action

All eight m=500 records passed the 5% initial-speed test. None of their 904 eight-tick intervals per record exceeded the flag speed 1.2. The maximum absolute interval speed was .845 and the minimum circular resultant .754. The near-unit agreement of the slopes with the free prediction coexists with large radial spread. Wrapped-coordinate jumps were removed before taking differences. These interval tests do not assert a relativistic speed bound.

The global charged action is exactly conserved by Hermiticity. At γ=0 the actions paired with translations through five sites are also conserved. At nonzero coupling the latter respond to a commutator with a spatially varying neutral field. On the main grid the active peak translated drifts were 1.16×10⁻⁷ and 1.15×10⁻⁷ on the upper branch, 4.39×10⁻⁸ and 4.12×10⁻⁸ on the lower branch. Uncoupled drifts were below 1.6×10⁻¹⁴. The forecast above 10⁻⁶ at amplitude .2 failed. A translated moment is a test of redistribution in charged modes and can miss changes in higher moments. It does not measure the total momentum of the entire system.

Tripling the amplitude gave 8.9994 to 8.99993 times the peak translated drift over 1,600 steps on the small box, consistent with a leading normalized effect proportional to γ² times amplitude squared. Reversing γ exactly reversed the neutral mean and preserved the reported peak and core to recorded precision. See [action.md](action.md) for the corresponding sign symmetry.

The [late-amplitude holdout](amplitude.md) completed three of its four runs. At m=500 the .6-to-.2 drift ratios through tick 7,232 were 8.788 and 8.796 on upper W and X, and 9.000 on lower W. The upper drifts reached 1.02×10⁻⁶ and 1.01×10⁻⁶. This passes the additional forecast, without changing the failure at the primary amplitude. Their final cores were .08557 and .08612. The lower W core was .000141. The lower X run at amplitude .6 was omitted under the fixed time reserve. Of 35 completed production and control trajectories none crossed the affine guard or the interval-speed flag. The maximum sampled amplitude bound was .62917 and maximum normalized action drift was 1.51×10⁻¹⁴.

## Independent checks and scope

A small five-real-counter calculation through 32 steps agreed with ten CUDA diagnostics to within 3.7×10⁻¹³ on a mixed absolute and relative scale. A separate calculation checked the exact commutator balance at one step. The [finite free calculation](spectral.md) uses a Bloch decomposition and powers of four-step matrices. Its normalized axial intensity profile matched the main free records with L¹ errors below 10⁻¹². The coupled differences reached about 3.6×10⁻⁵.

[An infinite-volume result](dispersion.md) proves decay of every fixed-width moving W slab for square-summable free data. The same conclusion holds for a summable charged forcing in the affine law. Neither property is inferred for a general interacting solution from finite periodic data. A [separate arithmetic experiment](echo/report.md) used the finite periodic revival with phase controls to read modular products. It also succeeded on an untwisted graph after recalibrating the wait, showing that the finite-box spectrum and external controls are sufficient in that experiment.

See [replay](replay.md), full diagnostics (`results.json`) and free predictions (`predictions.json`). The distinction between an unbounded medium and a finite ring is essential to interpreting these results.
