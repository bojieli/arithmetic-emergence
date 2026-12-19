# Pooling helped under independent measurement errors

Verified all 24 raw hashes, with 864 control, clean age and prediction checks within 3.89×10⁻¹⁶. No abstentions. Each entry gives the high-noise regression median maximum individual error and passes below .01 out of 16 signed tests.

| Grid h, dt | .01 pair | Pooled quadratic | Pooled cubic | Separate intercept cubic |
|---|---|---|---|---|
| 1, .125 | .002752 / 16 | .001944 / 16 | .005423 / 11 | .005038 / 14 |
| 1, .0625 | .001716 / 16 | .001397 / 16 | .001687 / 13 | .005581 / 12 |
| .5, .0625 | .000996 / 16 | .000705 / 16 | .002971 / 16 | .004662 / 13 |

Both predictions held. Pooling improved 13, 12 and 11 signed cases against the pair. All low-noise regression cases passed, with mixed median changes. At high noise the endpoint version of the pooled quadratic passed 47/48. Snapshot columns after coverage give passes, median and wins over the pair in table order.

Section 7 asks whether the response can be predicted across disturbances. With clean ages the cubic improves the median from about .00051 to .000012. Its larger weights amplify independent measurement noise. Pooling reduces the quadratic weight norm from √26 to 3.89. The .01 pair and pooled quadratic both passed 48/48 with regression, so the gain here concerns error size. These are repeated measurements of seed 158 with shared streams across allocations. The next discriminating test is replication with fresh streams per allocation and fresh preparations, keeping both estimators fixed. The original article's twentyfold waveform result is a separate experiment.
