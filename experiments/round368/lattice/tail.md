# Why E/J at fixed N/R has a non-vanishing finite-box error

The seeded scalar outside the matter taper is s(r)=−α/r, α=mA/(4π). The spatial bandwidth of its remote tail is small. The leading weak continuum energy density is |∇s|²/2. Outside a cube of half-side H the minimum radius along unit direction n is H/max(|nᵢ|). Angular integration gives

    ΔE = 2π α² f/H,    f = ⟨max(|nᵢ|)⟩ = (3√2/π) arctan(1/√2).

For the last equality parametrize directions by (1,y,z)/√(1+y²+z²) on the unit face. The integral over one face is ∫_{[-1,1]²}(1+y²+z²)⁻² dy dz. The divergence of (y,z)/(1+y²+z²) equals twice the integrand. The four edges integrate to 4√2 arctan(1/√2). Include all six faces and divide by 4π. The outer periodic matching and spatial discretization affect subleading terms. In the prescribed normalization the omitted energy per nominal binding unit is

    ΔE tB/A = f ell/(.108513 H).

It does not vanish in a family with fixed box size in packet radii. The local equations and the integrated starting energy have different finite-box sensitivities. The correction applies to the initial static tail, not a time-evolving field after outgoing waves have arrived.

For the prescribed seed, Q(q)=q−q²/2+O(q⁴) because c(q)=exp(tanh q+.5 tanh²q). Put J=2 Σ Im(Q₁ conjugate(P₁)+2 Q₂ conjugate(P₂)), with normalized five-point Fourier coefficients. At launch P₂ vanishes. To first order beyond the rest term,

    mJ ≈ mA − m∫s ψ² = mA + ∫|∇s|²,
    E∞ ≈ mA + T + ½∫|∇s|².

Here T is the envelope kinetic energy. The radial virial prediction is T=A/tB and ½∫|∇s|²=2T. Therefore (mJ−E∞)tB/A should approach +1, and starting without s should give −1. This statement is a compatibility test of an initial energy expansion. J is a diagnostic, with no exact U(1) conservation. The charged second harmonic can eventually propagate. This is not a proof of stable binding from a conserved energy below a threshold.

After seeing the first finite-volume ratios run a sweep at fixed R, independently of the dynamic shape. Use double precision at launch. Test N dependence of the uncorrected and corrected ratios, fixed R versus increasing R and the effect of removing s. No amplitude or fitted correction from the sweep enters the prediction. Fit one affine dependence on 1/R² across R≥32 as a diagnostic, without assuming higher-order corrections vanish.
