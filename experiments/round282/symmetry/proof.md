# Exact equality of isolated scalar histories on four lines

Work on the two-dimensional periodic neutral grid in [the design](protocol.md). Time is discrete. Let D denote any signed permutation of the two coordinate axes. Its determinant is +1 for a rotation and −1 for a reflection.

## Initial data

For an integer residue x, let $s(x)$ be its signed representative in $[-N/2,N/2)$, and $o(x)=s(x)$ except that the antipodal value is zero. The square $s^2$ is even and o is odd, including at the antipode. The factor

$$
A(x,w)=o(x)o(w)[s(x)^2-s(w)^2]
$$

changes sign under either axis reflection and under interchange of the two coordinates. Thus $A(Dz)=\det(D)A(z)$. Its multiplier in the initial state depends only on the invariant sum of squares. It follows exactly that $G_+(Dz)=G_+(z)$ for the rotations and $G_+(Dz)=G_-(z)$ for the reflections. The same statement holds on both initial slices. Setting the odd coordinate to zero at the even grid's antipode is needed for exact parity.

## All subsequent times

Every weighted spatial neighbor list at steps 1 and 5 is permuted within itself by D. Its directed-edge difference square, nonlinear weighted difference, linear filter and any pointwise scalar operations therefore commute with the pullback by D. The two-slice recurrence commutes with it, by direct substitution. Induction gives the same symmetry relation between the two isolated states at every tick. This argument needs no differential limit or approximation of the evolving field. All isolated translational sums used here as energies are invariant under the same axis permutations. The difference $V=G_+(t)-G_-(t)$ changes sign under every reflection.

Every point on either coordinate axis or either diagonal is fixed by a reflection. Consequently V vanishes exactly on each of those four lines, at every integer time. In particular the scalar and all its temporal differences at the center are identical. For a centered spatial stencil whose weights are invariant under at least one such reflection, the weighted sum of V vanishes as well. A product of ordinary one-dimensional centered derivative stencils with orders i and j is invariant under one axis reflection whenever either order is even. Through order three the remaining case is the mixed derivative with i=j=1. Its weight is invariant under exchange of axes when the same first-derivative stencil is used on both. Thus all ten centered product stencils through third order agree, as do their temporal histories. The statement includes both diagonal and mixed Hessian components.

The standalone integer check in certify.py enumerates the odd/even coordinate identities at every residue, confirms each transformation preserves the directed stencils, verifies the four fixed lines and identifies an explicit reflection for each standard centered derivative up to third order. The proof concerns exact lattice arithmetic. The GPU measurements of symmetry error at recorded times are separate floating-point diagnostics.

## Consequence for a predictor

Give any predictor the entire isolated center history with these centered derivatives and the isolated global energies. Give it the same known incoming packet settings in both cases. These predictor inputs are equal by the result above. For response histories separated by D in peak norm, the triangle inequality requires an error of at least D/2 in one case. An actual separation is measured numerically, so that numerical conclusion is distinct from the exact symmetry theorem. This result does not cover a predictor given a signed fourth spatial derivative, off-line spatial samples or data from the combined initial state. The underlying dynamics remain explicitly local.
