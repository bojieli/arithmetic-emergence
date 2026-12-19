# R1172 · Interpolating between speeds for the light clock

**The speed-.4 inverse clock stays within 30 ppm on both meshes.** The forecast using adjacent speeds .3 and .5 identifies the exact worst interval on both grids, with maximum individual prediction error under 1.25 ppm over its declared range. The [medium](protocol.md) and [fine](../fine/protocol.md) arms use separate stationary calibrations.

## Experiment

Use the positive k=1 W70 rigid axial launch at v=.4, h=2/3 and .5, dt=.05, T=8000. Keep the prescribed carrier rate γm and wave number γvm, axial width W/γ and envelope advection. The moving half-length is 7000. References at rest are [R1159](../../round1159/space/report.md) at half-length 6000 and [R1141](../../round1141/space/report.md) at 7000. All use radius 4800 with ρ=10 sensors. The nearest continuum boundary return from the central region lies outside the sampled horizon under the known propagation speed. Both records preserve the same spatial channels as the [heavy counterpart](../../round1171/holdout/protocol.md).

On the nominal path z=.4t invert moving phase through the measured stationary phase. Test every integer endpoint pair in 2000–8000 with nominal proper duration ≥1000 or ≥3000. Compare slopes using the same lab times or corresponding nominal ages. Medium results (`results.log`) and fine results (`../fine/results.log`) in ppm.

| h | Lab | Matched | Whole inverse | Worst ≥1000 | Worst ≥3000 |
|---|---:|---:|---:|---:|---:|
| 2/3 | +111.013 | +6.185 | +7.238 | +29.509 | +13.948 |
| .5 | +111.241 | +6.412 | +7.480 | +29.855 | +14.237 |

All 12,051,595 primary intervals meet the 100 ppm criterion on both grids. The worst intervals are 5523–7015 for the shorter minimum and 3904–7192 for the longer minimum. Late E100 fractions are .82728 and .82726, with 21/21 chirality hits and minimum phase amplitude relative to launch above 1.389. Changing the reference age range strongly affects the fitted slope.

## Held-out speed

For each mesh, put the two moving phases and stationary phase on the same proper-age axis. Apply a forward and backward fourth-order Butterworth below angular frequency .3 to suppress the fast component. Subtract the free lattice carrier shift times the proper age and m from the moving-minus-rest phase, divide by v², interpolate linearly in v² between the two prior speeds, and reconstruct the predicted phase at .4. Use the original unfiltered stationary phase for the final inverse. Restrict this comparison to 2000–7500 because the .5 arm has less proper time available. This offline calculation uses known time and supplied velocity.

| h | Predicted / measured matched slope | Predicted / measured worst | Largest individual miss |
|---|---:|---:|---:|
| 2/3 | 7.922 / 7.979 | 29.658 / 29.509 | 1.229 |
| .5 | 8.169 / 8.220 | 30.077 / 29.855 | 1.249 |

The first (`forecast.log`) and second (`../fine/forecast.log`) forecasts pass the 5 ppm matched and 20 ppm individual error criteria. Both predict 5523–7015. The method relies on previously observed responses at neighboring velocities. It does not derive the clock law or establish transfer to a different clock family. The nominal ray and a controller steering both clocks are separate tests.

## Verification

Independent raw interpolation errors are below 2.84×10⁻¹⁵ and E100 errors below 1.46×10⁻¹³ in the medium (`remote.log`) and fine (`../fine/remote.log`) archives. Run `sh replay.sh` in each folder using NumPy and SciPy with the neighboring compact records. The raw banks were preserved for separate detector comparisons.
