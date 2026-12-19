# The two rhythms disagree long after the surrounding field recovers

The [R1251 stationary clock](../../round1251/stationary/report.md) passes every 32-unit-or-longer interval through 768. With identical initial data and extended observation through 3072, both signs of the 2% disturbance fail the rate test. More than 70% of the internal energy stays inside radius 24 on both normalizations. This is a coherent residual in the reduced feedback system.

## Full nonlinear response of the reduced equations

At h=.25 and dt=.0625, the first rate violation ends at 1181.5 for the negative pulse and 1207.5 for the positive one. The prescribed background has already returned to unity at 464. Each projected age is calibrated against its own undriven record. These are absolute maxima in ppm using the forward readout.

| Pulse | Ordinary | Central | Difference | Final age errors |
|---|---:|---:|---:|---|
| +.02 | 574.79 | 282.42 | 594.31 | +.09934, +.06700 |
| −.02 | 534.83 | 303.12 | 554.81 | +.01826, +.02826 |

The second sign meets the final age tolerance despite an ordinary age discrepancy exceeding .10 at an earlier time. The age criterion in the primary short-window study is an endpoint test. It does not bound the entire age trajectory. Raw phase also fails for both signs. Halving h from .5 to .25 changes these six peak magnitudes by less than 2 ppm.

## Prediction of the response that changes sign

Take half the difference of the ± records after subtracting each prediction. The first variation (`../../round1250/susceptibility/lateforecast.csv`) predicted a peak of +551.14 ppm for the ordinary rate and −574.32 ppm for central minus ordinary on 32-unit intervals after 480 at h=.25. The nonlinear calculation gives +550.40 and −574.28. The pair peak occurs on [1496,1528] as predicted. This statistic removes the part shared by both signs. It cannot predict individual end ages by itself. A coarser tangent calculation had a numerical tail defect discussed in [R1250](../../round1250/susceptibility/report.md). Our nonlinear evolution uses no tail quotient.

## Checks

[Scoring](score.py) checks every eligible interval up to 137 half-steps. The sample spacing in predicted time lies in [.49,.51]. Any longer span can be split after 66 samples into two eligible intervals. Its signed discrepancy per unit time is a weighted mean of the shorter ones. No gap under 60 samples is eligible. A separate exhaustive check (`audit.log`) over every pair after 480 found the same fine-grid peaks, and the early clock channels match R1251 in the enlarged box. The conservative equations use the R1249 Coulomb continuation outside the tabulated radius.

[Protocol](protocol.md) · Scores (`scores.csv`) · [Replay](replay.sh) · [Delayed-pulse control](../../round1254/echo/protocol.md)
