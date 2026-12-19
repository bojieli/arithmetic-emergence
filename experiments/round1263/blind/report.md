# Does the reduced model predict how the original clocks drift?

We froze [three inputs](wave.py) and [linear forecasts](../tangent/report.md) before running either nonlinear system. The [primary score](protocol.md) compares both late age residuals after taking half the difference between opposite signs. Zero predicted residual has 100% relative error. All forecasts must stay within 20% for quantitative transfer.

| Disturbance | Linear to reduced | Linear to full | Reduced to full | Full peak rate error | Full peak age error |
|---|---:|---:|---:|---:|---:|
| Unequal positive pulses | 1.43% | 86.15% | 87.15% | 443 ppm | .06894 |
| Equal and opposite areas | 3.30% | 85.74% | 88.41% | 656 ppm | .10934 |
| Rapid alternating pulses | 1.56% | 99.17% | 99.80% | 294 ppm | .02291 |

Results at h=.5. The last two columns use both signs separately over the entire record, including pair differences. The rapid case passed both timing criteria even though its small residual was poorly predicted. The equal-area input ends at t=1018 with zero net ideal shift. In the positive run the ordinary reading still differed from ideal by .05396 at t=3072. The preparation retains memory of the disturbance.

Individual component errors and absolute RMS (`results.csv`) and timing tests (`tests.csv`) include h=1. Decisions agree on both meshes. An [independent check](../check/report.md) reproduced the forecasts' scores and timing extrema. The [weak-input diagnostic](../../round1264/weak/report.md) investigates why linear response transferred poorly.

Run sh replay.sh for saved trajectories or sh replay.sh full to regenerate nonlinear data after verifying the frozen forecasts.
