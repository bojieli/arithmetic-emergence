# R1141 · Halving the spatial grid changes the speed-.5 clock by 11.39 ppm at most

**The maximum inverse error rises from +35.58 to +46.71 ppm.** All 11,744,281 intervals spanning at least 1000 nominal proper units still pass the 150 ppm test. The free-carrier estimate gets the direction and much of the size of the shift right. Including the full free Gaussian spectrum does not improve the largest forecast discrepancy.

## What changed

The [protocol](protocol.md) repeats the light k=1 axial W=70 launch at v=.5 with h=.5 and the same dt=.05. Both this launch and a new stationary reference use radius 4800 and axial half-length 7000. [R1126](../../round1126/axial/report.md) used the same moving cylinder and a rest calibration with axial half-length 6000. Changing the earlier stationary wall from 5600 to 6000 changed any timing interval by less than 4×10⁻⁸ ppm. All of the geometries exceed the continuum return distance. The narrower wall control is a sensitivity check, with no theorem for discrete boundary signals. The detector follows ρ=10, z=.5t and now falls exactly on a grid node at every integer tick.

| Error, ppm | h=1 | Carrier forecast h=.5 | Measured h=.5 (`score.log`) |
|---|---:|---:|---:|
| Lab slope | +163.932 | +169.777 | +171.301 |
| Matched slope | +7.029 | +12.873 | +14.395 |
| Whole inverse | +4.934 | — | +11.997 |
| Worst ≥1000 | +35.579 | +41.405 | +46.709 |
| Worst ≥3000 | +14.391 | +20.286 | +23.098 |

Fit slopes over t=2000–8000 using the same lab times or corresponding rest ages t/γ. Inverse maps unwrapped moving phase to equivalent stationary time, then compares its increments against Δt/γ. The worst pair moves from 5845–7379 to 5845–7424. The largest change in a single interval is 11.390 ppm. The maximum absolute difference in two calibrated ages at the same lab sample is .05044.

## Predictions and controls

The carrier forecast (`forecast.log`) applies the change in the free difference-equation frequency at k=γmv to the previous interacting moving phase, retaining the earlier reference. It predicts +5.726 ppm change in fractional carrier rate and +5.844 ppm on the matched fit using the actual reference. The measured fitted change is +7.366 ppm. The matched and maximum discrepancies are within their 2 and 10 ppm tolerances. The largest residual across all individual windows is 5.489 ppm. The [full free Gaussian](secondary.md) instead leaves 5.533 ppm. It gets the moving phase change to .00236 rad RMS on a signal of .01335 rad RMS but misses most of the smaller stationary change. The full model therefore does not account for all the nonlinear grid sensitivity.

The moving E100 fraction is .82340, the minimum late relative amplitude is 1.295 and all 21 late current readings pass. The stationary phase slope shifts +.021 ppm and the moving slope +7.388 ppm. The R1115 scalar prediction has 1.06% early RMS discrepancy. At fitted intensity speed .500669, updating the path as well as the velocity changes the lab comparison to +169.96 ppm. Centered velocity smoothing over 201, 501 and 1001 samples gives inverse maxima 24.60, 30.02 and 52.03 ppm. This uses tracked offline data.

Assuming fourth-order spatial convergence, pointwise extrapolation gives a maximum 47.45 ppm. A two-grid result alone cannot validate that assumption. [R1159](../../round1159/fast/protocol.md) tests an intermediate mesh.

Run `sh replay.sh` in this directory. The raw audit (`remote.log`) recovers both nominal streams exactly and E100 within 1.96×10⁻¹³. A second phase and interval search agrees within 1.6×10⁻⁸ ppm. This test assumes a calibrated trajectory, a common homogeneous law and the selected preparation.
