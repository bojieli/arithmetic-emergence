# Short memory transferred best

Section 7 asks whether the same clock can keep time after different disturbances. On the available coarse grids, the 144-unit relaxation gave the smallest worst elapsed error of the three R1745 models on each family. Each entry takes the worst error over sites, preparations, arms, recorded times and both individual and differential readings since 1204.

| Family | Directions | No decay added | 144 only | Three decays | Worst ppm with 144 |
|---|---:|---:|---:|---:|---:|
| Late single | 8 | .281 | .165 | .195 | 239.4 |
| Opposite pair | 7 | .359 | .234 | .258 | 423.8 |
| Isolated later | 5 | .283 | .194 | .220 | 240.6 |
| Quarter-shifted pair | 2 | .396 | .311 | .320 | 377.0 |
| Earlier | 2 | .414 | .318 | .754 | 382.4 |

The .05 age goal remains unmet. The three-decay R1744 training optimum was .08173 core and .07915 sensor. Long memory amplified the error on earlier arrivals. The 144 fit is selected retrospectively. The late single family overlaps training.

R1746 added four earlier 4401 arms to training and compared oscillatory memories to the retrained short fit. Across seven R1692 directions the worst elapsed error fell from .38111 to .34194 with 1130 damping and .36713 with 4520 damping. Neither met the predicted 20 percent reduction. These results do not isolate the effect of training data when compared across R1745 and R1747.

The next discriminating tests are shuffled noisy inference and direct numerical refinement. Evaluate elapsed error separately from the reconstruction discrepancy and from rate error. Use [summary.py](summary.py) for refreshed coarse maxima and the [R1744](../../round1744/memory/verify.py) and [R1746](../../round1746/rotation/verify.py) rational checks for the training bounds.
