# R1079 · A complete-trip timing test can conceal a second-half excess

**M passes the 1% measured-path test at widths 80, 100, 140 and 160. Its corrected gain after the midpoint exceeds the continuum point-clock budget at each of them.** The effect is visible even though the complete-trip gain lies below its corresponding upper bound. For W the signed complete-trip error decreases over the sampled widths. W misses 1% at 80 and passes at 100, as predicted before obtaining either result.

These are the twelve completed new records from the [planned scan](protocol.md) and [extension](extension.md). All use h=.04, dt=.02, dr=2 and ε=.008. The R36 projection and +.046H readout are fixed. Complete-trip means use times 880 through 960. The unit prediction is R1058's B+K on the measured path. The alternative uses R1065's two coefficients calibrated once per profile and motion aperture. Each percentage is the signed corrected age gain relative to its prediction. The halves are measured from launch to 450 and from 450 to the late window, subtracting half the R1062 whole-trip ceiling in each case. Positive excesses violate a necessary point-clock condition in the imposed free plane.

| Width | Clock | Corrected gain | Unit error | Two-coefficient error | First excess | Second mean excess |
|---:|---|---:|---:|---:|---:|---:|
| 80 | W | 11465.72 | +1.280% | +1.129% | −81.60 | −230.40 |
| 80 | M | 11642.43 | +.385% | +.543% | −150.83 | +15.54 |
| 80 | P | 11649.71 | +.387% | +.618% | −64.87 | −63.14 |
| 100 | W | 11114.07 | +.565% | +.415% | −77.40 | −170.66 |
| 100 | M | 11256.79 | +.037% | +.195% | −151.23 | +45.88 |
| 100 | P | 11256.81 | −.003% | +.228% | −68.70 | −36.62 |
| 140 | W | 10366.73 | −.087% | −.236% | −67.31 | −96.92 |
| 140 | M | 10458.29 | −.279% | −.119% | −134.97 | +62.30 |
| 140 | P | 10450.53 | −.370% | −.138% | −64.95 | −15.47 |
| 160 | W | 9978.24 | −.224% | −.373% | −62.76 | −74.37 |
| 160 | M | 10051.43 | −.358% | −.197% | −126.14 | +62.20 |
| 160 | P | 10042.35 | −.459% | −.226% | −62.07 | −10.95 |

Times are in microtime. Comparison plot (`width.svg`) includes the controls at 60, 120 and 200. W signed R36 errors at widths 60, 80, 100, 120, 140, 160, 200 are +2.442%, +1.280%, +.565%, +.149%, −.087%, −.224%, −.354%. This is a trend in signed error. Absolute error turns upward. The [independent R1080 calculation](../../round1080/forecast/report.md) forecasts the twelve new percentage errors to .0440 percentage point RMS and the second excesses to 1.25 microtime RMS. Width 100, P at 140 and W at 160 were [interrupted](interrupted.md) and recovered with identical inputs. No records were imputed.

## Can a different constant work?

Write the readout as projected age plus cH. Requiring the first half and each of the 81 second-half intervals to respect their separate budgets gives linear inequalities in c. The [clearance check](README.md) bounds candidate c before using the second-half ceiling. A nonempty intersection is only a necessary test. The following comparisons use the measured data without rounding before intersection.

* Across all sampled widths, no constant can pass even the 1% unit comparison for W alone. Width 60 demands c≥.056829, while 200 demands c≤.052705.
* At 80 the three clocks admit a common c in [.060209,.064064] under the half tests plus 1% unit agreement at R36. Adding 1% agreement with the frozen two-coefficient prediction narrows this to [.060209,.062893]. The original .046 is outside either interval. Requiring unit agreement on all three motion apertures empties the interval, with c≥.060209 and c≤.056464. The W verdict at .046 depends on the position detector. Unit error is +.308% for R28 and +1.649% for R42. Changing the R36 derivative span from 45 to 21 or 65 samples keeps W above 1.25%.
* At 100 all clocks pass both complete-trip tests at .046, yet no constant can satisfy the path tolerance and midpoint constraints together. M’s second mean alone requires c≥.081871. Including all 81 late endpoints tightens M’s lower bound to .104895. M’s own 1% R36 unit agreement requires c≤.064560. Requiring 1% agreement on W, M and P together lowers that upper bound to .059072, set by W.
* At 140 and 160 M alone excludes every constant under the half tests. The pair of late endpoints 895 and 935 gives slopes of opposite sign. A convex combination cancelling c leaves +65.677 and +70.915 microtime, respectively. At 160 the mean inequalities alone require c≥.016256 and c≤−.199091. At 140 the mean alone would require c≥.476347. It is the time-resolved comparison that supplies the stronger contradiction.
* At 160 P's second mean is negative, yet at 882 and 955 the coefficient-cancelling excess is +6.392 microtime. This smaller margin is sensitive to numerical and measurement choices. The pairs here were chosen retrospectively by a [two-variable linear program](certify.py), separate from the 864 and 903 test in R1077.

The analytic ceiling is conditional on a point clock, the imposed continuum plane and the specified detector. The empty-plane check (`plane.log`) estimates accumulated numerical deviations after 450 of 19.59, 10.35, 4.06 and 2.80 microtime at widths 80, 100, 140 and 160 respectively, taking a spatial maximum on a wide tube each step. It makes M's +15.54 mean at 80 inconclusive as a test of the numerical wave. In the other three cases the excesses at .046 are substantially larger. This check does not bound finite-size response, detector drift or the full discretization error.

[Scoring definitions and replay](README.md) · R36 table (`main.csv`) · All sensitivity scores (`all.csv`) · Certificates (`certificates.csv`) · Control checks (`check.log`)

## Halving the timestep

The [additional check](recovery.md) compared dt=.01 with .02 at fixed spatial mesh and observations, using a dt=.01 isolated M of duration 980. At width 80 the mean second excess changed from +15.5369 to +15.4578 microtime. Its sign persists and the absolute change .0791 is less than the retrospective 5 microtime criterion. This excludes a strong sensitivity to this timestep change. The corresponding empty-plane estimate rose from 19.59 to 21.68 microtime. Spatial dispersion and the response of an extended body remain unresolved.

At width 200 the corrected mean second excess changed from +55.3557 to +55.2826. The [preselected signs](extension2.md) survived. At dt=.01 the first excess is 66.517−3810.206c, while the second mean is 18.829+792.474c. They require c≥.017458 and c≤−.023759. The candidate interval defined by the first half and the positive-H prefix guarantees clearance for every late sample. At 958 and 959 the opposite slopes +16.5282 and −5.6331 also survived. The coefficient-cancelling excess changed from +62.5468 to +62.4801. The earlier 864/903 witness for M applies at width 120. It does not bracket the slopes at 80 or 200.

For the W timestep checks at 60 and 200 see [R1078](../../round1078/width/report.md). For M at width 120 see [R1077](../../round1077/midpoint/report.md).
