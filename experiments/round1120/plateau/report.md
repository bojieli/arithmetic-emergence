# Does the clock rate settle when the incident field becomes constant?

**The slower transition reduced differences between clocks, but the remaining differences persisted through time 16,000.** A common rate shift of about 1,000 ppm describes all three widths to leading order. The discrepancy depends both on how the field arrived and on when the rate was measured.

## Protocol

Use the spherical [R1118 clocks](../../round1118/pulse/report.md). Change the free incident wave from a localized Gaussian to a normal cumulative distribution with midpoint 2200. Its final value at the center is ±.001. The field and its derivative are supplied only at launch. The radial vacuum solution at radius ten averages the prescribed central history over a range of ±10. With matter present the full nonlinear equations evolve. Each sign is read against its quiet twin by phase inversion. Half the difference between signs gives the odd shift. Divide changes in that shift by elapsed simulation time. The test concerns a uniform incident field after an initial transition. There is no stationary gravitating body or imposed force.

## Rate changes from 5,000 through 8,000

The vacuum prediction for this interval is 1,000 ppm to within .0001 ppm. Each row gives the mean rate change in ppm for each initial Gaussian width. The last column is the largest inter-clock difference on any interval lasting at least 1,000 within the stated range.

| Transition σ | Spacing and step | Width 60 | Width 70 | Width 80 | Spread of means | Largest difference |
|---|---|---:|---:|---:|---:|---:|
| 200 | 1, .1 | 997.83 | 999.69 | 1001.75 | 3.92 | 19.64 |
| 200 | .5, .05 | 997.74 | 999.63 | 1001.61 | 3.87 | 19.65 |
| 600 | 1, .1 | 998.88 | 998.56 | 999.30 | .74 | 8.72 |
| 600 | .5, .05 | 998.80 | 998.50 | 999.26 | .76 | 8.55 |

The largest individual departure from the incident prediction on the finer grid was 14.68 ppm for the faster transition and 7.61 ppm for the slower one. The largest even component was under .27 ppm. The neutral-only tests agreed with the analytic field within .005 ppm on both grids. The carrier amplitude remained above its initial value during scoring. The clock's localization was not separately measured here.

## Longer observation

We enlarged the radial domain and doubled the observation duration on the original grid. Indicated ages through 8,000 changed by less than 6 × 10⁻¹². From 13,000 through 16,000 the spreads of mean rates were 6.81 and 3.71 ppm, for fast and slow transitions respectively. Maximum pair differences on eligible subintervals reached 28.99 and 16.23 ppm. Over the full 5,000–16,000 span the spreads were only 3.03 and 1.93 ppm. Long averages conceal variation. The extension has one grid and cannot decide asymptotic behavior.

[Protocol](protocol.md) · Primary results (`results.log`) · [Extension](late.md) · Long results (`long.log`) · [Uniform preparation comparison](../../round1122/scale/report.md)

Run `sh replay.sh` here after generating R1118 reference files.
