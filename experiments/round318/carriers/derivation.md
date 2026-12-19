# Branch transport and interference

Apply the R290 centered-step derivation separately to the incident carrier i and detector carrier o. At physical step h the transfer angle is θ=2 asin(hω/2), the group factor is R=[1−h²ω²/4]⁻¹ᐟ² and the two launch amplitudes are A±=(1±R)/2. The residual amplitudes are real for the central momentum. The two incident densities move with velocities vₑ=e Rᵢ v for e=±1. The detector envelopes move at uₛ=s Rₒ u. Their common initial center remains w₀=60v−4u, regardless of the numerical group speeds. The wrong temporal branch at a given spatial momentum therefore travels in the opposite direction.

Write U(v′,u′,δ) for the R237 integral where the source has velocity v′ and the detector center is 60v′+δ+u′(τ−60). Normalize all predictions by the same unmodified U(v,u,0). For the geometric-optics diagonal impulse take δₑₛ=w₀+4uₛ−60vₑ. For a Fourier mode k, multiply the source history by exp(i k_w δₑₛ) before taking its real part. The cosine multiplying each sinc term includes the new phase, also in the direct term with sinc(4 k_w(uₛ−vₑ)). The impulse in the diagonal population approximation is

    Rₒ Σₑ Aᵢₑ² Σₛ s Aₒₛ² U(vₑ,uₛ,δₑₛ).

The factor Rₒ comes from the derivative of the discrete carrier angle. The sign s is the opposite phase response of the second temporal branch. At zero detector velocity this combination reduces to the factor Rₒ² of R290. The velocity-only model keeps just the +,+ term and sets the gain to one. The blend still multiplies the whole signal by S because the pointwise leading bond ratios use the original momenta in both branches.

At the endpoint the two detector envelopes interfere. If Fₛ denotes the real envelope translated by 8uₛ and Ψₛ the integrated bias phase along its incoming path, the first variation of current is proportional to

    −2 Σₛ,ₜ s Aₒₛ Aₒₜ cos[(s−t)Θ] ∫ Fₛ ∂ₓFₜ Ψₛ ,

where Θ=8L θₒ/h. For identical Gaussian shapes the product F₊F₋ is a density centered on w₀ with relative weight exp[−(8Rₒu/width)²]. The X displacement from the source is the same for both. Integrating by parts in X gives an additional term

    Rₒ Aₒ₊ Aₒ₋ cos(2Θ) exp[−(8Rₒu/width)²]
        × Σₑ Aᵢₑ² Σₛ s U(vₑ,uₛ,w₀−4uₛ−60vₑ).

The diagonal integrals use the actual taper. For the cross term we keep the same taper in the reference radial transform but approximate the product and its derivative by the Gaussian relation. The term neglects gradients of the taper. The entire approximation omits momentum spread, switch-on transients and the massive neutral cell modes. A successful time-step prediction therefore need not explain every residual at fixed step.
