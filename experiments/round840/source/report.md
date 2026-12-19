# Scale dependence at D200

The full source reproduces R791. At R36 over 480–720, all three source strengths give positive M−W differences. Normalized by the magnitude of the empty-probe integrated signal slope, they agree to within 4.6%, passing the 25% criterion.

| Initial amplitude | Incident slope ppm | M−W ppm | Normalized |
|---|---:|---:|---:|
| 1 | −3165.52 | 26.31 | .008311 |
| .75 | −1786.55 | 15.13 | .008469 |
| .50 | −794.93 | 6.91 | .008692 |

The incident slope scales approximately as amplitude squared. The early 280–380 gaps are negative at all strengths. The middle 380–480 difference changes sign at half strength. The late proportionality alone does not distinguish a transient from a permanent sensitivity. Output (`latest.log`). 

Secondary detectors (`detectors.log`) confirm the reversal for every source strength, including the fixed launch site and a causal mass-block phase. Full strength late differences range from 26.31 to 27.88 ppm. At half strength they range from 6.91 to 7.12 ppm. The moving counter reconstructed from 125 samples at each step agrees with the original record to 1e−8 radians.
