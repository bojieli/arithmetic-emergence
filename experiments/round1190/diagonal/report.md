# A diagonal wave can outrun every axial wave

At exchange rate r=Ωh=.5 and background slope .5 on each axis, the long-wave speed is .974679. Waves varying in only one coordinate have a maximum speed of .974679. A wave varying equally in all three coordinates reaches 1.004710. Two localized packets independently achieved .99819 and 1.00084. The maximum here is for the linear principal system of the compensated model. Equal slope on each axis makes the total slope √3 times its value on one axis.

## Why the diagonal wins

Take the [one-dimensional energy](../../round1188/front/report.md) and repeat the bond terms independently on n spatial axes. For one internal eigenvalue μ and common axial slope s write a=s²μ, Gᵢ=exp(ikᵢ)−1, dᵢ=|Gᵢ| and D²=Σdᵢ². The spatial field couples to just the oscillator combination parallel to G. The orthogonal combinations oscillate at r and have zero group speed. The two remaining frequencies are the [one-dimensional functions](../../round1188/front/bands.py) W± of D,

    W±(D,r) = (√((cD+r)²+aD²) ± √((cD−r)²+aD²))/2.

For D>0 the group speed squared is

    (∂D W±)² (1 − Σdᵢ⁴/(4D²)) ≤ (∂D W±)² (1 − D²/(4n)).

Equality occurs when all dᵢ are equal. For a fixed D this is feasible throughout its allowed range. Write D=√n d. Homogeneity gives W±(√n d,r)=√n W±(d,r/√n). The maximum speed on n axes is therefore exactly the one-dimensional maximum with rate divided by √n. The critical rate scales as √n for fixed per-axis strain. The same formula for fewer active axes gives the best speed among waves constant in the remaining directions. It need not bound individual coordinate projections of general wave velocities. For μ=0 the uncoupled neutral wave has maximum c and the independent oscillators are stationary.

## Simulation and controls

| Active axes | Rate threshold at s=.5 | Upper branch maximum at r=.5 | Threshold at s=.5/√3 |
|---|---:|---:|---:|
| 1 | .378283 | .930725 | .202437 |
| 2 | .534972 | .983176 | .286289 |
| 3 | .655205 | 1.004710 | .350631 |

The acoustic maximum stays at c=√.95 for all rows. Holding the full three-dimensional slope magnitude at .5 while sharing it equally reduces the critical rate to .350631. At r=.5 the faster packet then disappears. Holding a total slope fixed and varying its orientation is a different experiment, studied in [R1191](../../round1191/oblique/protocol.md).

The numerical maxima (`maxima.log`) cover all 13 positive eigenvalues. The largest difference between predicted gradients and central finite differences of the independent four-coordinate stiffness eigenfrequencies was 4.73 × 10⁻¹⁰. These checks use nondegenerate evaluation points. For the relation between branch speeds and the exponential exterior bound, including crossings, see [R1192](../../round1192/exterior/report.md).

The packet experiment (`packet.log`) uses 192³ periodic sites, a Gaussian centered on the fastest diagonal carrier, and the conjugate half needed for real fields. We computed field and edge variables by inverse Fourier transform at lattice times 0 and 70. The energy centroid projected onto the diagonal gives .998188 for initial width 10 and 1.000840 for width 13. The outermost region |jᵢ|>90 held less than 1.5 × 10⁻⁷ of total energy per axis, with relative energy drift below 10⁻¹². These finite packets have a spread of wave numbers. Both passed the [forecast](protocol.md).

Run maxima.py and packet.py with the R408 Python environment. The dense arrays are temporary. No GPU required.
