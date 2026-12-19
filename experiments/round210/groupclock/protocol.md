# Does averaging all five magnetic translates restore a universal clock rate?

R208 gave different one-way elapsed times for individual translated charged modes in a prescribed neutral field, and exact equality of their group means at first order. The equality follows from a permutation of the transverse field. It need not survive the response of the charged state to the field. Here we keep the same external histories, initial conditions, frequencies, supports and timing conventions. This tests nonlinear response to a prescribed field proportional to γ. It omits back-reaction of the clocks and corrections to the source itself.

## Dynamics

Write p=γ², and let S be the R208 external profile divided by γ. With α_j=⟨e⁽ʲ⁾⟩/H_t, the finite-amplitude continuum clock equation is

    q″ = −α₂ L q + p V(p) q,
    V(p) = B_D(⟨e³ S/√(1+p e² S²)⟩/H_t, ·).

The link operator B_D adds the two endpoint weights and multiplies the covariant difference. Both first and fourth steps give the same transverse operator. Take all five translates, both r=1,2, and γ=.016,.032,.064,.128,.256. In the clock-centered basis the translated drive uses S_{x+ℓ}. Compare the full generated profile, the generated mean only, a constant .003 control and zero. The full numerical integration uses q=q₀+p y with q₀=χ exp(−iωt), and integrates y under the exact drive V(p)(q₀+p y). This removes vacuum time-stepping drift.

## Expansion and mechanism

Write q=q₀+p q₁+p² q₂+… and Π for projection on χ. Evolve q₁ driven by V(0)q₀. Split the q₂ forcing into

    V(0)Πq₁,     V(0)(1−Π)q₁,     V′(0)q₀=−α₅ B_D(S³,q₀)/2.

These are the response remaining in the chosen charged eigenvector, the return from the other transverse eigenvectors and the explicit change in the scalar law. With z the projected positive-frequency amplitude divided by its free value, age shift equals −Im log z/ω. The second coefficient depends on z₂−z₁²/2. Test the average of individual phases and the phase of the averaged complex amplitude separately. These coincide at first order, and at second order if z₁ is purely imaginary.

## Predictions

For the one-way age between 40 and 40+40/c and half the interval to 40+80/c, compare the group means of the two harmonics. Require the first-order difference, and the explicit saturation contribution to their second-order difference, to vanish within 10⁻⁸ of their respective common scales. Predict a nonzero second-order difference in the complete generated field, i.e. a γ⁴ residual. Identify the contribution of each term and whether a similar effect already occurs in a uniform field. The orthogonal contribution should vanish in the uniform controls. Test the leading formula against the exact numerical results at γ=.032 and .064 to 1% relative if the predicted residual is above 10⁻¹⁴ in elapsed time. Compare the final two radial and temporal meshes at 1% relative precision. Report small residuals below threshold and any unresolved precision. Verify the R208 leading term without using its measured values to prepare the clock.
