# Causal age correction on a pulse with nonzero integrated shift

[Protocol](protocol.md). The nominal point age is t + ∫ b dt where b is the free incident scalar. Using the R1022 phase-matched mean and five shape differences, integrate current features and changes over eight past phase-age lags against raw phase age A. Subtract a linear combination from A. Fit the integrated error at every prefix using known training timestamps. Grouped validation chose separate coefficients for each clock, ridge 10⁻⁶, no quadratic terms, RMS 562 versus 3958 microtime uncorrected. In use the predictor receives a matching independent isolated calibration, clock identity and center history. Timestamp labels enter the score only. Prefix consistency at half length and positive increments passed.

## Primary result and calibration correction

The new radial pulse has nominal age gain ±.5539625. The original test (`results.log`) missed the dense trajectory threshold, 8373 to 5089 microtime. P positive alone had a final raw error .912 at t=2184 as its phase advanced beyond the independent table. The degree-15 interpolation extrapolated off the edge. The late window 2096–2176 had no such spike. A diagnostic earlier window (`results_mid.log`) also showed residual profile dependence.

I extended the isolated histories by 16 samples using exactly the same simulation, checking exact equality of all original isolated entries. The repeat (`extended.log`) uses the original coefficients and all exposure samples. This repair followed inspection of the failure. R1028 freezes the extension before a different pulse.

| Test and sampling | RMS trajectory raw → corrected | Mean absolute late bias raw → corrected |
|---|---:|---:|
| Positive-area pulse, dense | 2535 → 266 | 1535 → 188 |
| Positive-area pulse, random | 2545 → 419 | 1537 → 290 |
| R1008 restored, dense | 498 → 247 | 543 → 322 |
| R1008 restored, random | 494 → 287 | 543 → 337 |
| R938 plane, dense | 2217 → 199 | 853 → 295 |
| R938 plane, random | 2256 → 269 | 837 → 317 |

All entries in microtime. Only the new pulse used the extended calibration. Random uses one shared schedule. R1008 still misses the late threshold on both schedules. R938 shares a nominal waveform with spherical training data. This is a calibrated stationary clock test against an assumed scalar time law. It cannot establish that the law follows from the microscopic dynamics or applies to moving matter.

From this folder use the R417 relational Python environment to run fitrate.py, scoreage.py and extended.py. The original checksum covers scoreage.py. To regenerate exposures and calibration tails run simulate.py and extend.py each with l, m and p in turn.
