# Exact discrete gradient test

This is a follow-up to the R262 coarse budget with a 5% smooth integration-by-parts discrepancy. Keep the weak solver and all incident conditions unchanged. Give each bond its endpoint average A of the scalar S, and define the conservative operator G̃=Σⱼ Dⱼ⁻(AⱼS Dⱼ⁺U). Write G=SΔU+∇S·∇U for the original finite-mesh expression including radial interpolation and its derivative convention. Evaluate the residual G−G̃ pointwise. The direct term contains the original G. The conservative operator serves only to analyze it.

For a periodic function q and a coefficient R, skew summation gives

    −Σ R q Dₓq = ½ Σ (Dₓ⁺R) qᵢ qᵢ₊ₓ.

Write m for the W-slab trapezoidal weight, g=DₓU and Fⱼ=AⱼS Dⱼ⁺U. The exact product rule on links gives

    Σ m g G̃ = −Σⱼ (Aⱼm)(Dⱼ⁺g)Fⱼ − Σⱼ (Dⱼ⁺m)(Aⱼg)Fⱼ.

Apply the first identity with q=Dⱼ⁺U in the first sum. This gives a discrete scalar gradient times the product of neighboring wave gradients on X-adjacent links. The second sum is supported on four W faces. Apply the first identity with opposite sign to the UΔS term. Retain Dₓ(u−U) in a separate contribution as before. Thus there are five measured contributions, comprising the distributed gradient, boundary stress, curvature derivative, pointwise residual and higher wave order. They must add to the independently recorded direct term to 10⁻⁷ of the plane angle on each mesh. Expect the residual to shrink as the mesh is refined and the distributed term to account for more than half the angle in the extended gate. This test uses no microscopic results.
