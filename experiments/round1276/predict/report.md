# Two amplitude calibrations predict four new signed histories

All 96 target traces met the predeclared 5% criterion. The largest absolute error over a trajectory was 0.0418% of that trajectory's peak. The corresponding worst error for the phase mean was 0.0111%. The simpler mean prediction missed by at least 10% in 24 cases. The additional term more than halved the error in all 24. All 48 calibration checks match R1275 as printed.

The [test](protocol.md) covers four sizes, two time steps and three initial phases with four held-out amplitude combinations each. These are deterministic simulations with shared calibration. Each calibration used two amplitudes at four quarter turns of the high wave. We combined signed histories before taking peaks. The prediction is calibrated at each time on the same grid, through time 100. It does not extrapolate forward in time.

## Review against the article

Section 3 explains why halving an amplitude can have a striking effect. A single effective power can conceal multiple allowed contributions. For a high mode three steps below the top, the fourth-degree folded contribution, the direct nine-input contribution and a ten-input folded contribution give fractional powers 2, 7 and 8. Their different dependence on the added wave allows a stringent test. Agreement is consistent with those terms. It does not uniquely identify the underlying interactions.

Because the direct contribution contains two copies of the high harmonic, the first-principles phase prediction is a linear combination of cosine and sine of twice the added phase. Opposite copies cancel the initial phase. The next [test](../../round1277/angles/protocol.md) removes the need for a separate calibration at each target phase and tries neighboring harmonics.

Checks (`snapshot.txt`) · All targets (`summary.csv`) · [CUDA calculation](predict.cu)
