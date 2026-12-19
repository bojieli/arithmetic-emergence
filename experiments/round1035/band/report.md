# Computed calibration over a wider range of time scales

Add four zero-area random pulse trains with narrower features to R1031's four synthetic variations. Keep the symmetric second-order construction and the same empirical feature choices. No measured responses enter coefficient fitting. [Protocol](protocol.md). All pulse families except the added R1033 tests were previously scored with the narrower calibration.

| Waveform | Dense trajectory RMS raw → corrected | Dense mean absolute late bias raw → corrected | Irregular RMS raw → corrected | Irregular late raw → corrected |
|---|---:|---:|---:|---:|
| R1027 | 2535 → 99 | 1535 → 140 | 2545 → 141 | 1537 → 105 |
| R1028 | 2261 → 94 | 1634 → 77 | 2269 → 133 | 1637 → 97 |
| R1008 | 498 → 763 | 543 → 854 | 494 → 957 | 543 → 935 |
| R1002 | 1877 → 284 | 1215 → 488 | 1889 → 362 | 1232 → 562 |

All numbers in microtime. R1002 now passes both halving tests. The primary R1008 test fails, despite improvement over R1031's 1005 dense trajectory RMS. Table inputs (`results.log`). The irregular column uses one schedule with gaps 1–4.

For the [R1033 adversary](../../round1033/adversary/report.md) the extra nonlinear rerun gives W−P odd gaps of 1657 microtime on the unrestricted pulse and 219 on the constrained pulse using the new coefficients. These are computed as half the difference between the two signed W−P late gaps. No coefficients were changed after seeing these outcomes. Scores (`extra.log`) give raw, empirical, R1031 symmetric and current symmetric columns. Large residuals survive despite excellent performance on broad signals.

Use the R417 Python environment to run smooth.py and extra_score.py in this folder. For regeneration run generate.py for l m p, extra.py for l p and retain links to the first four compressed variation files per species in R1031.
