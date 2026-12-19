# A time shift and scalar pulse leave a detectable component in simulated data

Use the actual nonlinear even field difference between opposed R938 and spherical R981 waves of equal analytic center waveform. Subtract each isolated solution first. Repeat using R978 and half-amplitude R981, scaling the difference by four. Use the R1019 isolated tangent at each time and one freely fitted scalar knot every four units, fitting all 125 center channels jointly from 159 through each horizon. This tests a sampled second-order nuisance model assuming a common first-order input. The fit is retrospective.

| Clock | Fraction of norm left through 219 | RMS per channel left | Relative change on scaled half | Relative error of degrees 2,4,6 on remainder |
|---|---:|---:|---:|---:|
| W | .615 | 6.12e−9 | .014% | 11% |
| M | .306 | 1.04e−8 | .022% | 92% |
| P | .557 | 2.91e−8 | .019% | 101% |

The amplitude test is strong evidence of a quadratic response within each simulation. Spatial discretization errors quadratic in amplitude would also pass. The plane and radial solvers have different meshes. Even though the late integrated age was predicted well in R976, the angular expansion **fails to reproduce the early residual field** for M and P. At 219 its error before projection is already 46% and 72% of the small difference. The fitted subspace removes a large part of the predicted change. Attribution of the remainder to continuum angular structure requires a matched solver convergence test. This also requires a known isolated history and opposite sign trials, so it does not demonstrate a clock operating autonomously.

Results (`full.log`). Run sh round1024/observed/replay.sh with R1019 binaries built. The last two columns of the log extend the initial analysis after the degree-two discrepancy was observed.
