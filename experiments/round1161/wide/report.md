# R1161 · The speed-.5 wide clock still misses the interval test

**With h=2/3 and dt=.025 the maximum inverse discrepancy is +1270.36 ppm.** This exceeds the 500 ppm threshold on 46,033 of 11,744,281 overlapping intervals. The full-run change of +52.48 ppm alone conceals that failure. A temporal correction from another spatial grid predicts the exact worst endpoints and gets the magnitude within 14 ppm, with larger errors elsewhere.

## Paired measurement

Use the [R1148](../../round1148/space/report.md) k=2 W70 moving launch at v=.5, phase π/7, with only the [time step](protocol.md) halved. The [stationary reference](../pair/protocol.md) has the same spacing and time step. Both cylinders have radius 4800, with half-length 6000 at rest and 7000 in motion. The prescribed sensor at ρ=10, z=vt reads q₂. Negative unwrapped phase, adjusted to zero at launch, maps to rest age by monotone cubic interpolation. Compare its increments to Δt/γ for all integer endpoints t=2000…8000 spanning the minimum nominal duration. The lab and matched columns use slopes over the same lab range or at corresponding ages. All timing entries are ppm.

| h | dt | Lab | Matched | Whole inverse | Worst ≥1000 | Worst ≥3000 |
|---|---|---:|---:|---:|---:|---:|
| 1 | .05 | +1335.09 | +86.19 | +79.37 | 855.60 | 442.63 |
| 1 | .025 | +1325.96 | +82.19 | +74.92 | 785.28 | 424.74 |
| 2/3 | .05 | +1321.40 | +67.06 | +61.32 | 1386.67 | 488.59 |
| 2/3 | .025 | +1305.62 | +56.38 | +52.48 | 1270.36 | 456.07 |

Results (`grid.log`). The final row has 218 primary windows below −500 ppm and 45,815 above +500 ppm. All 3,216,916 windows spanning at least 3000 pass. The minimum relative amplitude in the analysis window is 1.558, every late chirality reading passes, and late E100 fraction is .62561. Late median |q₁/q₂| is .0121. Phase increments stay between .3876 and .5831 radians.

## How well does temporal error transfer?

The [secondary forecast](secondary.md) adds the observed phase change between dt=.05 and .025 at h=1 to the measured h=2/3 dt=.05 phase. It does so separately at rest and in motion before inversion. The frozen estimate (`forecast.log`) gives +1284.15 ppm at 2392–3600, the exact maximizing pair. The largest prediction residual for an individual window is 94.92 ppm at 6064–7520, just below half the 200.79 ppm change from the previous time step. Adding directly to inverse age instead gives 94.93 ppm. The RMS of the mixed finite difference in phase over 2000–8000 is .000684 rad at rest and .01321 rad in motion. The leading additive correction transfers only approximately.

Extrapolating phases in dt² at h=2/3 gives a maximum 1234.28 ppm. Adding a fourth-order spatial extrapolation gives 1382.21 ppm. These are model-dependent sensitivities. The [three-grid check](../../round1148/space/report.md) at this speed found poor alignment of interval changes, so this calculation gives no certified continuum estimate.

Run `sh replay.sh` here with NumPy and SciPy and the neighboring archives. The raw checks (`remote.log`) agree within 8.33×10⁻¹⁷ on the sensor and 2.42×10⁻¹³ on E100. The independent discrete launch calculation differs by less than 8×10⁻¹³ relative. This is the nominal detector. A motion-dependent choice of detector would be a separate experiment.
