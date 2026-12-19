# Is the full response close to linear in incident strength?

This retrospective diagnostic repeats R1263 with the full model at 10% and 5% amplitude. Divide the sign-odd residual by the amplitude fraction before comparison. The time range and relative norm match R1263.

| History | 10% vs 5% | 5% vs target | Feedback tangent vs 5% |
|---|---:|---:|---:|
| Unequal | 1.06% | 6.59% | 86.14% |
| Balanced | .014% | 1.89% | 86.00% |
| Rapid | 1.03% | 4.73% | 99.14% |

The second member of each comparison supplies the denominator. At h=.5 the small-signal response of the full equations already disagrees with the feedback tangent. Finite amplitude alone cannot explain the discrepancy. This test leaves the precise omitted terms unresolved. Shared errors under sign reversal cancel in this statistic. Two meshes (`results.csv`) and [prospective follow-up](../../round1265/prospective/report.md). Run sh replay.sh after R1263.
