# Why the five-site operator can carry a transverse modulation

This is an exploratory explanation of the localization study. It uses the chosen geometry, hop strengths and time update. It gives a formal continuum limit and a separate numerical check on the spatial operator.

## Which terms survive refinement?

Write a site as three integer coordinates i,j,k and a residue r modulo five. Let s = (i mod 5, j mod 5, k mod 5, r). There are 625 possible labels. Suppose each label has an envelope U_s(t,x) sampled at physical positions x = h(i,j,k), with h = H/5. A long hop advances five micro-sites in one direction. Five Y steps change the residue by 5i, which is zero modulo five. All long hops preserve s exactly. On smooth envelopes their combined spatial action is

    Σ_a [U_s(x+H e_a) + U_s(x−H e_a) − 2 U_s(x)] / H²
        = Δ U_s(x) + (H²/12) Σ_a ∂_a⁴ U_s(x) + O(H⁴).

Short hops instead take s to labels s_a⁺ and s_a⁻. Their coefficient κ stays fixed as h shrinks, so their sum is

    κ Σ_a [U_(s_a⁺)(x) + U_(s_a⁻)(x) − 2 U_s(x)]
      + κ h Σ_a [∂_a U_(s_a⁺)(x) − ∂_a U_(s_a⁻)(x)] + O(h²).

The first term acts on the finite label space at a single physical point. The second can be nonzero. There is no general second-order error claim for every field. At leading order the putative continuum equations are

    ∂_t² U_s = Δ U_s + κ (Δ_internal U)_s − U_s + 0.1 U_s log U_s²,

with the logarithmic product defined as zero at zero and the same numerical floor if retained. The common principal wave speed is supplied by the long bonds. The arithmetic information enters a local set of coupled internal equations in this limit. The model prescribes space, a time parameter and a second-order law throughout. This reasoning uses smoothness and does not prove nonlinear convergence, especially near zeros.

## A separate check using the first internal harmonic

Consider only the negative spatial difference operator, excluding the local nonlinear force. For residues varying as exp(2πir/5), write a Bloch wave with physical wave vector q and a five-periodic factor g_i. Put K=hq and B=2π/5. The short positive operator divided by κ acts on the cell as

    [6−2 cos K_w−2 cos(K_y+B i)] g_i
          − exp(iK_x)g_(i+1) − exp(−iK_x)g_(i−1).

The long positive operator adds the scalar 4 Σ_a sin²(H q_a/2) / H². The ground eigenvalue of the short cell at K=0 is 1.03355201086. Direct diagonalization by shifted power iteration at positive and negative K, with residual below 10⁻¹², gives

    λ(K) ≈ 1.03355201 + 0.18504945 (K_x² + K_y²) + K_w²

at small K. The estimates use centered differences at .01, .005 and .0025 with extrapolation in the squared step. The W coefficient is independently checked against 4 sin²(K_w/2). The measured X and Y coefficients agree to the reported precision.

Hence the internal spatial gap contribution κλ(0) ≈ 0.258388 persists. Meanwhile the coefficients of q_x² and q_w² in the full spatial operator are 1 + 0.18504945 κh² and 1 + κh². Their difference falls from 0.008150 to 0.002037 on halving H from 1 to 0.5. This explains how the chosen rule permits a finite internal splitting alongside decreasing directional bias in its gradient terms. These are coefficients of a spatial operator. They do not equal the measured clock frequencies or the velocities of the nonlinear wave packets.

Run python3 symbol.py to regenerate symbol.json.
