# R1168 · Halving the time step for the light clock

**Every nominal interval passes at both speeds.** At h=2/3 and dt=.025, the largest calibrated errors are 19.15 ppm at .3 and 33.35 ppm at .5. The corresponding speed-.5 [wide k=2 experiment](../../round1161/wide/report.md) misses by 1270.36 ppm. A separate shared-path analysis is required to compare different choices of receiver.

## Nominal clock

Repeat the [R1159](../../round1159/space/report.md) k=1 W70 positive-chirality axial Gaussian with half the time step. Same h, radius, longitudinal limits and detector at ρ=10 and z=vt. The [speed-.5 protocol](protocol.md) and [speed-.3 extension](../three/protocol.md) share a new stationary history. Compare negative unwrapped phase to the stationary clock by monotone cubic inversion at all integer endpoints within t=2000–8000. Lab slopes compare identical laboratory ranges accounting for nominal dilation. Matched uses the stationary phase evaluated at t/γ. All rate entries are ppm.

| Speed | Step | Lab | Matched | Whole inverse | Worst ≥1000 | Worst ≥3000 |
|---|---|---:|---:|---:|---:|---:|
| .3 | .05 | +38.357 | +3.520 | +3.901 | −17.626 | +8.029 |
| .3 | .025 | +35.911 | +.987 | +1.245 | −19.150 | −5.608 |
| .5 | .05 | +170.234 | +13.329 | +10.978 | +45.074 | +21.832 |
| .5 | .025 | +160.555 | +3.642 | +1.529 | +33.354 | +11.943 |

Speed-.3 results (`../three/results.log`) and speed-.5 results (`results.log`). The moving arms retain .82977 and .82339 of launch energy within radius 100 at late times. All arms pass every late current hit. Minimum relative phase amplitude exceeds 1.29. The signed maximum at .3 grows slightly with time refinement. Nominal timing agreement is specific to these receivers and preparations.

## Predictive checks

At speed .3, add the measured R1123 to R1135 time-step change at h=1 to R1159 phases at h=2/3. Forecast (`../three/forecast.log`) −19.15665 ppm and measured −19.15019 ppm have identical maximizing endpoints 6400–7449. The largest interval prediction error is .007325 ppm, versus 3.464 ppm for R1159 unchanged and .541 ppm for R1135 unchanged. The separately registered h⁴ spatial interpolation using [R1155](../../round1155/joint/protocol.md) gives a maximum interval prediction error .00025444 ppm versus .09140 for carrying the fine mesh. Its fine inputs arrived after reading the intermediate result, so it is a retrospective check using the frozen formula. This agrees with the .00025487 ppm result at dt=.05.

At speed .5 the [free-spectrum calculation](secondary.md) applies the dt change separately to each first-harmonic phase using the R1116 solver with four-sample repeat for interpolation. Increasing the axial quadrature from 760 to 900 nodes changes the correction by less than 5×10⁻¹³ rad. The forecast (`forecast.log`) +34.392 and observed +33.354 have identical maximizing endpoints 5845–7424. The maximum error across all 11,744,281 intervals is 4.521 ppm, below half the 12.390 ppm error of unchanged R1159. The forecast misses the matched slope by 1.022 ppm. Two-step pointwise temporal extrapolation gives 29.45 ppm maximum, conditional on approximately quadratic error at this spacing.

## Reproduction

Run `sh replay.sh` in this directory and in [three](../three). The first raw audit (`remote.log`) and second audit (`../three/remote.log`) agree within 1.06×10⁻¹⁵ on the ten detector channels and 1.20×10⁻¹³ on E100. The forecasts and records have separate hashes. The original sensor banks are retained for independent tests. These runs assume a homogeneous law, selected five-field sector, fixed spatial symmetry, stationary calibration and known nominal velocity.
