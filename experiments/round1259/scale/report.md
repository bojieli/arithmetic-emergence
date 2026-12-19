# Does the best delay depend on the clock?

Changing both integrated squared amplitudes by the same factor changed the response even at fixed masses. Each preparation starts from a new equilibrium of the feedback reduction. The 25-label dynamics evolve those same data without enforcing an equilibrium. The [protocol](protocol.md) uses separate matched rest records, both incident signs, and the forward phase detector.

| Scale | Delay | Worst rate error in ppm | Maximum age error | Late ordinary RMS, odd part |
|---|---:|---:|---:|---:|
| .8 | 0 | 387.13 | .12608 | .05678 |
| .8 | 360 | 176.20 | .03940 | .01531 |
| .8 | 510 | 192.14 | .01861 | .00739 |
| .8 | 720 | 308.32 | .05890 | .02934 |
| 1.2 | 0 | 2273.56 | .25864 | .05591 |
| 1.2 | 266 | 451.28 | .02155 | .00815 |
| 1.2 | 360 | 766.61 | .09466 | .03742 |
| 1.2 | 720 | 1120.98 | .14550 | .05042 |

These full-model results at h=.5 cover 0–3072 and both individual readings and their difference. All full-model pass decisions at 500 ppm and .05 agree at h=1. The RMS column uses only the ordinary reading from 1200 onward, taking half the difference between opposite signs before averaging squared errors.

The [linear calculation](../../round1257/predict/report.md) selected 510 and 266 on the RMS criterion. Its predictions of .00235 and .00207 compare with .00235 and .00215 in the reduced run at h=.5. The full model leaves larger residuals. At .8 the longer delay improves age and RMS while increasing the worst rate error. Each selected delay passes both tests for its own profile. A common input requires a [separate comparison](../../round1260/shared/report.md).

Run `sh replay.sh` to rescore the records (`scores.csv`) or `sh replay.sh full` to regenerate them on the original toolchain. The delay argument parser was extended after the initial controls to accept the predictions.
