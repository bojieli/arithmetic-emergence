# Deriving the dilation forecast

Use α, β, ρ, W and the magnetic eigenvectors defined in derivation.md. Let X=x/L and τ=t/L, with L the envelope dilation. For a free packet centered at k, the leading charged field is L⁻³ᐟ² F(X−vτ) exp(i k w−iωt), v=αW k/ω and ω²=α(μ₁+W k²). At fixed k the dispersion over the shrinking bandwidth accumulates a vanishing phase at times of order L. The envelope and detector are the tapered Gaussians of R203. The prehistory of the field is zero. This is a scale-separation expansion and not an error bound for all initial data.

The cell-uniform mean behaves as m₀=L⁻¹ M. The leading equations of the two interactions differ only by the source coefficient a,

    (∂²τ − αW ΔX) M = β a |F(X−vτ)|² ,
    a_blend = μ₁ ⟨h₁⟩ / 2 ,
    a_full  = (μ₁ + W k²) ⟨h₁⟩ / 2 .

Here ⟨h₁⟩ is the mean squared source cell amplitude. The relation 2⟨b₁⟩=μ₁⟨h₁⟩ follows from the magnetic eigenvalue equation. The two nonuniform even modes have fixed positive gaps, driven by smooth forcing of size L⁻³ at frequencies of order L⁻¹, plus switch-on transients. They do not acquire the L² enhancement of the massless mode. For a stationary detector, spatial reception carries two extra envelope derivatives. The direct current correction contains the bare probe current whose leading spatial phase is constant. These observations motivate separately testing both omissions.

With G(X) the real stationary probe profile centered at d and ω₂²=αμ₂, the resonant contribution to its first perturbation is

    r = i exp(−iω₂(t−56L)) G(X) (β μ₂/ω₂) ∫₅₆^τ M(X,u) du .

The term B in the detector equation reduces to 2μ₂ M/L. Substitute r into the integrated stroboscopic current and integrate the spatial derivative by parts. The result is

    lim LΔv = γ² ρW (β/α) ∫ G²(X) ∫₅₆⁶⁴ ∂W M(X,u) du dX / ∫ G²(X) dX .

A simple averaged gradient emerges here only under this dilation and stationary-probe limit. At finite sizes the frequency-dependent detector transfer persists. Since the two leading responses differ only by a, their relative response normalized at v=0 satisfies D=μ₁/(μ₁+W k²)=1−v²/(αW) wherever the limiting ratio is defined. This formula compares two chosen interactions. It is not the Lorentz factor of a clock.

For the independent calculation, take Fourier series on the normalized periodic side 150. For a wavevector p let u=p_w v and b=√(αW)|p|. Each driven mode has temporal coefficient

    [exp(−iuτ) − cos(bτ) + i (u/b) sin(bτ)] / (b²−u²).

The apparent singularity at p=0 does not enter the gradient. Integrate these modes analytically over [56,64] and weight by i p_w exp(i p_w d). The spatial coefficients of |F|² and G² are radial transforms with kernel 4πr² sinc(|p|r), evaluated directly over their compact supports. Both positive and negative axial frequencies are included by conjugation. No trajectories from the finite-grid calculation enter the forecast.
