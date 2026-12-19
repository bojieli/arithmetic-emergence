# Accuracy of the clock forecast over different intervals

The small 1.247 μtime error applies to a mean of 81 return-leg readings per case, measured relative to the midpoint. It does not apply to individual readings. With identical detector and coefficient, the error is 2.973 μtime over the individual late return-leg readings and 4.338 over all return-leg readings. The largest individual discrepancy on that leg is 23.63. Thus the proposed 2 μtime criterion transfers to neither finer comparison.

All errors below are RMS of predicted minus measured, in millionths of a simulation time unit. The 12 cases are three profiles at four drive widths. The second increment uses the measured midpoint as the common origin for comparing the predicted and observed change. The absolute-age columns retain any earlier bias.

| Quantity | Projected phase | Amplitude correction alone | Combined clock |
|---|---:|---:|---:|
| Absolute age at t=450 | 4.988 | .026 | 4.998 |
| Absolute age averaged over 880–960 | 8.096 | 2.515 | 5.654 |
| Absolute age at each t=200–960 | 6.977 | 1.993 | 5.600 |
| Return gain averaged over 880–960 | 3.587 | 2.527 | 1.247 |
| Return gain at each t=880–960 | 4.553 | 2.556 | 2.973 |
| Return gain at each t=450–960 | 5.085 | 2.444 | 4.338 |

A constant prediction of zero second excess misses the late mean by 97.005 μtime. Assigning each profile its measured width-120 excess misses by 40.983. The forecast thus captures substantial variation across widths. It also has systematic error. The predicted midpoint is high in every case. Errors on the first and second increments have opposite signs only in W. M and P accumulate same-sign mean errors. The fall from 5.654 to 1.247 mainly reflects subtracting a shared earlier bias, plus cancellation between phase and amplitude prediction errors and averaging over late times. Single-step errors are 4.197 raw and 4.191 corrected. The amplitude correction does little at that scale.

These are deterministic comparisons on the same histories, not independent draws. They evaluate the previously frozen R1080 model for the instantaneous R36 center. No parameter was adjusted. The diagnostic itself is retrospective and the chosen baseline at width 120 was known beforehand. See [protocol](protocol.md), all numbers (`scores.log`) and [code](audit.py). Run sh replay.sh in this directory. Every stored mean has an independent agreement check against R1080 to 0.000002 μtime.
