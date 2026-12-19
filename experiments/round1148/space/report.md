# R1148 · An intermediate mesh separates two speed regimes

**At speed .3, fourth-order interpolation between the other two meshes reproduces the intermediate result to within 2.36 ppm on every interval. At .5 the largest interpolation error is 113.79 ppm.** Although the worst interval itself is predicted to within 11 ppm, the speed-.5 trajectory fails the predeclared convergence test. The time dependence of the residual matters.

## Experiment

The [protocol](protocol.md) fixes k=2, W=70, phase π/7, positive rotation, axial launch and dt=.05. Set h=2/3 so ρ=10 is exactly grid index 15. A .75 mesh would miss the sensor. Use the [R1138](../../round1138/spatial/report.md) solver with half-length 6000 at rest and .3. The .5 launch extends the half-length to 7000 as in [R1147](../../round1147/wide/protocol.md). All radii are 4800. The geometry check (`check.log`) verifies node counts, memory, offsets and all 8001 discrete scan centers against rational nearest-node rounding. Use eight-point interpolation along z=vt. Independent raw checks (`remote.log`) give detector errors below 2.62×10⁻¹⁵, E100 errors below 2.42×10⁻¹³. The [R1140 discrete launch sum](../../round1140/wide/energy.py) reproduces energies within 1.1×10⁻¹² relative.

Read negative unwrapped q₂ phase from the prescribed ray, subtract the launch value and invert through the stationary phase history. Score every pair of integer endpoints within t=2000–8000 spanning the specified nominal proper duration. A failure exceeds ±500 ppm on any eligible interval. These are overlapping deterministic tests. The middle grid is the new measurement. The other grids use [R1128](../../round1128/width/protocol.md), [R1132](../../round1132/speed/protocol.md), R1138 and R1147. Data and individual signs are in order.log (`order.log`).

| v | h | Matched slope ppm | Whole inverse ppm | Worst ≥1000 ppm | Failures | Worst ≥3000 ppm |
|---|---:|---:|---:|---:|---:|---:|
| .3 | 1 | −2.32 | +8.37 | 404.07 | 0 | 128.26 |
| .3 | 2/3 | +20.34 | +31.16 | 441.94 | 0 | 152.25 |
| .3 | .5 | +24.45 | +35.20 | 448.75 | 0 | 157.56 |
| .5 | 1 | +86.19 | +79.37 | 855.60 | 67,703 | 442.63 |
| .5 | 2/3 | +67.06 | +61.32 | 1386.67 | 60,368 | 488.59 |
| .5 | .5 | +81.99 | +73.81 | 1503.78 | 88,406 | 534.61 |

Lab slopes on the new mesh are +395.34 and +1321.40 ppm. The maximum inverse discrepancies are positive at 2175–3268 and 2391–3599, respectively. All 12,263,628 windows pass at .3. At .5, 1,362 windows fall below −500 and 59,006 above +500 out of 11,744,281. For ≥3000, the fine mesh alone has failures (435). A cutoff chosen from two meshes could miss this reversal. All three new records have monotone phase and 21/21 current hits. Late E100 fractions at rest and the two speeds are .59988, .60872 and .62569. Late minimum amplitude relative to launch is at least 1.435 in every case.

## Transfer test

The [interpolation rule](holdout.md) was fixed while the intermediate and fine simulations were running. For a spacing law proportional to hᵖ, use the coarse trace with weight ((2/3)ᵖ−.5ᵖ)/(1−.5ᵖ) and the remaining weight on the fine trace. Interpolate both phase records before inversion. The .3 forecast was computed before retrieving intermediate measurements. For .5 the fine data arrived afterwards, so this arm applies a frozen algorithm retrospectively. Require the h⁴ maximum interval error to improve on h², both endpoints and half the fine-only error.

| v | h⁴ interpolation | h² interpolation | Coarse alone | Fine alone | Decision |
|---|---:|---:|---:|---:|---|
| .3 | 2.35 | 14.69 | 118.88 | 21.98 | Pass |
| .5 | 113.79 | 139.00 | 655.32 | 147.71 | Fail |

Errors in ppm against the intermediate trace. The h⁴ estimates (`holdout.log`) recover both exact maximizing endpoint pairs, with predicted maxima +441.91 and +1397.02. At .5, the estimated ≥3000 maximum +507.58 crosses 500 while the measured +488.59 does not. The maximum residual of 113.79 ppm arises at 6308–7538. Direct interpolation of ages produces similar errors.

Let d and g denote signed changes between coarse and intermediate, and intermediate and fine. Solve ‖d‖/‖g‖=(1−(2/3)ᵖ)/((2/3)ᵖ−.5ᵖ) on the vectors of all ≥1000 interval errors. Effective orders are 3.803 and 2.968. Their direction cosines are .99893 and .45251. The latter value makes a single power law a poor description. Post-score segmentation (`segments.log`) localizes the breakdown. At .5, using only intervals within 2000–4000, 4000–6000 and 6000–8000, direction cosines drop from .979 through .819 to .332 and maximum interpolation errors rise from 21.61 through 39.36 to 113.79 ppm. At .3 the corresponding errors stay below 2.36 ppm. Time step, receiver trajectory and initial preparation are fixed. This test cannot establish a continuum threshold.

Run `sh replay.sh` here with the indicated neighboring compact records and NumPy and SciPy.
