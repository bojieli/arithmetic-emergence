# Free-wave dispersion predicts the step dependence of the odd charge change

Section 3 counts the mode labels that can add to N. For the odd response of the broad launch excluding K, the leading term uses three perturbation factors. [The calculation](protocol.md) integrates that cubic torque on independently propagated linear waves. It uses no coefficient from the observed histories. The launch charges calculated from the generated directions matched the archived values to relative error below 10⁻¹².

Median maximum signed-history error at the smallest amplitude, divided by the peak of the ten measured odd samples, over eleven fresh seeds per step:

| N | dt=.025 | dt=.0125 | Worst error predicting the change across steps, relative to the finer peak |
|---|---:|---:|---:|
| 25 | .0324% | .0348% | .0787% |
| 51 | .0787% | .1021% | .2240% |
| 101 | .2184% | .1567% | .6121% |

The error decreased on all 216 adjacent halvings including seed 1. At the strongest amplitude the fresh median reached 6.19%. At the weakest it was below 1% in all six groups, and seed 1 individually stayed below .227%. Changing the sine truncation shifted predictions by less than 1.1 × 10⁻¹⁰ of the measured peak at the weakest amplitude.

The large differences in [R1331](../../round1331/signs/report.md) are consistent with propagation and integration of high-frequency free modes. That explains why the powers were stable while the histories moved. This calculation addresses only the leading odd part. It leaves the even part, the continuum limit and later concentration open. [R1358](../../round1358/limit/protocol.md) separates the temporal recurrence from torque quadrature by comparing both with the continuous-time solution on the same spatial grid.

Run seeds.py to reproduce the worker RNG stream. Compile predict.cpp with C++17 and run with arguments 768 20 and 1024 28 into small.txt and large.txt respectively, then run score.py. Results (`snapshot.txt`) · Trial table (`summary.csv`)
