# Independent phase control improves timing but does not remove the discrepancy

At fixed physical box and cutoff the best of 32 preparations changed the transverse phase mass from .65 to .75, keeping the original widths. At k=.10, the largest absolute error of the delay ratio through focus fell from 8.56% to 6.78%. The minimum focal enclosure fraction fell from .585 to .534. The test failed at some times even after optimizing this criterion. This is a finite search, with no general lower bound on what better preparations might achieve.

## Screening and held-out checks

The [screen protocol](protocol.md) used positive frequency and only k=.10 and stationary data to rank alternatives. The other speeds were reserved for this preparation. We had previously observed those speeds on the baseline. With cadence .1, 23 of 32 choices passed the enclosure, monotonicity, causal-speed and 1% age tests. Seven also passed the ±5% delay rule at focus. No choice passed the ±5% rule at every sample. The best at axial width .14 had peak error 7.50%, and at .17 it was 7.15%. Narrowing alone did not produce a uniform clock.

The selected choice uses longitudinal and transverse widths (.20,.30) and phase masses (.90,.75). This choice was recorded in grid.json (`grid.json`), hashed and read back by the held-out script. At all speeds and both resolutions it passed every endpoint and concentration test. The continuum limit is for the same finite Fourier band. The first column of ratios uses its signed-charge center at cadence .025. The d=8 comparison uses the projected charge center at cadence .1. The other tested d=8 observer uses the full signed-charge center.

| k | Continuum endpoint | Peak error | d=8 endpoint | Peak error | d=8 fraction passing ±5% |
|---|---:|---:|---:|---:|---:|
| .100 | .95857 | 6.78% | .96011 | 7.06% | .630 |
| .125 | .95797 | 6.71% | .95955 | 7.00% | .627 |
| .150 | .95738 | 6.65% | .95907 | 6.94% | .620 |
| .200 | .95633 | 6.51% | .95824 | 6.80% | .650 |

The largest error occurs around T=16–17. For comparison, the [earlier study](../report.md) had positive-branch endpoint ratios just below .95 in the limit for three speeds. This shows dependence on the phase preparation, and a tradeoff between temporal accuracy and concentration.

## Exact spherical integration of the continuum polynomial

For a displacement centered at the observed position, integrate the finite Fourier series for intensity and signed charge analytically mode by mode. The kernel at wave vector difference q has value

    K(q) = 4π[sin(R|q|)−R|q|cos(R|q|)] / (L³|q|³),
    K(0) = 4πR³/(3L³).

Here R=4 and L=120. The position shift is included in each mode. Differences occupy integer coordinates from −48 to 48. A 128³ discrete Fourier grid resolves all those differences without collisions. Parseval turns the double sum into a single grid sum of the product of the field, its conjugate or momentum, and this kernel's transform. The factors β and χ cancel from the fractions. [integral.cpp](integral.cpp) checks normalization and two selected kernel coefficients. No region is approximated by counting continuum grid points. Numerical rounding remains. At d=8 the test instead counts the actual sites of the previously defined ball using [sphere.cpp](../sphere.cpp).

## Does a common focusing phase help?

The [additional protocol](blend/protocol.md) changed Φ to (1−b)Φ+bTω. It used 21 values at steps of .125 from −1 to 1.5. At b=1 the continuum phases align at T=30. The smaller of the four enclosure fractions increased to .753, yet the endpoint ratio fell to .622 and peak error increased to 41.08%. The ranked results (`blend/grid.json`) chose b=0. The predicted improvement from a nonzero blend failed. This control also introduced two untouched speeds .175 and .225. At d=8 their projected endpoint ratios were .95864 and .95791, but their peak errors were 6.87% and 6.71%. Maximizing refocusing can hurt a clock measurement.

## Replay

Run python3 search.py to generate grid.json, then python3 search.py verify to test the archived winner with the recorded hash. In blend run python3 build.py first, then the same commands. These scripts read already computed .spec files where available. For fresh execution use a copy without those files. A platform with different arithmetic may change the grid checksum. Compare the winning parameters and ranking in the regenerated grid to the archive before computing a new local SHA-256 file. All records for the held-out speeds are in holdout.json (`holdout.json`) and blend/holdout.json (`blend/holdout.json`).
