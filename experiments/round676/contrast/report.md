# Early 3D orientation ranking

The registered joint prediction failed. At 190–200k the two higher-ranked directions averaged 2.45% more energy within radius 50 but .72% less within radius 100. The latter difference falls inside the prespecified 1% indifference interval. The late E100 ranking therefore remains unresolved in this octant test.

| R665 case | E50 at 30–40k | E100 at 30–40k | E50 at 190–200k | E100 at 190–200k |
|---|---:|---:|---:|---:|
| 66513 | 9.754 | 11.141 | 9.913 | 11.018 |
| 66501 | 9.709 | 11.102 | 9.776 | 10.928 |
| 66514 | 9.506 | 11.313 | 9.622 | 11.070 |
| 66507 | 9.519 | 11.258 | 9.596 | 11.035 |

The difference in concentration is present already at 30–40k. The groups were chosen after observing R665. Neither concentration in a smaller aperture nor early gains in a late-to-early ratio establish the 10M radial trend in 3D. The 125 fields evolve on a Cartesian octant with even mirror planes. All four runs share the same volume-preserving stretch, transverse profile width and noise. The selected R482 orientation is a separate reference in the measurements (`results.log`).

[Protocol](protocol.md) · [Scoring](score.py)

### Timing check against radial records

The same orientations in R665 (`matched.log`) also show smaller mean E100 for the predicted top pair around 200k. In successive 100k blocks (`divergence.log`), the radial E100 difference is −.44% in the second block, +1.32% in the fifth, +3.82% in the tenth and +17.45% in the hundredth. The radial E50 difference exceeds 1% throughout. A longer Cartesian trial is needed to distinguish a delayed separation from suppression by geometry. This follow-up was motivated by the failed joint prediction.
