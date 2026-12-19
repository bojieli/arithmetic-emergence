# Stationary clocks retain a predictable age offset after the wave

At half amplitude the corrected M reading averaged over the two pulse signs is 145.514 microtime, inside the frozen 130–160 interval. At full amplitude it is 581.941. The raw M values are 219.198 and 876.793 respectively. The table gives corrected fixed-site means over 992–1072 in microtime. Positive and negative label the two incident histories.

| Clock | Half positive | Half negative | Half even | Full even |
|---|---:|---:|---:|---:|
| W | −29.125 | 64.662 | 17.769 | 71.081 |
| M | 145.329 | 145.700 | 145.514 | 581.941 |
| P | 252.964 | 58.806 | 155.885 | 621.334 |

Across all three clocks the corrected even component misses quadratic scaling by .259% in relative norm. The corrected odd component misses linear scaling by .825%. Raw values give .000913% and .184% respectively. These are pooled measures. The very small M odd term alone does not scale linearly to this accuracy.

The separate frozen R976 finite-body prediction reduces RMS over all six corrected signed means from 138.34 microtime for zero shift to 1.262, below the threshold of 10. For raw means it reduces 487.19 to 12.00. Tracked and fixed-site controls agree to displayed precision and all pre-pulse differences vanish. This test supports a predictable history effect at fixed grid and preparation. It cannot assign the whole quadratic signal to the detector or to the field alone.

Scores (`latest.log`) and prediction check (`check.log`). Run sh round978/halfdrive/replay.sh from the root. The wrapper avoids a Python module name collision in the frozen check by loading the scoring functions without registering another module named score.
