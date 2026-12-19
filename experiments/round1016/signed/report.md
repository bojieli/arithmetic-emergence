# Noise cost of a signed clock filter

Allow any 301 fixed real weights, including negative weights and asymmetric support. Require sum one and first lag moment 150. This preserves the isolated time ramp with 150 samples of delay. Feed the R1013 raw calibrated projected age into the filter. Use all available R999 and R1008 histories at dt=.0625, with and without the initial scalar mean. Require absolute mean error at most 100 microtime separately on each pulse polarity over emitted frames 2096–2176. The threshold is an exploratory choice. M only has R999. The same weights must work on all included histories of one species. Other species can have different weights.

| Clock | Histories | Minimum worst-case bounded error gain | Minimum independent noise SD gain |
|---|---:|---:|---:|
| W | 8 | 7765.76 | 803.36 |
| M | 4 | 1029.31 | 138.89 |
| P | 8 | 412.54 | 50.08 |

The gains apply to a single emitted sample of the filter, with additive errors in its input age series. They describe different optimizations. They do not estimate actual simulation noise or noise in the 81-frame mean. The optimizer may exploit all target data. Even with this advantage each species incurs large gains. A detector with memory in other channels, adaptive coefficients or longer support is outside this result.

## Check

Construct each row of Z as the unfiltered age error averaged over the target window shifted back by each lag. The incident primitive vanishes at every sampled age in these rows. Require |Zw|≤100, Aw=(1,0) with rows 1 and (lag−150)/150. The linear program minimizes the sum of absolute taps using the difference of two nonnegative vectors. Bounded input perturbations at any one output can attain that gain by matching signs. Independent errors with common variance have standard deviation gain equal to the Euclidean norm of the taps.

The minimum Euclidean norm follows by enumerating interval faces and solving for the shortest vector satisfying the active equalities. For any coefficients u,v the inequality

    ‖w‖₂ ≥ (u₁ − 100‖v‖₁)/‖Aᵀu + Zᵀv‖₂

follows by Cauchy–Schwarz. The reconstructed dual candidates match feasible upper values to within 1e−5. As a separate check, if the even error over lags ranges from L to H with L>100, negative tap mass must exceed or equal (L−100)/(H−L). For R1008 W restored this alone forces absolute tap sum ≥397.28.

[Code](bound.py) and per-history comparisons (`latest.log`). Run from this folder with the R417 Python environment.
