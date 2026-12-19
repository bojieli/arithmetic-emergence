# R1079 · Scoring controls before the four additional widths

The archived controls (`check.log`) reproduce R1065, R1066 and R1073 at R36 with the 45-sample derivative. At widths 60 and 200 the corrected W age differs from the measured-path prediction by +2.441790% and −.353558%, respectively. The narrower case misses the 1% target, the wider case passes. The R947 width-120 M clock exceeds the second-half bound by 58.222777 microtime on average, and the coefficient-cancelling weighted excess at times 864 and 903 is 53.992044.

**R1062 M width 200 has a simple incompatibility.** Let c denote the coefficient multiplying H. The first half requires 66.571−3810.196c≤0, so c≥.017472. The mean second half requires 18.899+792.531c≤0, so c≤−.023847. Time 290 bounds c from above by 58.568 through the R1067 prefix test. Over this candidate interval the ages imply clearance for all 81 late samples. An alternative pair of times 958 and 959 cancels the coefficient, giving 62.547 microtime beyond the allowed amount. These tests were selected on the original width-200 data. Their [follow-up](extension2.md) uses the finer timestep.

The original two-time witness 864/903 for width 120 does not apply at width 200. The slopes at those times have equal sign there. Combinations with a weight outside [0,1] cannot be used to prove exclusion.

[Scoring definitions](README.md) · [Registered design](protocol.md)
