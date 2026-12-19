# The gradient cross term accounts for most of the energy centroid discrepancy in W

The full energy and background-subtracted energy give different positions. Squaring the total axial gradient includes a cross term between the imposed gradient and the field of the moving body. Reversing the gradient reverses that term, so it enters precisely the difference used to estimate acceleration. Subtracting a uniform energy density alone leaves it intact.

In each microscopic bond the imposed static gradient has constant flux gK, where K=.5080384924 is the harmonic stiffness. Subtracting its gradient before squaring changes the axial energy by −gK times the axial derivative of the mean field plus the background self-energy. The kernel measures the derivative from the same fields. The self-energy uses a cell average. Omitting the self-energy changes the primary acceleration residual by less than .00001 percentage point. The correction changes only the measurement.

| Kick | Window | Total energy | Corrected energy | Phase error on corrected path |
|---|---|---:|---:|---:|
| .40 | 40–200 | +8.77% | −.006% | −1.07% |
| .40 | 60–180 | +10.83% | +1.21% | −3.79% |
| .48 | 40–200 | +9.03% | +.74% | +3.72% |
| .48 | 60–180 | +10.20% | +1.92% | −2.60% |

The R55 discrepancy more than halves in every window, passing the protocol. All four R55 rate, phase and acceleration comparisons pass after matching phase to trajectory. Radius 65 still gives +2.42% at .48 on 60–180. Neither the corrected nor raw energy defines a unique worldline in an interacting field. This addresses an imposed gradient and a single preparation.

Component analysis (`latest.log`) uses a common axis-derived nuisance frequency and matched analysis (`matched.log`) recomputes the nuisance frequency on every path. [Transfer to other profiles](../../round876/transfer/protocol.md).

An exploratory radius sweep (`apertures.log`) uses ordinary quadratic motion fits at 19 radii from 34 through 70. Correcting the gradient increases the number within 2% on the primary window from 3 and 2 to 19 and 19 for .40 and .48. The narrower window gives 19 and 13 after correction. These overlapping measurements test sensitivity and are highly correlated.
