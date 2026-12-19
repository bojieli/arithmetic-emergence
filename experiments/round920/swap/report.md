# The return transfers to M, with a late quantitative failure

All four histories reached 1080. Forecast hashes pass. Saved prefixes agree byte for byte with the corresponding complete text records. Using the complete splines changes preliminary post rates by less than .001 ppm.

| D | Pre excess | Post excess | Dipole | Post residual | Late excess | Late R937 | Late residual |
|---|---:|---:|---:|---:|---:|---:|---:|
|240|.619|14.872|12.010|2.862|16.297|26.043|−9.746|
|300|.068|9.438|7.034|2.404|6.668|8.400|−1.732|

Excess is the predicted one-way M−W rate minus the measured M−W rate in ppm. The pre and post windows are −160 to −40 and +40 to +160 relative to 2D/c. Both post excesses are positive. Subtracting the dipole reduces RMS from 12.455 to 2.643, passing the [primary test](protocol.md). Scores (`latest.log`).

In 900–1072 the mutually accelerated point model (`../../round937/accelerations/swap.log`) overpredicts both excesses. Its simpler linear version does better on both. D300 shares part of the post window with this late test. The demodulated trajectory (`../../round943/center/swap.log`) reduces R36 late differential displacement errors from .0674 to .00368 and .0430 to .00129. The measured kinetic contributions differ from prediction by .127 and .029 ppm. These are too small to explain the late errors on their own. The trajectory observable is a filtered intensity centroid.

On this M-source subset, R941 (`../../round941/intrinsic/swap.log`) reduces tracked differential RMS from 40.41 to 30.99 after return subtraction and 7.41 after shape correction. That metric compares clock readings with a modeled return without the one-way calculation. It has different inputs from the primary test. The full matrix is pending.

[R948](../../round948/sourcephase/protocol.md) changes only the internal source phase. Its predicted first-order M−W rate in the late window spans 24.5 ppm. The measured effect beyond this one-way prediction can test whether internal phase contributes to the 9.746 ppm miss.
