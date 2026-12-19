# Why the upper band moves outward and when it drops out

**The direction of adiabatic acceleration is fixed by the curvature of the spatial band and the sign of the interaction on that band.** A nonnegative coupling to a single smooth scalar therefore gives opposing responses for the two resting carriers in R124. Under refinement the upper carrier also acquires an unbounded physical frequency. These statements concern different choices of physical sector.

## A conditional result for an isolated carrier

Take one simple spatial mode χ of the bare positive Laplacian L and write λ(p) for its eigenvalue at physical axial momentum p. The frequency is ω = θ/(4hε) with h=.2 and four-tick advance θ. Let d = χ*Dχ/(χ*χ) for the interaction Laplacian D, which need not commute with L. The charged carrier solves

aₙ₊₁ = [2+h²(f′ₙ−λ)] aₙ − aₙ₋₁,    a₀=1,    aₙ₊₄=exp(−iθ) aₙ.

Write I = Im(a₋₁), the conserved Wronskian in this normalization. Assume a nondegenerate unit-circle mode away from a band collision, I ≠ 0. For a weak scalar displacement ε eₙ Φ with eₙ positive and of unit temporal mean, the effective first-order eigenvalue change on tick n is −2γ d eₙ Φ. Multiplying the differentiated recurrence by the conjugate free solution, subtracting the conjugate free recurrence times the variation and summing over four updates gives

2I δθ = h² Σₙ |aₙ|² δλₙ.

Spatial projection onto the unperturbed mode removes the off-diagonal corrections at first order. Thus, with brackets denoting the temporal mean,

ωλ = h ⟨|a|²⟩/(2ε I),    ωΦ = −γ h d ⟨e|a|²⟩/(ε I).

For an isolated wave packet in a slowly varying, static external field use ray equations Ẇ = ωp, ṗ = −ωΦ ∂WΦ. At a symmetric rest momentum λp = 0 and Ẇ = 0, so

d²W/dt² = −ωpp ωΦ ∂WΦ = [γ h² d λpp ⟨|a|²⟩⟨e|a|²⟩/(2 ε² I²)] ∂WΦ.

All factors apart from γ, d and λpp have fixed positive sign. For the full and blended laws γ > 0 and d > 0 on the tested charged carriers. The checkerboard spatial shift reverses the curvature of the bare operator, since both vacuum link lengths are odd. The conjugate temporal mode reverses both frequency derivatives, leaving their product unchanged. Adding a fixed reciprocal frequency does not change either derivative.

This argument assumes the local ray description. R124 and R126 instead integrate finite Gaussian packets launched suddenly into a dynamical scalar. Their detailed transients require the full packet calculation. Neither argument rules out strongly mixed bands, nonlinear bound objects or other fields.

## Why changing the sign of a coupling is insufficient for identical packets

Consider also a static weak scalar with a positive Green function decreasing radially and a packet with positive action. Suppose the scalar source is the derivative of that same packet Hamiltonian with respect to the scalar, with sign −ωΦ times action as in R129/active. Then an identical second packet has axial acceleration proportional to ωpp (ωΦ)² times the inward derivative magnitude. Changing the sign of ωΦ on both packets leaves their mutual acceleration unchanged. A negative-curvature branch with positive action would still have an outward response. This is a conditional reciprocity statement. It requires a common scalar, an isolated carrier, positive action and an unscreened static response. The measured pairs in R124 and R126 have different counter harmonics.

## Energy and band mixing

A negative spatial curvature does not imply a negative quadratic energy. For a real free mode write z = (a₀,a₋₁) with complex components, and use the real basis B = [Re z, Im z]. The four-tick transfer in this basis is a rotation. Consequently the real quadratic form with matrix

[ω I/(2h)] (B⁻¹)ᵀ B⁻¹

at ε=1 is invariant under the four-tick free transfer. Its scale is chosen to give the action normalization. All tested free resting carriers had I > 0. The minimum matrix eigenvalue was .05425 and the maximum relative invariance error 6.08 × 10⁻¹⁵. This gives one positive stroboscopic invariant. It does not select a unique nonlinear energy or prove conservation at each elementary update.

The spectral calculation used the full ten-dimensional complex transfer for each five-site magnetic cell. The grid comprised 672 choices of harmonic, band, law, axis, momentum and applied bias. Of these 168 were rest tests, including repetitions of each rest state for the three curvature directions. The absolute biases were 0, .03, .3 and 1, with both signs when nonzero. No rest sign reversed. At zero field the maximum relative scalar derivative discrepancy was 5.02 × 10⁻⁷. The independent W curvature discrepancy was 1.25 × 10⁻⁶. Halving the finite-difference step changed the acceleration coefficient by at most 5.26 × 10⁻⁶ relative.

The largest unit-circle discrepancy was 8.22 × 10⁻¹⁵. The nearest other transfer eigenvalue was at least .0213 away in the complex plane. At nonzero momenta .1, .3 and .6, the operator commutator reached .0439 in Frobenius norm. The fraction of the selected eigenmode's first-slice squared spatial norm outside the original spatial state remained below 7.15 × 10⁻⁹. The largest discrepancy in field-induced frequency shift relative to a one-mode calculation was below 9.66 × 10⁻⁶. These tests address mixing in a uniform static bias, with its periodic microscopic waveform. They do not measure transition probabilities across a rapidly varying field.

## What changes with resolution?

Set K = K₀ ε², H = 1+K₀−K, K₀=.20890894205 and c²=h²(K+25H). The W curvature is ±2ε²c². Inserting this into the response gives the quantity in refine.md. For the lower branch λ = λ₀ ε². If T is the real four-tick transfer, then θ²/λ tends to −∂λ tr T at zero and I²/λ tends to −∂λ tr T divided by T₁₂². The upper branch instead tends to λ=C=12(1+K₀), where I remains finite. The resulting limits of acceleration divided by γ c² ∂WΦ are

- +1.00001545 on either lower harmonic for either law.
- −1.467701 for the upper carrier with the full-edge law.
- −0.189797 ε² and −0.185379 ε² to leading order for the blended upper harmonics one and two respectively.

At ε=1/1024 the largest relative discrepancy from these predictions was 1.03 × 10⁻⁶. The lower frequencies approached .46467 and .53732. For both upper branches εω approached 3.909555. Because θ tends to a nonzero value below π, the minimum absolute frequency over all four-tick aliases (±θ+2πm)/(4hε) diverges. In this fixed Floquet convention a sector restricted to bounded physical frequency excludes these two upper carriers. A separate proof is needed that nonlinear evolution remains in such a sector.

## Replay

Run `sh replay.sh` here for standard-library reanalysis from bands.json and regeneration of the refinement calculation. Reacquire the transfer sweep with `sh collect.sh` using NumPy, or `sh collect.sh cloudml` on the configured host. The archive used NumPy 2.5.4. Numerical eigensolver roundoff can change archived hashes.
