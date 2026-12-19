# Formation without a pinned uniform field in a Cartesian octant

All four runs passed the [specified tests](protocol.md). The stretched initial Gaussian put about 2.79 energy within radius 50. This increased to 11.50–11.52 by time 1500. During 30k–40k the larger aperture retained 79–81% of the supplied energy of 14.

| Run | Mean E50 | Mean E100 | Mean absolute quadrupole | Mean total less E100 |
|---|---:|---:|---:|---:|
| Main | 10.043 | 11.116 | .0488 | .514 |
| Half step | 10.048 | 11.117 | .0485 | .516 |
| Larger box | 10.020 | 11.258 | .0499 | .701 |
| Outgoing only | 10.032 | 11.375 | .0515 | .959 |

Halving the step changed E100 by .0095%. Enlarging the box changed it by 1.27% and removing the sponge changed it by 2.32%. The exterior is more sensitive, and the total uses a Laplacian energy estimator while the aperture uses squared gradients. Their difference includes discretization and boundary terms. The spherical R654 reference has mean E100 of 11.331 sampled every 500. The quadrupole fell from .091 at launch on average, with appreciable oscillation remaining.

The calculation imposed a rotating internal orientation, W uniformity and three spatial reflection planes. The outer faces approximate outgoing radiation. The experiment shows concentration through 40k under these conditions. It cannot establish unrestricted 3D survival. The R673 CPU checks include a dispersive linear comparison. The GPU parity check (`verify.log`) reproduces 31 CPU samples on each of two coarse time grids within printed precision. Full results (`results.log`) · [R673](../../round673/open/report.md)
