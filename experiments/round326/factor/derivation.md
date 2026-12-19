# Mixed interactions and the local massive field

At long wavelengths the massless mediated impulse is a matrix in emitter and receiver coupling space. At leading order each entry is a common retarded integral times an emission coefficient times a reception coefficient. Such a matrix has rank one. With the two operator labels I and S the dimensionless cross ratio is then one, independently of packet energies, aperture and trajectory. The ratio here combines formal channel terms of the weak response. The individual terms need not correspond to four independent reciprocal Hamiltonians.

Denote by Eᵢₗ and Rⱼₗ the emission and reception coefficients of operator i or j at mode ℓ in the archived design. The spatial gradients at the carrier supply common momentum factors for a given operator and divide out in each ratio to mode zero. On the normalized spatial and temporal scales the mass term of a massive field is α νₗ L². For the slowly varying part of the source the inverse is therefore 1/(α νₗ L²) to leading order. Transients from initially empty fields can oscillate on a faster scale. The approximation assumes their time-integrated contribution is smaller. Neither that assumption nor the absence of resonances is established in general.

Use Pₛ and Pₚ for the unit-integral radial squared envelopes as in moving.md. Let C(r) be their convolution, r the separation of centers, d the transverse offset, v and u the source and detector velocities. The candidate local impulse in place of the retarded spatial integral U₀ is

    J = ∫₋₄⁴ [d / r(t)] C′(r(t)) dt ,
    r(t)² = d² + |u−v|² t² .

The envelopes do not overlap periodic copies within this interval. U₀ is the signed U of moving.md divided by γ²ρWβ²E/(2α). In three dimensions the radial angular integral is

    C(r) = (2π/r) ∫ a Pₛ(a) [G(r+a)−G(|r−a|)] da ,
    G(b) = ∫₀ᵇ z Pₚ(z) dz .

Differentiate including both moving limits and the prefactor. The code uses Gaussian quadrature split at the taper radii. Each massive correction relative to its massless entry is approximated by

    (J/U₀) (Eᵢₗ/Eᵢ₀) (Rⱼₗ/Rⱼ₀) / (α νₗ L²).

To first order, expanding D=II·SS/(IS·SI)−1 takes the alternating sum across this matrix. The prediction is

    D ≈ [J/(α U₀ L²)] Σₗ [(Eᵢₗ/Eᵢ₀−Eₛₗ/Eₛ₀)(Rᵢₗ/Rᵢ₀−Rₛₗ/Rₛ₀)/νₗ] ,

where i denotes I and s denotes S and the sum runs over the two massive modes. A change confined to a single row or column cancels to first order. Thus if perturbations to the two massless vertices are each of order L⁻² even before integration, the mixed departure from rank one begins at order L⁻⁴. This last scaling is a hypothesis. The finite-step branch contamination and finite-mesh corrections are not included. The prediction of the blend/full residual uses only a scaling assumption and its observed value at the smaller dilation.
