# R591 — Neutral and charged controls for the native nonlinearity

The proposed neutral dilation is exactly isospectral on both 125 and 625 fields. It preserves the primitive graph permutations and every nonzero counter sector, yet **the lightest band alone distinguishes it at quadratic order**. A stronger charged control preserves the full force on every lightest-band preparation as well as the neutral dynamics. For that control a subsequent fourth time derivative can distinguish the laws.

## Exact status of the neutral comparator

Write Δ_U=2I−U−Uᵀ for right steps, M=(Δ_X+Δ_Y+Δ_W)/8, omitting W on the 125 cell, and P for the average over the five central Z shifts. The control is

    C=M+P(Δ_(X²)+Δ_(Y²)−Δ_X−Δ_Y)/8.

On P it replaces the two planar steps by double steps. Elsewhere it agrees with M. With U acting by evaluation at (2x,2y,z,w), Q=I−P+PU is orthogonal, fixes 1 and satisfies CQ=QM. All primitive sign reversals, X–Y interchange with induced counter transformation, left translations and W reflection preserve C. These include all [R442](../../round442/review/report.md) graph symmetries. For K=M or C the orig law V=⟨f²,Kf²⟩/8 is nonnegative, has identical sign vacua and has Hessian K at 1. The field square does not intertwine with Q. Single-site linear return kernels coincide by homogeneity and complete isospectrality. Full multi-label linear responses need not coincide.

The control cannot have only positive springs. Indeed for any change D=PDP, every row is constant over each set of five target z copies. The native graph leaves at least one off-diagonal zero in each such set. Requiring M+D to have nonpositive off-diagonal entries forces D≤0 entrywise, and D1=0 forces D=0. This excludes even dense positive weights for changes confined to P. It also applies to changes that depend on W.

## First signature

In the notation of [R587](../../round587/control/report.md) use cell-average orthonormal bands and T(i,j,l)=Σ |⟨uv,r⟩|² over all u,v,r basis elements of bands i,j,l. For the force Hessian multiply by (λᵢ+λⱼ+λₗ)². This intensity is independent of basis choices, including inside accidental degeneracies. The incoming lightest band has dimension ten and identical projector under all controls below.

| Output λ | Native T(1,1,l) | Dilation | Diagonal-only swap |
|---|---:|---:|---:|
| .17274575 | 51.540159 | 36.641435 | 51.540159 |
| .34549150 | 9.262707 | .054789 | .054789 |
| .45225425 | 7.100810 | 21.999534 | 7.100810 |
| .90450850 | .054789 | 9.262707 | 9.262707 |

The remaining entries agree. In particular the charged part at .17274575 stays unchanged. The neutral contribution there drops from 21.999534 to 7.100810. The numbers agree across both sizes since the inputs have zero W frequency. They measure spectral overlap, without asserting dynamical emission power.

For a fixed real lightest vector u, prepare f=1+εu at rest. The control minus native initial acceleration is exactly

    −ε²(1+εu)(C−M)u²/2.

The central-neutral intensity comes from opposite incoming charges. Some choices of u may miss a particular shell. For u the unit RMS lightest projector column at the identity, the RMS acceleration change at ε=1/16 divided by ε² is .207877. A more local alternative prepares f=1+e₀. The change in the single-site sixth derivative at zero time is −.0675, from the row-cube increase 30000/200³ and the R587 formula. Orders two and four agree.

## All neutral swaps in the 125 cell

On the neutral plane, translations diagonalize any homogeneous operator. Under signed planar permutations there are four nontrivial four-point frequency shells (1,0), (1,1), (2,0), (2,2) and one eight-point shell (1,2), where each representative denotes its entire orbit. Their eigenvalues are r,2r,s,2s,r+s respectively, with r=(5−√5)/16 and s=(5+√5)/16. Holding the charged action fixed, the eight-point shell must stay put by multiplicity. The sole freedom under these symmetries is permutation of the other four eigenvalues. All 23 nonidentity permutations are signed. Each changes the first-pair intensities since the four neutral weights displayed above are distinct.

Dilation exchanges both axial and diagonal shells. Exchanging just the diagonal pair adds (2s−2r)(Π₁₁−Π₂₂) to M, keeping every spectral projector strictly below .34549150. This control and dilation have coefficients in units of 1/200. Both lift to 625 fields by identity in w. The enumeration does not classify controls that depend on W.

## A stricter control beyond neutral changes

Take the planar operator M₀=M−Δ_W/8. In its charge ±1 sectors exchange only the highest two levels a=.66855175005 and b=.86276412907 from [R438](../../round438/closedform/report.md). Let Pₐ,Pᵦ be their projectors restricted to that charge pair. Set

    R=M+(b−a)(Pₐ−Pᵦ).

This preserves the primitive graph symmetries and the total spectrum because the projectors have equal rank, with identical action on all W copies. The charged ±2 and neutral operators are unchanged. Every projector below a is preserved. The row cube differs by .00107692, excluding site relabeling. This is another signed PSD comparator. No short-range realization is asserted.

For any lightest u the square u² has charges 0,±2, hence (R−M)(1+εu)² vanishes exactly. Consequently the entire vector acceleration, including cubic terms, agrees at preparation. The subsequent dynamics need not agree. Let g=f M(f²)/2. For zero velocity the difference in fourth time derivative is f(R−M)(fg). Its terms through ε² vanish by the same charge test and the unchanged lightest subspace. For the normalized projector column the RMS fourth derivative change is .090578 at ε=1 and .052756 times ε³ at ε=1/16. Numerically all T(1,1,l) entries agree within 1.2×10⁻¹². Mixing the first and second bands instead changes T(1,2,a) from .927841 to .239847 and reverses those values at b.

Run sh replay.sh for the CPU [tests](test.py) and results (`results.txt`). The reported differences use force derivatives at initial preparation. They provide controls for dynamic tests without relying on a time integrator or fitted trajectory.
