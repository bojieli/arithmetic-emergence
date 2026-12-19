# Why the affine rule suppresses direct carrier leakage

This follow-up was motivated by the R121 affine probe measurements. It concerns the R118 edge law with the R119 affine force increment on trajectories inside the unit residual neighborhoods. Let r label a nonzero counter harmonic, and aᵣ denote the Fourier coefficient of the real residual, projected with exp(−2πirz/p)/p. For odd p only one of r and p−r need be retained. A neighbor j observed from site i shifts the counter by θᵢⱼ measured in radians. The transported neighbor coefficient is exp(irθᵢⱼ) aᵣ,ⱼ.

Write v = w+S and Mᵢ(v) = ½ Σⱼ cᵢⱼ (vᵢ−vⱼ)², with the shifted counter understood. The counter mean of M is

P Mᵢ = ½ Σⱼ cᵢⱼ [(Sᵢ−Sⱼ)² + 2 Σᵣ |aᵣ,ᵢ − exp(irθᵢⱼ) aᵣ,ⱼ|²].

Thus the mean force is invariant under an independent constant phase of each harmonic. For a fixed neutral history S and b=b(S), the exact charged update is linear in each harmonic,

δ² aᵣ,ᵢ = f′ₙ aᵣ,ᵢ + Σⱼ cᵢⱼ [1−γ(bᵢ+bⱼ)] [exp(irθᵢⱼ) aᵣ,ⱼ − aᵣ,ᵢ].

The charged part of a pure r=1 source can never generate r=2 by itself. Nonlinear communication through the neutral sector remains possible. This symmetry applies to the polynomial and affine continuation. In the restricted piecewise model it only compares states which remain inside the permitted neighborhoods.

Set ρᵣ,ₙ(i) = −Im[conj(aᵣ,ₙ(i)) aᵣ,ₙ₊₁(i)]/dt. The local flux on i → j is cᵢⱼ [1−γ(bᵢ+bⱼ)] Im[conj(aᵣ,ₙ(i)) exp(irθᵢⱼ) aᵣ,ₙ(j)]. Multiplying the update by the conjugate field and taking the imaginary part gives

ρᵣ,ₙ(i) − ρᵣ,ₙ₋₁(i) = −dt Σⱼ fluxᵣ,ₙ(i,j).

Reversing an edge conjugates the complex product and preserves the real weight. Summing over the torus therefore gives exact conservation for each harmonic. This is a signed charge and can vanish. It is not a positive local mass.

Validate direct real-space force evaluation against the reduced harmonic relation and test rotation covariance, pointwise continuity and global conservation independently in mixed data at p=5 and 9. Use nontrivial twists on both stride lengths. Require absolute residuals below 10⁻¹⁰, reject runs leaving the local tube, and compare with a full logarithmic force as a negative control. This is an algebra check, separate from the R121 phase test.
