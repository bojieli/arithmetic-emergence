# An expanding periodic slice can carry a finite mass

A localized positive source in a flat periodic linearized Einstein equation violates the homogeneous constraint. R130's derivative symbol vanishes at zero momentum, so summing the temporal constraints gives zero on the geometric side. For the Gaussian here the matter integral gives M>0 and spatial momentum zero. Dropping the source mean would replace the matter equation. A different background solves the energy issue if we impose nonlinear general relativity. The expansion required on a cube of side L scales as L^(−3/2) for fixed mass. Its effect over a light crossing scales only as L^(−1/2).

## Additional assumptions

Use c=G=1 and a continuum three-torus with lengths in units of the Gaussian scale. This replaces the microscopic kinetic operator by the canonical isotropic continuum spatial derivative. Assume the ADM constraints, dust initially at rest relative to the slice, and a conformally flat spatial metric hᵢⱼ=ψ⁴δᵢⱼ with coordinate mean ψ=1. Fix the rest mass element m d³x=ρψ⁶d³x with m proportional to exp(−r²) on the nearest image and integral M. Impose extrinsic curvature Kᵢⱼ=−Hhᵢⱼ for constant H and zero shift. The momentum constraint is automatic. The normal convention is ∂ₜhᵢⱼ=−2NKᵢⱼ. Intrinsic curvature is −8ψ⁻⁵∆ψ, so the Hamiltonian constraint and periodic solvability require

    ∆ψ = (3/4) H²ψ⁵ − 2πm/ψ
    H² = (8π/3) ∫(m/ψ) d³x / ∫ψ⁵ d³x .

The right side of the second equation is strictly positive. A time-symmetric slice in this class is impossible. Both signs of H work, and we select expansion. H is order √M. Retaining H² is essential even for weak sources. This leaves the R130 linear obstruction intact. Nonzero net momentum would require further changes.

For an instantaneous clock comparison choose slicing with spatially constant trace K, volume-average lapse N equal to one and no shift. With zero spatial stress, k=∂ₜK=−∆ₕN+(3H²+4πρ)N must be constant. Writing f=Nψ gives

    ∆f = [(15/4)H²ψ⁴+2πm/ψ²] f − kψ⁵
    ∫fψ⁵ d³x = ∫ψ⁶ d³x .

The zero Fourier equation determines k. Integrating the original geometric trace equation independently gives k=3H²+4π∫Nm d³x/∫ψ⁶ d³x. At this instant volume grows fractionally at 3H. Axis length D=∫₀²ψ²dx between fixed coordinate markers changes at Ḋ=H∫₀²Nψ²dx. The lapse gives proper time per coordinate time. Simultaneity, clock normalization and endpoints matter. A synchronous lapse would set all those instantaneous clock rates to one. An observed frequency shift would also require worldlines and null propagation. No dust equilibrium or sustained pure-trace evolution is assumed.

## Numerical results

M=.01, grid spacing .25. The last line uses a separate radial solver with ψ and f approaching one at infinity, H=k=0.

| L | H | HL | N(0) | N(2) | N(L/4) | D | Ḋ |
|---|---|---|---|---|---|---|---|
|16|.004515514|.07225|.99059835|.99679610|.99918350|2.01321289|.00903114|
|32|.001596131|.05108|.98973881|.99594453|.99959445|2.01495644|.00319231|
|64|.000564256|.03611|.98930792|.99551053|.99979752|2.01583722|.00112853|
|isolated|0|—|.98887738|.99507490|—|2.01672021|0|

The center lapse offset from isolation falls from .001721 to .000431. D shifts by −.003507 to −.000883. The mass inferred as 3H²L³/(8π) runs from .00996910 to .00996262, approaching the isolated monopole ∫m/ψ=.00996044. The latter follows from the 1/r coefficient of ψ by integrating the isolated constraint. A periodic cube has no asymptotically flat ADM mass.

### Why a clock difference can reverse sign

To first order U=2(ψ−1)=1−N solves ∆U=−4π(m−M/L³) with zero mean. The negative mean term is now forced by H². Near the central source the periodic Green function differs from the isolated one by a constant plus an isotropic term 2πr²/(3L³) per unit mass, by cubic symmetry and the constant Laplacian away from the source. The next harmonic is quartic. Gaussian smearing adds 3/2 to r². Comparing U(0) with 2M/√π gives the constant −2.83729748 M/L after removing that smearing term.

Consequently the periodic minus isolated correction to N(2)−N(0) at first order is approximately −8πM/(3L³). For L=16,32,64 the linear solver gives −2.093e−5, −2.571e−6 and −3.200e−7 at M=.01, within 2.4%, .59% and .15% of that expression. Full nonlinear solutions instead give +2.349e−7, +8.203e−6 and +5.091e−6. The excess over linear theory multiplied by L/M² is 3.39, 3.45 and 3.46. The weaker M=1e−5 control gives 3.48, 3.55 and 3.57, consistent with a competing order M²/L correction. The ratio N(2)/N(0) has its own finite-volume corrections of −1.065e−5, +2.833e−6 and +2.419e−6 for M=.01. These comparisons hold the coordinate mass profile and endpoints fixed. It would be misleading to assign these numbers to an invariant cosmological redshift.

## Replay and checks

Run `python3 run.py` here with C++17 and Python 3.10+. The script verifies the protocol digest, builds a temporary executable, and writes raw.txt and results.json. The latter includes column names and both source strengths. solve.cpp uses coordinate reflection symmetry to represent the full periodic cube on an octant, solving the nonlinear Poisson equations by fixed point iteration with a Fourier inverse and explicit zero-mode conditions. Axis integration uses the Fourier interpolant. The isolated reference uses the radial Newton kernel with trapezoid integration out to r=10 and Richardson extrapolation, with a largest refinement change below 2e−11.

The homogeneous control has ψ=N=1 and H²=8πM/(3L³). Maximum absolute residuals of both transformed equations on the grids were below 1.6e−13 and the integrated trace identity agrees within 1e−13 relative error. These are discrete solver checks. Halving grid spacing from .5 to .25 changed the center lapse by less than 1.2e−9 and D by less than 5e−10. Further halving at L=16, M=.01 changed each by less than 1e−14.

This is an existence test by numerical construction under imposed continuum gravity. It does not derive tensor dynamics from the arithmetic model or establish long-time stability.
