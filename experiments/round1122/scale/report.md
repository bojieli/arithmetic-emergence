# When does a uniform scalar change every clock rate by the same factor?

For the continuum model there is a precise sufficient condition. Let X be the full field with vacuum value one. For any positive b, the transformation

    X_b(t,r) = b X(bt,br)

gives another solution. The second time derivative, spatial Laplacian and homogeneous cubic force all acquire the same factor b³. The rescaled detector radius is 10/b. At this radius the phase of the carrier is precisely the original phase at time bt. The same reasoning applies to all components. The phase must be readable and the domain must scale too or remain outside causal contact. This is a comparison of solutions in two uniform backgrounds.

## Does changing just the vacuum suffice?

Set b to 1±.001. Use the three resting Gaussian widths from [R1118](../../round1118/pulse/report.md). Compare the odd response of the inverse phase clock to the predicted 1,000 ppm. The table gives **worst absolute rate error in ppm** on every integer interval of duration at least 1,000 from 5,000 to 8,000. Grid spacing is .5 and step .05. The first three columns use radius 10/b. The last uses a fixed radius ten.

| Width | Original perturbation and velocity | Change carrier frequency only | Full scaling | Full scaling at fixed radius |
|---|---:|---:|---:|---:|
| 60 | 12.60 | 28.89 | .066 | .141 |
| 70 | 34.35 | 48.01 | .073 | .267 |
| 80 | 58.08 | 51.69 | .090 | .546 |

Full scaling multiplies the perturbation peak by b, divides width by b and multiplies frequency by b, so the initial velocity scales by b². Changing the frequency alone preserves peak and width. The largest full-scaling error at the scaled detector drops from .260 to .090 ppm between grids. Both grids show large preparation effects. Even terms in the positive and negative trials reach about 5 ppm for unchanged launches. On a grid and time step divided by b, the transformed solution is the same discrete trajectory at corresponding indices. The indicated age in original index units agrees to within 5 × 10⁻¹⁰ time units. This is a code check.

The symmetry explains why clocks prepared as scaled copies agree. It does not explain how a clock automatically adjusts when the environment changes. [R1120](../../round1120/plateau/report.md) instead sends a wave into an already evolving clock. Its finite discrepancies are larger than the full-scaling errors and persist into the last interval tested. Neither comparison establishes a universal gravitational law.

[Protocol](protocol.md) · Results (`results.log`) · [Scoring](evaluate_scale.py). The six numerical columns after the mode are mean odd residual, signed worst odd residual and signed worst even contribution at fixed radius, followed by the same at scaled radius. Mode 0 keeps initial motion, 1 scales frequency, 2 performs full scaling and 3 checks the grid symmetry. Run `sh run.sh` then `../../round408/clocks/.venv/bin/python evaluate_scale.py` with R1118 reference files available.
