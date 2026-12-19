# Predict the finite-spacing change in delay and slope before R200

R182 coarse recordings and R196 continuum coefficients were inspected. No R200 results were available for this prediction. Use neither as fit data. The spatial mass and temporal factors are those of the R194 continuum reduction. Retain two specific finite-spacing effects, the changed bare speed and the direct smooth neutral interaction. This is a partial approximation. It leaves out finite packet dispersion, anisotropic charged kinetic terms, higher spatial derivatives, variation of the transverse eigenvector and changes in the initial state produced by sampling.

## Derivation

Let Δ denote the ordinary continuum Laplacian, and Δᵢⱼ the oriented difference on a bond in the positive discrete Laplacian. The interaction in the neutral cell mean, linearized in a unit pulse U on the generated background γS, contains

    Σ w [(Sᵢ+Sⱼ) Δᵢⱼ U + (Uᵢ+Uⱼ) Δᵢⱼ S + Δᵢⱼ S Δᵢⱼ U].

For smooth macroscopic fields the two signed neighbors with link length j give −2 j²(hε)²[S ΔU + U ΔS + ∇S·∇U] after summing axes. The weight combination .8·1²+.2·4² equals four. After division by ε² and temporal homogenization, the additional received scalar coefficient V therefore satisfies

    (∂_t²−c²Δ)V = −8 K h² α₃ [S ΔU + U ΔS + ∇S·∇U].

Here S=m̂₀B₀ is the transverse mean of the R196 background. At this order the long-wavelength neutral filter equals one. Take c²=α₂ h²(K+25H), K=K₀ε² and H=1+K₀−K. Update c in the charged and background equations as well. Retain the R194 temporal moments, λ and density coefficients. Use V+Z+J for the original law. The R200 window convention uses c_stub=c/√α₂.

## Predeclared comparisons

Predict the same width-3 signed pair on X and Y averaged over the R200 disks for ε=1,1/2,1/3. The approximation is isotropic, so its predictions are identical for both axes. Freeze the outputs from .1 response mesh before examining the new spacing measurements. Check the mesh change from .2. Use b=0,8,16,24 and W=18,20,22. Give absolute errors and relative errors both for the observables and their changes. For a change, subtract the same quantity at ε=1 in each source separately, using the same physical domain on the microscopic side. Also compare the changes between ε=1/2 and 1/3 at side 104. For changes near zero report errors normalized to the coarse magnitude. Require the sign of the change and less than 30% discrepancy relative to the observed change for the center delay and three off-axis tilts between 1 and 1/2. Compare the absolute values to the 30% target as a distinct criterion. Record discrepancies at other settings without fitting. This test is conditional on the independent R200 validation.
