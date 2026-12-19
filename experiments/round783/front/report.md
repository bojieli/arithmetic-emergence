# The neutral signal resolves differences in microscopic transport

The nonlinear pair emits a scalar perturbation even when its initial mean and time derivative vanish everywhere. At h=.04 we can resolve three speeds, predicted independently by the [R780 acoustic cell calculation](../../round780/bound/report.md). All 21 pair trajectories have passed the 90% arrival at both receivers. This uses prefixes while late evolution continues.

| Pattern | Acoustic estimate | 10% | 50% | 90% |
|---|---:|---:|---:|---:|
| Tour | .715474 | .715819 | .715498 | .714798 |
| Rotor | .716661 | .716872 | .717278 | .716386 |
| Repeated XY | .739786 | .740272 | .739587 | .740545 |

Across the three fractional thresholds and seven separations per fit, the largest discrepancy from the acoustic prediction is .103%. Switching from the balanced tour to repeated XY raises the 10% speed by 3.42%. The two balanced sequences share a limiting harmonic speed as the microscopic spacing tends to zero. Their physical periods are 5 and 10 in this test, which leaves a small finite-scale difference. XY retains a different acoustic speed even as the period shrinks in the cell calculation.

A threshold fit measures a collective signal on these scales. It does not determine the fastest information-carrying disturbance or prove Lorentz invariance. The transverse coefficient is fixed at .712768² in all three runs. The speed of the signal and universality of clock response are distinct questions. This analysis was motivated by the cell calculation and is retrospective for the tour. See [protocol](protocol.md), [code](score.py) and outputs (`progress.log`). The R775 half-step arrival estimates are .715820, .715499 and .714797. Halving the integration time step changes the three fitted speeds by less than two parts per million relative.
