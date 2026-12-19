# First finite-speed phase correction in a moving Floquet basis

At fixed refinement let d_a=exp(−iθ_a) be the eigenvalues of the four-tick transfer at path parameter φ. Include all ten temporal and spatial eigenvectors, with θ signed. Write the matrix of right eigenvectors as R and its inverse as L. For an eigenvector of spatial band j and temporal ratio ζ_a, take R_a=(v_j, ζ_a v_j). The left row L_a acts by the endpoint formula in README.md. With the Hermitian form

    [u,v] = (⟨u_x,v_p⟩−⟨u_p,v_x⟩)/(2i),

the eigenstates are orthogonal and g_a=[R_a,R_a]=Im ζ_a is signed. Use a smooth local gauge, closing the phase or tracking the seam. Then A=L ∂φ R satisfies A_ab A_ba = −(g_b/g_a)|A_ba|² for b≠a, by differentiation of orthogonality.

With step δ=2π/M, the single-block map in the moving basis is

    L(φ+δ) R(φ) diag(d)
       = [I−δ A+δ²(A²−∂φ A)/2+O(δ³)] diag(d).

For a branch a, seeking a smoothly transported amplitude with mode b relative amplitude δ u_b gives

    u_b = −A_ba / (1−d_b/d_a).

Substitute into the diagonal amplitude update, expand its logarithm, and subtract log d_a. The remaining term is

    −δ A_aa + δ²[−(∂φ A_aa)/2
       + Σ_{b≠a} A_ab A_ba (1+d_b/d_a)/(2(1−d_b/d_a))] + O(δ³).

The total derivative integrates to zero in a closed smooth gauge. The leading diagonal term is the geometric transport. Since (1+exp(−iχ))/(1−exp(−iχ))=−i cot(χ/2), the extra angle through order 1/M is

    C_a/M = (2π)²/(2M) mean_φ Σ_{b≠a}
              (g_b/g_a) |A_ba|² cot((θ_b−θ_a)/2).

Path reversal changes the sign of the derivative in A but preserves the squared magnitudes and angle differences at the same point. This term therefore cancels in the two-orientation ratio. Starting precisely in the bare branch rather than its O(δ) corrected vector introduces a transient in the other modes. At fixed nonzero gaps the transient feeds back into the recorded branch at O(δ²), since each coupling supplies another δ and nonstationary sums of products of unit phases are bounded by discrete summation by parts. This estimate assumes a fixed smooth loop with isolated unit-circle multipliers separated uniformly along it, a bounded eigenbasis, and slow stepping. The constants are gap-dependent. No error bound uniform in n is claimed.

## Computation without differencing eigenvector gauges

For distinct spatial bands a and b the left-right derivative is

    A_ba = [(ζ_a−conj ζ_b)/(ζ_b−conj ζ_b)]
             ⟨v_b,(∂φ D)v_a⟩/(σ_a−σ_b),

where D is the five-site Hermitian spatial matrix and σ its eigenvalue. The identity part of the spatial operator changes frequencies only. For the opposite temporal sign of the same spatial band, A_ba = (∂φ ζ_a)/(ζ_b−conj ζ_b). The code differentiates the four real transfer factors with respect to the spatial eigenvalue, and obtains its path derivative by the Hermitian eigenvalue formula. finite.cpp evaluates the expression by periodic quadrature. The maximum absolute discrepancy in C between 2048 and 8192 samples was below 1.61×10⁻⁸ on the circle and retraced panel and 1.68×10⁻⁹ on the ellipse. These calculations do not use the propagated endpoint phases.
