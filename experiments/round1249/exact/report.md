# R1249 | Two stationary clocks in the feedback model

A positive two-frequency profile solves the [R1247 feedback reduction](../../round1247/release/feedback.md) at the two integrated amplitudes of [R1240](../../round1240/ground/report.md). It keeps **73.68% of the nonneutral energy inside radius 24** in the continuum equilibrium. The ordinary and central clocks have angular frequencies .392272627195 and .341079090357. The mean is static. Exact stationarity here belongs to the reduced equations. R1242's full graph potential contains additional driving terms.

## Launch files

profile.txt (`profile.txt`) has four numeric columns r, U, A₀, A₁ at r=0…1024 in steps of .125. params.txt (`params.txt`) gives ω₀, ω₁, C, L, ε. Extend with U=C/r and zero amplitudes outside the table. For the R1218 eigenvectors φ and ψ normalized to unit mean square modulus, launch

    ρ = 1−U,  ρ_t = 0
    y = A₀ Re φ + A₁ Re ψ
    y_t = ω₀ A₀ Im φ + ω₁ A₁ Im ψ.

The total field is ρ+y. The two amplitudes at zero are .08360862108 and .07093455568. The central depletion U(0)=.1040101425, tail coefficient C=1.50203352968, ordinary decay scale L=√[B/(m₀²−ω₀²)]=7.095770977 and ε=B/(m₀²L²)=.1092237419. Each ∫r² Aⱼ² dr equals 10.18370163. These are the matched quantities. The individual charges also depend on frequency and differ from R1240.

## Exact reduction

The potential is ρ²〈y My〉/2, with 〈y〉=0 and 〈·〉 the internal label average. Set y=Σ Aⱼ(r) Re(φⱼ exp(−iωⱼt)). Both real and imaginary parts have mean square 1/2. Orthogonality gives 〈y My〉=Σ mⱼ² Aⱼ²/2 at every time, including when the frequencies are incommensurate. The mean sees a static source. With B=.95,

    B Δρ = ρ Σ mⱼ² Aⱼ²/2
    −B ΔAⱼ + mⱼ² ρ² Aⱼ = ωⱼ² Aⱼ.

No phase averaging or small-amplitude expansion enters here. The positive ground envelopes use regular origins, decaying Aⱼ and ρ→1. [exact.py](exact.py) uses R1240 units for conditioning, x=r/L₀, fⱼ=x Aⱼ/ε₀ and g=2x(1−ρ)/ε₀, with L₀ and ε₀ from R1240. For μⱼ=mⱼ²/m₀² and pⱼ=L₀²(mⱼ²−ωⱼ²)/B the equations are

    fⱼ″ = [pⱼ−μⱼ(g/x)(1−ε₀g/(4x))] fⱼ
    g″ = −(1−ε₀g/(2x)) Σμⱼ fⱼ²/x.

Solve both detunings as unknowns with integrated norm constraints. Set fⱼ(0)=g(0)=0 and fⱼ(X)=g′(X)=0 at X=44. The latter gives a constant rU outside the truncated solution. The scaled detunings are .76708691 and .52279234.

## Energies and checks

Use units per 4π and average the labels. With Xⱼ=Aⱼ/√2, the two exact rotation charges are Qⱼ=ωⱼ∫r²Xⱼ²dr. They are 1.997393697 and 1.736723844. Multiplying the carrier equations by Xⱼ and integrating gives Eⱼ=ωⱼQⱼ. Their combined energy is 1.375883062, of which fractions .77758 ordinary and .68275 central lie in radius 24. The neutral gradient energy is .051048791, including the analytic tail. The total energy 1.426931853 has fraction .71789 inside 24 and lies .02747927 below the separated free-wave threshold ΣmⱼQⱼ. Binding relative to that reference does not exclude all possible decay channels.

The static mean equation gives BC=∫ρΣ mⱼ²Xⱼ²r²dr. Integrating against 1−ρ gives BC=2V+2Gρ for V the potential energy and Gρ the neutral gradient energy. Under the spatial rescaling r→r/λ of the rotating-frame functional E−ΣωⱼQⱼ, stationarity implies Gρ=2Gₓ, with Gₓ the sum of the two amplitude gradient energies. Combining these identities yields E=BC. Both the flux and energy identities agree to 1.2×10⁻¹². Extending X to 56 and reducing the collocation tolerance from 2×10⁻⁹ to 3×10⁻¹⁰ changes sampled profiles by at most 1.1×10⁻¹². Mesh and identities (`mesh.csv`)

An independent second-difference check (`residual.csv`) on r times each exported field gives relative residuals .00137, .00181 and .00152 at spacing 1. They decrease by about four with each halving. Thus finite spacing can excite residual motion even with this continuum launch.

## Radial stability diagnostic

At fixed Qⱼ minimize the phase kinetic energy over velocity profiles. It becomes Qⱼ²/(2∥Xⱼ∥²). In radial variables rδρ, rδXⱼ the real amplitude Hessian has neutral block H=−B∂² + Σmⱼ²Xⱼ², coupling Dⱼ=2ρmⱼ²Xⱼ and diagonal charged blocks

    Lⱼ = −B∂² + mⱼ²ρ² − ωⱼ²,
    Lⱼ + 4ωⱼ² |rXⱼ〉〈rXⱼ| / ∥rXⱼ∥²   at fixed charge.

Eliminate the neutral variation by subtracting DH⁻¹Dᵀ from the charged block. The exterior neutral perturbation has a 1/r tail and zero derivative of rδρ. The charged perturbations vanish at the outer radius. At R=144, spacing .125 the two lowest fixed-charge eigenvalues are **+.004722 and +.008371**. The corresponding fixed-frequency calculation without the rank-one terms gives −.03969 and −.000091. Negative fixed-frequency directions alone do not show an instability under conserved charges.

The phase blocks are Lⱼ. Their lowest eigenvalues tend to zero quadratically with grid spacing, consistent with the two independent phase symmetries and nodeless solutions. The next eigenvalues are .01009 and .00737. Stability grids (`stability.csv`) support positive constrained curvature in this sector. This is a finite-grid diagnostic of radial perturbations in the two occupied mode pairs. It gives no global nonlinear stability theorem, no universal lower spectral gap for the neutral radiation continuum and no stability guarantee for the unreduced potential.

[Protocol](protocol.md) · [Replay](replay.sh) · Checks (`replay.log`)
