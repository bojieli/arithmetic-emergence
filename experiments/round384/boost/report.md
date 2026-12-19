# How much spacetime symmetry follows from the stencil?

With the sign convention in protocol.md the R=8,16,32 nested defects are 0.169068, 0.0166973, 0.00123006 on the first profile. The two-boost defect falls from 0.0456814 to 0.00030476. At fixed R=8 reducing h from 1 to 1/4 gives 0.00140092 for the nested test. These are equal-time scalar tests. Local gradient relative errors for the nested identity at R=32 are 0.00332 and 0.00213 for q and p. Removing the arithmetic loop still gives 0.00693 and 0.00213. With the gradient applied to F instead of q the nested scalar defect stays large. See results.txt, twist.txt and local.txt. The local check uses two separate evaluations of the bracket gradient at opposite offsets, with shape and step checks. An earlier version unpacking one evaluation was discarded.

## Why convergence is expected

On each residue class write the signed displacements as d=(1,−4,6,−9,11,−14,16). All have residue one. The integer weights in test.py sum to 78125 and their moments of order one through six vanish exactly. Thus the forward operator on a smooth envelope has multiplier Σ a_j exp(i d_j h k)/78125 = 1 + O((hk)^7) multiplying a residue shift. The transpose has the opposite shift. At fixed wavelength M approaches a local matrix M₀. Meanwhile each axis contributes [4 sin²(5hk/2)/25 + 16 sin⁴(5hk/2)/300]/h² to G, giving k² + O(h⁴ k⁶).

For fixed smooth profiles away from boundaries the leading Hamiltonian density is therefore

    (|p|² + |∇q|² + F(q)ᵀ M₀ F(q))/2.

The same kinetic and gradient coefficients for all components permit a common relativistic scalar field limit with a local potential. The loop changes the potential. It is unnecessary for this mechanism. Substituting F(q) in the gradient introduces a field-dependent multiplier (1+q)² without the matching kinetic term. That control preserves the vacuum linearization while changing the nonlinear symmetry. No estimate here ensures uniform smoothness under time evolution. The fixed-spacing, increasing-width measurements change the prepared state and must be distinguished from refinement.
