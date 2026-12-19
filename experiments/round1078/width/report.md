# R1078 · W's width sensitivity survives timestep refinement

**The width-60 trip misses the 1% path test, while width 200 passes.** Both retain their verdict when the timestep is halved with the spatial mesh held fixed. The largest change of corrected relative error is .00143 percentage point, comfortably below the [registered .1 threshold](protocol.md).

| Width | dt | Corrected mean | Unit prediction | Unit error | Two-coefficient error | Corrected late slope |
|---:|---:|---:|---:|---:|---:|---:|
| 60 | .02 | 11796.365 | 11515.188 | +2.441790% | +2.289102% | +.153235 |
| 60 | .01 | 11796.174 | 11515.147 | +2.440495% | +2.287810% | +.153315 |
| 200 | .02 | 9183.148 | 9215.731 | −.353558% | −.502480% | −.008458 |
| 200 | .01 | 9183.003 | 9215.717 | −.354981% | −.503901% | −.008404 |

All gains are microtime averaged over 880–960 with the R36 projection plus .046H. Slopes are microtime per time unit. The coefficients of the alternative R1065 prediction are held at their original values. Both fine runs use the same dt=.01 isolated W trace through time 980. No coarse isolated trajectory is subtracted from a fine driven one.

At width 60 the refined reading shifts by −.130 through 450 and −.062 thereafter. At 200 the shifts are −.097 and −.048. The measured peak speed changes by less than 1.1×10⁻⁷ in both runs. The kinetic integral increases by .291 and .234, mostly offsetting changes of −.332 and −.248 in the scalar term. Changing derivative spans from 45 to 21 or 65 and using apertures 28 and 42 preserves the two opposite verdicts. Even at the finer timestep W60 needs c≥.056819 and W200 needs c≤.052690 for 1% agreement with the unit prediction. Thus no single coefficient works for both. This conclusion is conditional on the R36 measurement and common response model.

See [scores and replay instructions](../../round1079/scan/README.md), full sensitivity table (`../../round1079/scan/sensitivity.log`) and [complete width scan](../../round1079/scan/report.md). The recovered width-200 inputs are in d200 (`d200`), and the narrow pulse and shared isolation are in d60 (`d60`).
