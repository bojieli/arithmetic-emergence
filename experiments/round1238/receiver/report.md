# Can signed spatial averages recover a common clock reading?

None of 23 receivers passed on either [R1235](../../round1235/radial) launch. Each combines simultaneous complex measurements on 25 rings of radii 0 through 24. All weights were determined from a Gaussian target in transverse momentum before reading pulse data. The two mass modes and pulse signs use the same weights, then separate stationary phase calibrations. See [design](design.py) and [protocol](protocol.md).

| Launch | Receivers with readable phases on both signs | Lowest peak rate error | Peak absolute age error for that receiver | Worst noise gain |
|---|---:|---:|---:|---:|
| Free optimized | 21 | 2439 ppm | .1948 | 150 million |
| Pulse adapted | 22 | 2268 ppm | .0667 | 196 |

Here the gain is an upper bound for bounded additive errors on each ring, divided by the weakest observed signal, with inputs expressed relative to the initial point signal. It includes rest calibration. Selecting the lowest error after evaluation favors success. Even this misses the 500 ppm target. The best rate changes by less than .002 ppm on increasing both quadrature orders from 40 to 64.

The first eight rows of weights (`weights.csv`) minimize the maximum response error on a sampled momentum grid under an absolute-weight budget. The remaining rows solve a least squares problem with a penalty on all noncentral coefficients, fixing the center coefficient by the unity gain condition. Cancellation makes the responses sensitive to noise. This search excludes neither other weights nor other ways of measuring time.

Detailed scores (`scores.csv`) · [Replay](replay.sh)
