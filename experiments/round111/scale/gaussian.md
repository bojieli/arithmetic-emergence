# Independent continuum prediction for the scaled launch

Added while the first N1300 run was still evolving and before viewing its field measurements. R109 and R110 results were known. Predict the wide-packet response without using the measured tangent trajectory or any field normalization from the GPU.

Approximate the squared envelope by a normalized isotropic Gaussian of width w(τ) = s sqrt(1 + (βτ/s²)²) using β = ω″(0) along W. Neglect tapering, variation of the cell over envelope momenta and nonlinear reshaping. Compute the leading total strength directly from the unmodulated magnetic-cell eigenvalue λ, supplied amplitude A, mean squared cell coefficient and four-phase Floquet factor Fₙ at rest.

J₀ = .001 λ A² mean(cell²) π^(3/2) s³ Σ eₙ |Fₙ|² / (2 Σ eₙ²).

This omits finite-width spatial-gradient energy, expected to matter more for narrower packets. The normalization uses the mean over counter values of a squared real harmonic. The assumed wave equation is (∂ₜ² − c²∇²) φ = J₀ exp(−r²/w²)/(π^(3/2) w³), with zero initial field and velocity. Angular integration of its retarded Green function yields

φ(r,t) = J₀/(4π^(3/2)c r) ∫₀ᵗ [exp(−(r−c(t−τ))²/w(τ)²) − exp(−(r+c(t−τ))²/w(τ)²)] / w(τ) dτ.

Use temporal centers .2(k−3.5) and the same r ± 1 central derivative as the filtered field. Evaluate each scheduled primary window and all axes in the three N1300/N1360 launches. Compare to the full γ=.001 field. Expect aggregate RMS relative discrepancy below 5% for potential and 8% for gradient at width 24. Report whether it improves on the static point comparison at the same J₀, with no requirement to outperform. Verify numerical quadrature by doubling the count of midpoint panels. Apply the same formulas retrospectively to R109 wide700 and R110 lower and equalE. The latter comparisons are diagnostics only.
