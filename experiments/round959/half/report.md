# P−M differential rates survive an independent half step

All R36, R28 and R42 time-step comparisons pass the predeclared .5 ppm tolerance. In the uniform paired runs at distance 240, changing dt=.02 to .01 at fixed spatial grid moves the R36 P−M differential by at most .0323 ppm. Each step uses its own two isolated calibration histories. Scores (`latest.log`)

| Source | Post-return change | Late change | Remaining post-return residual | Remaining late residual |
|---|---:|---:|---:|---:|
| M | +.03183 | +.00800 | −1.04597 | +.67217 |
| P | +.03227 | +.00789 | −.03393 | −1.20640 |

Rates in ppm. The residual here holds the R955 one-way prediction and dipole term fixed. The late period is 900–1072. Individual terminal age changes are 30.60 to 37.19 microtime at R36. This isolates the time discretization of the paired calculation. It does not control spatial error, the one-way model, or the arithmetic-medium clock anomalies.
