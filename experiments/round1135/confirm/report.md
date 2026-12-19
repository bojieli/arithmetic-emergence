# R1135 · A third step tests the timing prediction

**The finer evolution confirms both predicted critical intervals.** At v=.3 and dt=.025, the maximum inverse-age discrepancy is 19.258 ppm for the rigid axial launch and 1.009 ppm for the tilted launch. The two corresponding predictions were 19.245 and 1.029 ppm. On all 12,263,628 eligible intervals the largest prediction errors are .152 and .134 ppm.

## Held-out check

Use the [R1125 setup](../../round1125/tilt/report.md) at fixed h=1 in an isolated radius-4800, half-length-6000 cylinder. Follow the prescribed positive-chirality detector ρ=10, z=.3t in the five-field sector. [Protocol](protocol.md) specifies the extrapolation before launch. For an observable with leading step error proportional to dt², predict the new trace from (5 fine−coarse)/4 where fine uses .05 and coarse .1. Apply this to unwrapped phases before inversion and separately to whole rest-calibrated age traces. Both predictions use earlier runs only. Forecasts (`forecast.log`) were saved before reading the new trajectories.

| Preparation | Matched ppm, forecast / measured | Worst ≥1000 ppm, forecast / measured | Endpoints, both | Worst ≥3000 measured |
|---|---:|---:|---:|---:|
| Axial | +.70724 / +.70795 | −19.245 / −19.258 | 6440–7490 | −5.799 |
| Tilted | +.49593 / +.49646 | +1.029 / +1.009 | 4872–5936 | +.663 |

Matched compares moving slope with rest phase evaluated at t/γ. Maximum predictions in the table extrapolate age, keeping all integer endpoints within 2000–8000 spanning at least the indicated nominal proper duration. Extrapolating phases first gives −19.239 and +1.034 ppm. Both approaches pass the .3 ppm matched and 1 ppm interval thresholds. Lab slopes comparing the same laboratory range instead give +35.631 and +35.419 ppm. Whole inverse changes give +.970 and +.544 ppm. These single-number summaries understate how differently the clocks behave across subintervals.

## What converges

The maximum change in individual inverse increments between successive time steps drops from 13.916 to 3.461 ppm for axial and 12.412 to 3.107 for tilted, ratios 4.02 and 3.99. Repeating (4 fine−coarse)/3 with the new pair gives maximum extrapolated inverse errors 19.784 and .634 ppm compared with 19.767 and .705 before. Thus the axial residual survives this refinement while the tilted preparation remains much closer to its reference. Maximum differences between the two extrapolated curves' interval errors are .203 and .179 ppm. No spatial error bound follows.

At the new step measured (`latest.log`) single-record 1.5m–2.5m proper-rate RMS is 685.26 ppm at rest, .000125 ppm for axial and 692.53 ppm for tilted. Matched beat discrepancies are 682.85 and 10.63 ppm. Predicting those discrepancies from log magnitude as in R1125 leaves RMS errors 13.26 and .21 ppm. Early equal-age mean-field RMS over 0–400 is .0001260 versus .0000000244. All three records pass 21 of 21 late currents. Late E100 fractions are .82486 rest, .82983 axial and .82972 tilted. Both moving late amplitudes remain above 1.82 times launch.

## Execution and audit

The first attempt to launch the rest arm stopped at an existing-file guard because the tilted-history input already occupied the name rest.bin. Revised plan (`plan`) uses static for the output, with identical parameters. The earlier plan is preserved (`old.plan`). No input was overwritten. Compact rest is `compact/static.npz`. Verification (`remote.log`) checks independent sensor interpolation within 5.61×10⁻¹⁶ and E100 within 7.11×10⁻¹⁴. Run `sh replay.sh` with NumPy and SciPy here. The two-step formula works at this width and speed at fixed spacing. The clocks, ray, calibration and equations remain supplied.
