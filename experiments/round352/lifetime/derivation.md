# Radial linear modes and nonlinear harmonics

We use the reduced equations in [R346](../../round346/matter/theorem.md), c=1, β=N⁶, q=|u|², unit radial action, u=rψ, v=rΦ. With u=e⁻ⁱᵐᵘᵗ U, v=W, define

    H = −∂ᵣ² − W/r − μ,       L = −∂ᵣ² + 5β W⁴/r⁴.
    H U = 0,                  −W″ + βW⁵/r⁴ = U²/r.

U,W are real and vanish at the origin. The profile from the logarithmic solver of R125 initializes a fixed-action Newton iteration with the same uniform centered differences as the spectral problem. The outer conditions at j=n are Uₙ=0, Wₙ=Wₙ₋₁. Varying R=nh checks the approximate tail. Profile continuation between nearby N uses the previous type of seed, followed by the same Newton solve.

## First harmonic

In the frame rotating at μ write u=e^(−iμt)(U+x+iy), v=W+C. The exact perturbation equations for matter are x_t=Hy−Cy/r and −y_t=Hx−(U+x)C/r. Let the real fields x,y,C have complex amplitudes a,−ib,c multiplying exp(−iωt). For a real eigenvector these give a cos(ωt), −b sin(ωt), c cos(ωt). Put z=c/√2. The symmetric frequency-domain equations at frequency Ω are

    H a − Ω b − √2 U z/r = F,
    H b − Ω a = G,
    (L−Ω²) z − √2 U a/r = J/√2.

The first harmonic has zero right hand side. For Ω near .033 and 2Ω near .066, both matter components are below the threshold −μ≈.079 and set to zero at R. The scalar exterior condition is zₙ=ρzₙ₋₁ with ρ=exp[2i asin(hΩ/2)]. This is the exact outgoing multiplier for a free spatial difference equation, an approximation in the presence of the decaying exterior potential. The determinant search uses the reciprocal diagonal of the inverse operator at the a component of r=4. A complex Newton step searches near .032. We normalize a(4)=1. A mode with a node there could be missed.

Multiply by the conjugate eigenvector and sum the imaginary part. Only the frequency terms and the last scalar link contribute. With I=hΣ[Re(ā b)+Re(ω)|z|²] this gives

    −Im(ω) = Im(ρ) |zₙ₋₁|² / (2 h I).

This checks signs and magnitudes, using the same eigenvector. I is positive on the selected branch. For real localized oscillations the second variation of E−μ∫q evaluated as the coefficient of squared perturbation amplitude equals ωI. At the phase x=C=0 it equals ∫b H b + ω²∫z². This is the energy of the linear perturbation.

A second boundary problem uses zₙ=0 and real ω. Tune N until zₙ₋₁ also vanishes, with secant initialization from 1.075 and 1.095 at each grid. Such a solution satisfies the outgoing boundary condition too. Summing the scalar equation against the free sine wave then predicts

    hΣ sinc(k r) [2 U a − 5βW⁴ c/r³] = 0,      k=2 asin(hω/2)/h.

This is the same source tested in [R350](../../round350/source/report.md) at the appropriate wavenumber of the spatial stencil. The numerical sign bracket and grid convergence are evidence. There is no interval proof of a root in the unbounded continuum.

## Higher harmonics

Let the real first harmonic of the tuned solution carry a parameter ε. At order ε² the time-independent terms and the second harmonic have distinct equations. In the system above at Ω=2ω set

    F=a c/(2r),     G=b c/(2r),
    J=(a²−b²)/(2r) − 5β W³ c²/r⁴.

This follows by taking the coefficient of cos(2ωt) in xC, x²+y², C² and that of sin(2ωt) in yC. Denote the solution a₂,b₂,c₂. At zero frequency use the same F plus μ₂U, G=0 and replace a²−b² by a²+b². Fix μ₂ by ∫Ua₀=−∫(a²+b²)/4. This enforces the mean unit-action constraint to second order. The initial-value check includes the real parts of a₀+a₂ and c₀+c₂ at t=0 and renormalizes u. All velocities are initialized as for a real turning point, omitting the small imaginary quadrature of the second harmonic. Outside R=480 the prepared v is continued as a constant and the matter vanishes. This preparation is not a pure outgoing solution beyond R.

At order ε³ the third harmonic is independent of the static correction and fundamental frequency shift. At Ω=3ω take

    F=(a c₂+a₂ c)/(2r),       G=(b c₂+b₂ c)/(2r),
    J=(a a₂−b b₂)/r − β(10 W³ c c₂ + 5W² c³/2)/r⁴.

The cubic term uses cos³θ=(3 cosθ+cos3θ)/4. Here Ω+μ>0. The outgoing matter component p=(a₃+b₃)/2 multiplies exp[−i(μ+Ω)t] in the original field. Use last-link ratio P=exp[2i asin(h√(Ω+μ+W/r)/2)] evaluated at R−h. Use exp[−2 asinh(h√(Ω−μ−W/r)/2)] for the decaying component (a₃−b₃)/2. The Coulomb-like tail means these local boundary multipliers are approximate. Power is more robust to varying R than the phase of p.

Let A denote the oscillating action amplitude inside radius 10. To leading order A=εB with B=2hΣ_{r≤10}Ua. The coefficients reported by the frequency solver are

    |2ω c₂(R−h)| / B²,      |3ω c₃(R−h)| / B³,
    J_action/A⁶ = 2 Im(P)|p(R−h)|²/(h B⁶),
    J_matter/A⁶ = 3ω J_action/A⁶.

The scalar power of a free harmonic in the continuum is half its squared velocity amplitude. No nonlinear frequency shift, backreaction on the fundamental, high-order mode mixing or other losses are included in these coefficients. They are perturbative predictions, not a full lifetime equation.

## Time-domain tests

Use the split Crank–Nicolson matter and leapfrog scalar method of R346 with step h/2, outgoing scalar and zero matter boundary. Energy relative to μ is E−μ∫q. Its outward currents are

    J_scalar = −v_t v_r,
    J_matter = −2 Re[(u_t+iμu)* u_r],
    J_action = 2 Im(u* u_r).

We use centered link derivatives, the average of the two endpoint velocities and trapezoidal integration in time. Matter velocity is obtained from its semidiscrete equation. The detector positions given as D refer to links D to D+h. Scalar Fourier amplitudes use v_t at D. A matter wave at frequency μ+Ω has relative energy per action Ω. We check this ratio directly. Energy partition is a flux at the detector, with interaction retained in the local stored energy.

The oscillation frequency is the peak of the windowed core Fourier amplitude near .033. Spectra use sin⁴ taper, weighted mean subtraction and twice the Fourier magnitude divided by the sum of weights. Windows are too short to resolve the neighboring weakly damped line within .00046 of 2ω. Two small-amplitude corrected runs test whether reducing the initial mismatch also reduces its influence on the measured coefficient. They do not isolate that line uniquely.
