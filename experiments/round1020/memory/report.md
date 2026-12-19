# Scalar history alone transfers poorly

Both specifications fail to halve the even error on any held-out group. All numbers are RMS over the relevant clock profiles in millionths of a simulation time unit. The lag-1 model integrates squared changes in the scalar residual from one reading to the next. The multi-lag model adds squared residual and differences over 4, 16, 64 and 128 samples.

| Group | Uncorrected even | Lag 1 | Multi-lag |
|---|---:|---:|---:|
| Grouped validation | 852 | 5591 | 1356 |
| R1008 restored | 543 | 402 | 1635 |
| R1008 stripped | 566 | 381 | 1657 |
| R938 | 741 | 733 | 528 |
| R978 | 185 | 183 | 132 |

The multi-lag fit predicts the wrong sign for the R1008 correction. Its R938 estimates are 298, 294 and 295 for W/M/P while the measured shifts are 5, 877 and 938. Local scalar history in these aggregates misses large differences across matter type. No shape correction or sensor exterior to the center enters this calculation. Pulse energies are computed in a single history but use regularly spaced observations. Earlier aggregate scores were known.

Training (`train.log`) and test (`test.log`). Run train_lag.py then test_lag.py with the R417 environment. Models are shared across species following grouped selection. The sign reversal is a diagnostic of extrapolation in this basis, without a conclusion for general scalar history estimators.
