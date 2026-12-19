# Direct pulse evolution on two vacuum sequences

The same unit-amplitude bump propagated near .712 in the fixed vacuum and .963 in the vacuum scaled as 10/h. This is a direct nonlinear **axial** simulation with all 125 labels and energy per transverse area. The two sequences differ in dimensionless background amplitude hρ. Both have zero potential energy before adding the pulse. They do not represent simultaneous sectors in one vacuum.

![Both pulses at t=2](pulse.svg)

| h | Vacuum | Right peak speed | Left speed magnitude | Relative field error | Fraction beyond threshold |
|---|---|---:|---:|---:|---:|
| .004 | 1 | .712560 | .712058 | .07207 | 1.77×10⁻¹² |
| .002 | 1 | .712609 | .712348 | .04959 | 5.16×10⁻¹⁶ |
| .001 | 1 | .711524 | .711955 | .01725 | 1.75×10⁻²⁰ |
| .004 | 10/h | .963026 | .963027 | .00183 | .95191 |
| .002 | 10/h | .963141 | .963140 | .00047 | .95048 |
| .001 | 10/h | .963168 | .963168 | .00013 | .94971 |

Initial displacement is max(0,1−(x/.35)²)⁶ at every label, with zero velocity and no microscopic correction. Periodic length 6, final time 2. The continuum target splits this shape equally into left and right copies, translated by twice the [predicted speed](../../round956/nonlinear/report.md). Field error uses the spatial L² norm of the label mean relative to that target. The fraction uses squared mean displacement beyond |x|=.35+2×.71276819+.04. It is not a physical energy fraction. Halving the step at h=.002 shifts each peak speed by less than .0000005.

The fixed-vacuum peak locations vary nonmonotonically. An exploratory centroid using squared mean displacement in |x|>1 gives .712111 and .963171 at h=.001. These checks distinguish the vacuum sequences and leave the limiting fixed-vacuum speed to the analytical argument. They do not simulate the finite-energy 3D packet or prove an exact front at positive spacing.

[Protocol](protocol.md), measurements (`latest.log`), centroids (`center.log`). Run sh launch.sh and then center.py and plot.py using the R408 environment.
