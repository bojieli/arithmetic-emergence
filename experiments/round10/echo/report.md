# Arithmetic in the time derivatives of one Hamiltonian field

At each vertex use a complex number ψ, unit spacing and the Hamiltonian
$$
H=\sum_{\{x,y\}}|\psi_x-\psi_y|^2+\frac12\sum_x(|\psi_x|^2-1)^2.
$$
Edges are unordered. With the canonical complex bracket $i\dot\psi_x=\partial H/\partial\bar\psi_x$, differentiation gives the common rule. Taking the real part in the chain rule gives zero energy derivative for any finite closed system, or fixed exterior with boundary edges included. The generator and time parameter are supplied. Global phase symmetry also conserves the squared norm on finite closed graphs.

Linearize about ψ = 1 with perturbation u + iv. Write $L=-\Delta$. Then $\dot u=L v$ and $\dot v=-(L+2)u$. Begin with a real impulse. Its nth derivative at zero is the product of alternating L+2 and L starting with L+2, times $(-i)^n$. Compute the real integer product before this phase. Discard vertices whose base Manhattan distance exceeds the number of steps remaining. They cannot contribute to the final return or any earlier return.

The first difference from the unwrapped response needs at least one closed base walk with nonzero signed area a multiple of p. Stationary factors cannot reduce the number of edges. Thus the same area argument as for discrete echoes gives $n=2\lceil2\sqrt p\rceil$. The comparison period 257 behaves as unwrapped through order 16 since the maximum area is 16. For p = 12 both derivatives agree through order 13. At 14 there are 56 extra paths, each carrying phase −1. The corresponding coefficient in the real response is −56/14!. Checks for periods 10 through 16 change only the graph to test specificity. The main model uses 12. With continuous time this is a derivative order, not a discrete arrival time. Inferring such derivatives from noisy data is a different problem.
