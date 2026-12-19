# Why a uniform population of clocks changes its own background

The following calculation is exact on the invariant subspace of configurations repeated every five steps in the three spatial directions. This includes nonuniform counter motion within each 625-state cell. It is not a theorem for arbitrary disordered fields on the full grid.

Write X=1+Q. Then X″=−X M(X²)/2 with componentwise products. Here M is the nearest-neighbor cell Laplacian divided by eight. Summing over n sites gives

    mean(X)″ = − Σ_edges (Xi−Xj)²(Xi+Xj) / (16 n).

For positive X the mean has strictly negative curvature whenever sites disagree. Starting at zero mean velocity, even a short interval of disagreement makes the mean velocity negative. As long as all sites remain positive the velocity cannot recover. At least one site must reach zero in finite time. This excludes a stationary oscillating medium confined to that branch without adding a balancing source. It says nothing by itself about an infinite statistically homogeneous medium outside this sector.

## Quantitative prediction

For small vibrations of rms displacement A with initially zero momentum, let e be the initial quadratic energy per site. At common slowly changing mean b, the linear frequencies scale as b. If oscillator actions are adiabatic, their combined energy density is b e. Thus b″≈−e, and the first crossing of b has predicted time √[2(1−b)/e]. No measured time sets this scale. This predicts a finite change of clock frequency on a time scale proportional to 1/A even when the density is initially small.

All 30 integrations reached both thresholds. At dt=.025 and A=.005 or .01 the coherent crossing times agreed within .017%. For harmonic 1 at A=.005 the mean reached .5 at 786.91. For harmonic 2 the time was 680.52. The random intra-cell displacement reached it at 320.41. The mean of the corresponding linear control is exactly constant by the zero row sum. This is a background drift, not additional gravitational polarization or an inference about cosmic expansion.

Run bash check.sh on cloudml. Columns give harmonic (0 denotes the fixed random sample), amplitude, step, quadratic launch energy density, the two times, their ratios to predictions, minimum X and peak sampled fractional energy error.
