# A mass reassignment suppresses central energy loss

At fixed linear mass spectrum, swapping two mode assignments for charges ±1 moves a radiating harmonic below its channel threshold in the spatially uniform internal x,y sector. We repeated the comparison allowing nonuniform perturbations across those internal coordinates. Both models use orig with a signed commuting stiffness. Each uses its independently computed solution at matched approximate action. The change affects the equilibrium as well as the radiation channel.

| Commuting assignment | dt | First 1% loss | First 10% loss | E100 fraction at 1.5 million |
|---|---:|---:|---:|---:|
| R600 | .1 | 510000 | 675500 | .677890 |
| R600 | .05 | 612500 | 773000 | .701621 |
| Swapped | .1 | unseen | unseen | .999984 |
| Swapped | .05 | unseen | unseen | .999999 |

Reference energy is the median over t5000–20000. Radii 50 and 150 give the same qualitative separation. Every shared R621 diagnostic matched at printed precision. The delay of 102500 after time-step halving is consistent with an initial error proportional to dt² amplified at a rate near ln(4)/102500 ≈ 1.35×10⁻⁵. It does not establish a unique lifetime. Absence of a large loss to this endpoint leaves slower and nonspherical instabilities open.

Measurements (`results.log`) · [Grid test](../../round625/fine/protocol.md)
