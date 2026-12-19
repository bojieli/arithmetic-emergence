# Test a continuum reduction of the charged slab

R188 used a full five-site transverse quotient with 1/32 spacing and a four-tick microscopic phase. R192 varies the cubic coefficient of a bounded scalar response. Here we derive a one-dimensional set of continuum equations independent of the discrete force evaluators. No coefficients will be fitted. The predictions concern fixed macroscopic length, time and incoming packet shapes, weak coupling through γ² and infinitesimal pulse response.

## Time and space limits

Let qₙ=eₙψₙ with the R150 positive four-periodic factor e=(1,η,η,1). The exact temporal difference after removing the free on-site term, multiplied by eₙ, is the difference of two consecutive fluxes eₙeₙ₊₁(ψₙ₊₁−ψₙ). Over one short temporal cell the flux is constant to leading order. Therefore the effective coefficient on ψ_tt is H_t=1/⟨1/(eₙ eₙ₊₁)⟩. A force containing eₙʲ in normalized units enters the continuum acceleration with factor α_{j+1}=⟨eₙ^{j+1}⟩/H_t after division by ε². In particular c²=α₂(1+K₀), with K₀=.20890894205034952 and h=.2. This limit assumes smooth axial modes and excludes high-frequency aliases.

Transverse motion has period five in X and is uniform in Y. Let χ be the first charged transverse eigenvector with χ₀=1, λ its K₀L₁ eigenvalue. Its fourth and first Laplacians agree. Let m_x=Σ_{j∼x} w |χ_x−U_{xj}χ_j|²/4 be the leading charged bond density, with the four X,Y neighbors and weight K₀. The fourth-edge contribution permutes these neighbors and hence leaves m_x unchanged. Define m̂_k by the five-point discrete Fourier transform with normalization 1/5 and ν_k=2K₀(1−cos(2πk/5)). The three distinct neutral masses correspond to k=0,±1,±2. Denote by L_ν the continuum operator ∂_t²−c² ∂_W²+α₂ν.

## Reduced fields

    L_λ X = 0
    L_νk B_k = α₃ |X|²           k=0,1,2
    L₀ U = 0
    L_λ Y = 2 α₃ λ U X
    L₀ Z = 2 α₃ m̂₀ Re[conj(X)Y]
    L₀ J = −3 α₅ U |X|² Σ_{k=0}^4 |m̂_k|² B_min(k,5−k).

The background coefficient projected onto transverse mode k is m̂_k B_k. The pulse U is uniform transversely. In the cell mean the direct correction V vanishes at leading order. Each transverse divergence sums to zero. A transverse difference of U vanishes, and smooth axial differences in the interaction carry additional powers of ε. For the feedback Y, the transverse eigenvalue multiplies the uniform pulse. For saturation J, the background and density multiply before the cell average. Dropping k=1,2 is a testable approximation. The received correction is γ²(Z+κJ), even under changing the sign of γ. κ=1 for the R188 law and κ=2/3 at this order for tanh.

Use the same initial X as R188 with X_t=−i√(α₂ λ)X. Seed U at t=40 at rest with widths 2,3,4. Other initial fields and their velocities vanish. Evolve the continuum system with a finite-difference solver using its own physical spacing, independent of microscopic ε. Compare to the analytic free pulse split and double the numerical resolution. Use the same unretuned ±5 temporal projection. Compare feedback and saturation delays separately and combined, the gain and the residual. Forecast opposite signs of the width-3 shifts for κ=1 and 2/3. Require each component and each combined delay within 3% of the R188 ε=1/32 perturbative terms after removing the known nonzero V from that reference. Compare also with the total finite-spacing measurements and retain their discrepancies. Require delay changes below .5% under the last numerical refinement. Quantify the fractional error of keeping only the transverse mean of the neutral field.
