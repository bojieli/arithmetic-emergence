# Independent continuum reduction

Write eₜ for the neutral eigenvector at zero wave number, with e₀=e₋₁=1 at the chosen strobe. It has entries (1,a,a,1), with a=1+.04 f′₀. Dividing the discrete equation for zₜ by this orbit, using zₜ=eₜuₜ, gives a temporal difference of fluxes

    eₜ eₜ₊₁(uₜ₊₁−uₜ) − eₜ₋₁ eₜ(uₜ−uₜ₋₁) = .04 eₜ Fₜ.

Here F excludes the free temporal coefficient. The fast compliance average is ρ=mean[1/(eₜeₜ₊₁)]. In physical time with step .2ε, the limiting free coefficient is α=ρ mean(e²). A quadratic force acquires β=ρ mean(e³). The recorded constants approximate an exactly tuned cycle. Taking a limit through the machine-precision residual of the tuning is not intended.

Let W=1+K₀. At first-counter harmonic r, the five real cell entries satisfy

    (Hᵣ c)ⱼ = K₀ [(4−2 cos(2πrj/5))cⱼ−cⱼ₋₁−cⱼ₊₁].

Use the lower eigenvectors cᵣ, eigenvalues μᵣ and their original normalization. At leading order zᵣ=eₜ cᵣ(x mod 5) fᵣ. The long hop connects the same residues and contributes W∇²; the short hop produces −Hᵣ. Free envelopes solve

    ∂²ₜ fᵣ = α(W∇²−μᵣ) fᵣ .

Take the tapered Gaussian source f=f₁ times exp(ik w) and a stationary Gaussian detector g=f₂, with the R157 taper on each. The initial time derivative is −iω times its initial envelope. Choose ω²=α(μᵣ+W k²), v=αW k/ω. This is a central-velocity preparation, not a superposition of only positive temporal frequencies at every momentum.

Using ⟨·⟩ for the five-cell average, define two real profiles for each harmonic,

    bᵣ,ⱼ = K₀/4 [(cⱼ−cⱼ₋₁)²+(cⱼ−cⱼ₊₁)²+4cⱼ²(1−cos(2πrj/5))],
    hᵣ,ⱼ = cⱼ².

The short-bond emission is b₁ |f|². At leading order the one/four blend gives the same cell contribution because ±4 permutes the ±1 neighbors. Only the full rule contains the extra long-bond emission (W/2) h₁ |∇f|². The filter on the neutral field approaches identity here. Use an orthonormal even basis ψ₀=1, ψₗ=√2 cos(2πℓj/5), ℓ=1,2. The odd components vanish by reflection. The three neutral masses squared before time renormalization are νₗ=2K₀(1−cos(2πℓ/5)). For each emission channel F propagate three initially zero components

    ∂²ₜ mₗ = α(W∇²−νₗ)mₗ + β⟨ψₗ F⟩ .

With m=Σ ψₗ mₗ the part of the detector response projected onto its original cell mode satisfies

    ∂²ₜ r = α(W∇²−μ₂) r + β [B g − 2W ∇·(C∇g)],
    B=4⟨b₂ m⟩/⟨h₂⟩,    C=⟨h₂ m⟩/⟨h₂⟩ .

The projection follows by symmetrizing the short-bond quadratic on the cell. The long-bond Taylor expansion keeps both the Laplacian and the gradient of m. At the order considered, orthogonal detector modes do not enter the bilinear axial current. Simulate the two reception terms separately. The blended result has only internal emission and internal reception. The full result is the sum of four terms.

At the readout strobe eₜ=1. Signed action per cell norm approaches Q/ρ with Q=ω₂∫|g(initial)|². The first current variation integrated over the periodic spatial volume yields

    Δv = γ² ρ W / Q ∫ [2 Im(conj(r) ∂w g) − 2 C Im(conj(g) ∂w g)] .

The explicit second term applies only for spatial reception. The stationary probe's initial current vanishes, r starts at zero, and the integrated action variation vanishes by the real symmetric coupling. This is a fixed-strobe velocity, not a temporal average of a detector over all fast phases.

The launch-strength ratio follows by summing the short differences and using H₁c₁=μ₁c₁. With G the ratio of integrated squared envelope gradient to squared envelope, the normalized ratio is (μ₁+W G)/(μ₁+W G+W k²). Only the limit of vanishing G gives 1−v²/(αW). This ratio alone omits subsequent source evolution, the field history and the detector response.

The normalization convention matches the other continuum investigations in this workspace. No fitted constants, field samples or predictions from a separate continuum solver enter this calculation.

## Adjoint detector and numerical checks

Let A be the real symmetric free detector generator on the numerical mesh. The centered recurrence has discrete propagator P₀=0, P₁=1 and Pₖ₊₁=(2+dt² A)Pₖ−Pₖ₋₁. For response starting from zero, rₙ=β dt² Σⱼ Pₙ₋ⱼ Fⱼ with j from 0 to n−1 and half weight at j=0. The half weight implements zero initial response velocity in the continuum model. Put hⱼ=dt Pₙ₋ⱼ ∂w gₙ. The spatial derivative is skew-adjoint. The integrated change of bare current is 2β dt Σⱼ Im⟨Fⱼ,hⱼ⟩ with the same starting weight. For internal reception this gives a local density 2β dt Im(conj(gⱼ) hⱼ) times B. For spatial reception, summing the symmetric edge operator by parts gives 2β dt Σᵣ wᵣ Im[conj(gᵢ−gᵣ)(hᵢ−hᵣ)] times C, using all signed neighbors at i. At the endpoint add the explicit local current term. This avoids independently evolving a different detector perturbation for each channel. The free source and driven mean are advanced to the endpoint, then the same recurrence is run in reverse over the detector interval. The quadrature projects each scalar kernel onto every emission and neutral mode separately. A direct small-grid test checks this identity without magnetic folding.
