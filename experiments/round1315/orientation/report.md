# Cancelling one sum-frequency channel by choosing the launch

Review of sections 1, 6, 7 and 11. The reduced coupling in R1304 changes the force. Can we instead keep the original graph and choose phases that suppress a channel identified by [R1240](../../round1240/ground/report.md)? In the frozen weak-source estimate the largest loss at scale one came from the sum frequency into the band of mass m₂ ≈ .672499. The following cancellation is exact for that quadratic source.

Let ω = exp(2πi/5), X = ωˣ, Y = ωʸ. For each k mod 5 the space of functions ω^(z+ky) v(x+k) carries the same five-dimensional graph Laplacian H/8. In coordinate t = x+k, H has diagonal 4−2cos(2πt/5) and negative unit nearest neighbors. It commutes with the unitary Fourier transform F with positive exponent. Its positive normalized ground vector v obeys Fv=v since the ground eigenvalue is simple and the zeroth Fourier coefficient is positive. The even vector w=(√5−1,−1,−1,−1,−1) satisfies Fw=−w and Hw=(5+√5)w/2 by substitution. The corresponding mass squared is (5+√5)/16. This eigenvalue is simple in this block, as also follows by splitting into the even and odd reflection subspaces.

Define Cₖ = ω^(z+ky) v(x+k) and cₖ = ω^[k(k+1)/2]. Choose the central carrier C = Σₖ cₖ Cₖ/√5 and the ordinary carrier A = (X+Y)/√2. In block k the product AC has profile

    [cₖ ω^(−k) ωᵗ v(t) + cₖ₋₁ v(t−1)] / √10.

Since cₖ₋₁ = cₖ ω^(−k) and F[v(t−1)] = ωᵗ v(t), the bracket is proportional to (I+F) applied to the shifted ground vector. Its projection on w is zero. No other central sector enters the product. The quadratic cross force is a linear combination of AC and its graph Laplacian, so it vanishes in that band too. Replacing Y by ωʲY gives a projected norm proportional to |1−ωʲ|. This supplies controls at identical radial shape, masses and leading weighted energy.

This statement concerns a source in an expansion about the vacuum. It does not remove the second harmonic of A, the difference frequency, or the nonlinear feedback of later harmonics. It gives no guarantee for actual energy flux, charge conservation or timing. [R1316](../../round1316/interference/protocol.md) tests all five phases and three controls in the full equations.

The numerical check (`snapshot.txt`) gave root mean square projection 1.62 × 10⁻¹⁵ for the case 3 product and 1.08 × 10⁻¹⁵ for the quadratic force coefficient with radial factors removed. For the original pair these were .400846 and .302316. The second harmonic still projects with magnitude .707107. Case 4 instead cancels the projected difference-frequency product. See the [complete frozen estimate](../../round1317/radiation/report.md).
