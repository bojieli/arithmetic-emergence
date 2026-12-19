# One zero-area pulse separates W and P on two initial states

Both first-order gaps exceed 100 microtime. **The full-strength 5% test fails for R941.** Four other readouts pass at both steps. [Protocol](protocol.md) and nonlinear results (`results.log`).

Minimize sensitivity to preparation by maximizing the smaller W−P odd gap over the two preparations, with R999's peak and waveform basis. The 31 constraints are one integral and five derivative nulls for each of W, M and P under both preparations. Matched isolated calibration is used separately. Only W and P are evolved in the nonlinear comparison. The objective is bounded numerically between 357.192 and 357.465 microtime by the conservative Bernstein and relaxed sampled peak constraints. The normalized system condition number is 53,147. Maximum predicted feature leakage is 2.7e−10 microtime per coefficient. The result is grid-specific and precise cancellations can be fragile. Design (`design.txt`) and cross-check against earlier forward responses (`verify.log`).

| Initial mean | dt | Forecast | Raw | R941 | Ridge | LS | Minimax |
|---|---:|---:|---:|---:|---:|---:|---:|
| Removed | .0625 | 381.46 | 381.73 | 356.21 | 381.65 | 381.36 | 381.45 |
| Restored | .0625 | 357.19 | 357.44 | 335.28 | 357.26 | 356.96 | 357.06 |
| Removed | .04 | 381.46 | 378.98 | 317.36 | 372.41 | 368.59 | 371.09 |
| Restored | .04 | 357.19 | 348.58 | 319.85 | 350.30 | 350.39 | 350.50 |

The odd signal uses half the difference between opposite exposures. On the restored state at dt=.0625 raw single exposures give +378 and −337. R941 gives −12566 and −13236 due to its large even error. At half amplitude the R941 odd errors decrease from 6.62% and 6.13% to 2.02% and 1.62%. Even errors scale by about four. Secondary scores (`half.log`) support higher-order contamination. The .04 step also changes the model being nulled. This shows a limitation of five constant corrections on both preparations. It leaves open a different detector or a point-particle limit.

Run sh round1008/joint/replay.sh from the project root. The archived manifest checks the original validation code under validate_original.py. The current validation reads the same six forward products per clock stored by R1002 before the large temporary arrays were removed. For full regeneration run bash check.sh then bash secondary.sh from this directory with R1002 kernels and compact forward products present.
