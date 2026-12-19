# Half-step check at ten million

All 12 histories across both steps contain 20,001 equally spaced finite observations. The table uses late mean E100 over 100k divided by median E100 at 30–40k.

| Launch | dt .05 | dt .025 |
|---|---:|---:|
| Selected | 99.32% | 98.89% |
| Reversed | 99.33% | 98.88% |
| Three quarters | 97.93% | 97.79% |
| Half | 94.77% | 95.03% |
| Rest | 87.71% | 87.10% |
| Random | 72.95% | 73.20% |

Forward and reverse agree within .006 percentage points on each grid. The half case crosses the 95% cutoff under refinement and remains below it with a mean reference (94.38% and 94.64%). The precise threshold is unresolved. The largest change under refinement is .61 percentage points. Two steps alone cannot determine convergence order. Comparison (`compare.log`) includes the absolute final energies.
