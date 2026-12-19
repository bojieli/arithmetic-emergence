# Two sources of clock disagreement

Sections 7 and 8. For the first four coarse directions 4401, 4406, 4407 and 4408, compare two sizes with two rhythms each, at radius ten. Each row uses both signs of the width-576 pulse, the same unaveraged phase convention, and every interval of duration at least 32. Passes require the individual readings against incident time and all six direct comparisons to meet both 500 ppm and .05 elapsed. Each column reports its own maximum.

| Internal interaction | Phase measurement | Pair rate gap in ppm | Pair elapsed spread | Passes |
|---|---|---:|---:|---:|
| Original | Fixed mass | 3096.78 | 1.45050 | 0/8 |
| Original | Local scalar | 1036.71 | 1.44913 | 0/8 |
| External K | Fixed mass | 2849.11 | .05741 | 0/8 |
| External K | Local scalar | 177.17 | .00939 | 8/8 |

Changing the reading alone leaves nearly all the accumulated disagreement. Supplying K largely removes it but leaves brief errors in the fixed-mass measurement. The combined case has a worst individual rate error of 299.07 ppm and individual elapsed error of .02764. The separate averaged analysis (`../../round1783/pairs/first-four.txt`) also passes for both sizes with K.

The field transformation predicts a change in the radius sampled by a fixed detector. Including that shift leaves 3.16–3.34% of the prediction error (`../../round1802/radius/first-four.txt`) for the intervened histories during the pulse, versus 96.5–96.9% under the original dynamics. This supports a spatial explanation for the small residual under K and leaves most of the original discrepancy unexplained by probe placement.

The external multiplier explicitly imposes a transformation law. These results do not show how the original dynamics could generate it. Fine meshes and the restricted-interaction tests remain pending. The [slow-pulse observations](../../round1799/sensor/finding.md) are separate evidence under the original law.
