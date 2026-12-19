# R545 — A carrier clock can miss a deliberately split cone

Only the counter-neutral spatial derivative speed changed. The original nonlinear interaction stayed fixed. The controls use R503 and the deformed model uses the same initial rest and kicked configurations, with larger padding. The hypotheses and discarded build are documented in [the protocol](protocol.md).

| Profile | Neutral speed | Measured speed | Fast error relative to c=1 | Slow error relative to c=1 |
|---|---:|---:|---:|---:|
| Mixed | .92 | .43270 | −.1349% | +1.59% |
| Mixed | 1 | .43488 | −.0104% | −.17% |
| Mixed | 1.08 | .43516 | +.0506% | insufficient cycles |
| Uniform | .92 | .43233 | −.1387% | +2.00% |
| Uniform | 1 | .43468 | −.0103% | −1.23% |
| Uniform | 1.08 | .43492 | +.0397% | insufficient cycles |

Peak tracking 200–2050. Both signs and both profiles pass the .2% carrier agreement criterion in all four analysis settings. All keep the peak away from the edge and above .64 of initial amplitude. The ±8% speed difference is known by construction and remains invisible to that particular pass criterion. The shifts relative to an equal-speed control do carry information about the difference. For example the mixed rest period shifts from 708 to 539 or 949. At +8% the slow-rate inference fails the two-cycle criterion and the uniform period spread also exceeds 3%. The uniform unchanged rest fit has low R² (.577). A changed binding state limits the interpretation of periods.

Run score.py in the R408 environment. Scores (`scores.csv`) include both starts and detectors. [Slower-speed trial](../slower/protocol.md) and [smaller splits](../../round557/local/protocol.md) distinguish the size and direction of the deformation. This is a sensitivity test of composite clocks in a modified model, without a claim of natural speed selection.
