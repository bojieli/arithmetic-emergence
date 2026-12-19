# R1077 · M's second-half discrepancy persists at half timestep

**The instantaneous-center M clock still exceeds the allowed second-half gain by 58.14 microtime on average.** A coefficient-independent test at 864 and 903 still shows an unavoidable excess of at least 53.91. These meet the [registered thresholds](protocol.md) of a mean within 10 of 58.22 and an opposite-slope witness above 30.

The original R947 high M trip and this repeat have h=.04, dr=2, strength .008 and width 120. The matched dt=.01 isolated trace extends to 980. Sampling every one unit, we apply the same R36 projection relative to this control, and add c times its integrated amplitude signal H. Both runs track the instantaneous R36 centroid. R1073 also studied moving the sensor to a smoothed center, a change to the measurement itself.

| Quantity in microtime | dt=.02 | dt=.01 |
|---|---:|---:|
| Corrected gain over 880–960 | 10860.955 | 10860.806 |
| Whole gain minus 10946.546 | −85.591 | −85.740 |
| First excess at 450 | −143.814 | −143.881 |
| Mean second excess | +58.223 | +58.141 |
| Peak second excess over 880–960 | +71.141 | +71.064 |
| Weighted second excess at 864 and 903 | +53.992 | +53.913 |

The first five rows use c=.046. The last row eliminates c. Under the [R1067 analytic-plane inequality](../../round1067/inequality/report.md), the dt=.01 first half imposes c≥.015605 and the prefix at 274 imposes c≤73.71566. The candidate ages throughout that interval force endpoint clearance at all 131 integer times from 830 through 960. Subtract the first-half gain from each late gain and subtract the second budget of 5473.273. The remaining excesses are 37.4364+261.1242c at 864 and 74.0453−319.0654c at 903. Both must be nonpositive. A weight of .450067 on the latter and the complement on the former gives a positive result independent of c.

The half-step change in the mean is .082 microtime and in the witness is .079. The empty-plane replay (`../../round1079/scan/plane.log`) has up to 6.88 microtime integrated error after 450 at this step. The calculation is conditional on a point clock in the prescribed continuum plane, the stated reading and matched calibration. It does not settle spatial resolution or errors due to the body's own field. The small timestep effect cannot explain the observed discrepancy.

The compact traces (`d120`) contain center measurements and fields for detector replay. Run `sh ../../round1079/scan/replay.sh` for the score table (`../../round1079/scan/main.csv`), threshold checks (`../../round1079/scan/check.log`) and [details](../../round1079/scan/README.md).
