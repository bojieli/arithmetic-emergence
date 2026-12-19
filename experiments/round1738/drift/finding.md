# A small rate miss and a larger age problem

The frozen R1724 calibration missed its paired prediction. In direction 4405 the first core rhythm after negative F at 12000 and positive F at 13695 ran fast by 500.81957 ppm from 17555.5 to 18155.5. The [same interval](witness.py) on its control contributed +151.73130 ppm. The remaining +349.08827 ppm came from the change under forcing. The worst error for intervals of at least 1200 in this arm was 396.15 ppm.

Across seven late single-pulse directions, the largest sensor age spread was 1.30367 units during the forced histories and 1.28626 without forcing. After removing each reading's matched undisturbed history the peak spread was .34561. For six paired directions the corresponding values were 1.31103, 1.28626 and .58322. These maxima need not occur at the same time. The snapshot (`snapshot.txt`) lists control, forced and control-subtracted maxima in that order.

Section 7 asks how different clocks could agree. Rate errors accumulate even in isolation. A next test should estimate baseline drift from the observed pre-pulse history alone, freeze that estimate before arrival and measure both elapsed spread and rate on later intervals. Matched control subtraction here is a diagnostic only.
