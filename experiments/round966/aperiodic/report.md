# A smooth pulse cannot identify the walk

All three graph walks pass the [1% criterion](protocol.md) by 6000 sites. So does the independent uniform vertex control. At fixed vacuum 1, a stationary compact neutral bump with unit peak splits into lobes. The table gives their combined displacement centroid divided by elapsed time. The estimator uses the square of the label-mean field in |x|>1. All sites evolve the nonlinear equations on 125 labels. No correctors or specially prepared initial velocities are supplied.

| Starting counters | 1500 sites | 3000 | 6000 | Field error at 6000 |
|---|---:|---:|---:|---:|
| All zero | .714200 | .713019 | .712691 | 2.53% |
| Independent, seed 37 | .713089 | .712868 | .712704 | 1.31% |
| Independent, seed 71 | .713117 | .712815 | .712705 | 1.37% |
| Independent vertices | .713077 | .712947 | .712836 | 2.29% |

The reference speed is .712768190. Error is relative spatial L² difference from the two translated continuum lobes. Halving dt at 3000 changes each bulk speed by less than .0000012. Outside .35+2c+.04 the squared-mean fraction is below 10⁻¹⁵ for every finest-grid run. This fraction is not the energy. All measured peaks and controls (`latest.log`).

An exploratory coefficient check (`spread.log`) uses the harmonic mean of each label's stiffness along the entire written prefix. At 262144 sites the range of the 125 square roots relative to c is 79–108 ppm for the three walks and 3640 ppm for the independent sample. Counts across vertices differ by at most five for these walks versus 242 for that control. These examples illustrate how rapidly the walks balance the coefficients. A single random control cannot estimate the distribution of that statistic. Neither this coefficient range nor a pulse centroid bounds high-frequency propagation.

The all-frequency argument in [R962](../../round962/rotor/report.md) uses extra information about the order of visits in the zero-counter case. The random vertex control lacks the primitive-step condition. The two offset seeds do satisfy the primitive-step condition but need not share the exact return words. The simulation is axial with a periodic seam. It tests finite-time bulk propagation only.

Run sh launch.sh and then spread.py with the R408 environment.
