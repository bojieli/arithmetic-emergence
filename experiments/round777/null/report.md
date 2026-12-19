# R777 · Can the exterior scalar field bend a massless signal?

**Smooth canonical orig gives exactly zero exterior bending and zero extra coordinate travel time for the neutral field.** A finite material scale changes that result. In the layered 125-label medium of R769 a long-wavelength neutral signal along the layering axis slows in a depressed vacuum. Its logarithmic sensitivity is .0057233 at axial spacing .04. For propagation perpendicular to the axis that sensitivity vanishes. The effect tends to zero quadratically with microscopic spacing at fixed tour. It does not supply a shared isotropic gravitational cone.

## Exact smooth result

Use the original force F(X)=X M(X²)/2 with componentwise powers and products, M=L/8 for the connected residue graph, and unit time inertia. The equation is X_tt−c²ΔX+F(X)=0. A common constant positive spatial tensor works by a coordinate rescaling. The principal symbol on **any** background is (−ω²+c²|k|²)I. There is no scalar-dependent coefficient in the second derivatives. The linearized force is

    DF_X u = u M(X²)/2 + X M(Xu).

For X=sρ with any fixed independent residue signs and S=diag(s), this becomes ρ²SMS u. Thus the neutral direction s decouples exactly, with a constant eigenvector even for a varying ρ. All orthogonal eigenmodes have local mass squared μρ² for μ>0. The neutral perturbation u=sψ satisfies ψ_tt−c²Δψ=0. Indeed the entire aligned subspace is free at arbitrary amplitude. Any aligned background solution and aligned wave can be superposed as long as the domain of dependence remains in that sector. An exterior ρ=1−A/r therefore has no lensing or propagation delay. A massive probe, traversing matter, scattering off nonaligned radiation and changes in the clocks at the endpoints are different experiments.

In the conformal clock description of [R499](../../round499/metric/report.md) the local proper-time factor of a static clock is ρ. A fixed round-trip coordinate time 2d/c will be recorded as 2ρ_observer d/c for a static observer under that assumption. This is an endpoint factor. Two paths of equal coordinate length between the same stationary clocks have equal travel times in the aligned vacuum.

[neutral.py](neutral.py) tests the force, Jacobian and finite-difference derivative with random fixed signs on the actual 125 vertices. RMS error for a general tangent falls from 8.1×10⁻⁵ to 8.1×10⁻⁹ as perturbation size falls from .01 to .0001. The aligned force and tangent vanish to machine precision. A reduced 1D chord test uses a fixed external support term to hold the projected static background, since a 3D harmonic profile restricted to a line is not 1D harmonic. A pulse over the profile and the same pulse over a constant background have identical peak samples and differ by at most 5.0×10⁻¹⁴. This is a consistency check on the exact decoupling.

## The order of limits in the layered medium

In [R769](../../round769/distances/move.cu) transverse stiffness is prescribed as c²=.5080384924. Along z the stiffness depends on position j and label g. The microscopic symbol for the continuous layered analogue has diagonal entries −ω²+c²|k_perp|²+b_jg k_z² independent of vacuum amplitude. At jumps one must also match fluxes. The lattice itself has a band spectrum. It has no exact finite-frequency continuum null metric. The sign change S leaves all these bonds invariant.

At fixed microscopic spacing h and **uniform** vacuum amplitude ρ, solve the lowest Bloch branch near zero wave number. For an axial wave with periodic part 1+ikhχ+O(k²), the variational coefficient of k² in ω² is exactly

    K(ρ,h) = min_χ ⟨ b_jg (1+χ_{j+1,g}−χ_{jg})² + (ρh)² χ_jg (Mχ_j)_g ⟩.

Averages are over the full period and labels. The zero-frequency mode is simple for ρ>0 by graph connectivity. The first-order vector can be chosen imaginary by conjugation symmetry, and minimizing the quadratic energy determines its correction. The spatial mean of χ for each label can be set to zero because a nonuniform vector of label means adds a separate nonnegative graph cost. At h=0 this convention fixes the extra constants. Write v=√K. By stationarity of the minimum,

    α = ∂ log v/∂ log ρ = (ρh)² ⟨χ Mχ⟩ / K ≥ 0.

The contribution comes from the graph energy required for neighboring labels to have different spatial correctors. It vanishes if every label shares the same bond sequence. For the balanced tour in [R718](../../round718/mixing/report.md), the h=0 minimizer satisfies Δχ₀=c²/b−1. Expanding about it gives

    K = c² + (ρh)² ⟨χ₀ Mχ₀⟩ + O((ρh)⁴).
    α = 6.77759715 (ρh)² + O((ρh)⁴).

This expansion holds for a fixed 125-step period in sites. Its leading term overstates the effect at the larger h values. The cell minimization retains all orders there. Taking h→0 at fixed macroscopic wavelengths recovers the smooth shared coefficient. Taking the long-wave limit at fixed h retains the finite graph penalty.

| h | Physical period | v at ρ=1 | α | α/h² |
|---:|---:|---:|---:|---:|
|0|0|.71276819|0|6.7776 limit|
|.002|.25|.71277784|.00002704|6.7590|
|.004|.5|.71280663|.00010726|6.7038|
|.01|1.25|.71300187|.00063459|6.3459|
|.02|2.5|.71362536|.00215034|5.3758|
|.04|5|.71547390|.00572333|3.5771|
|.08|10|.71980449|.01232210|1.9253|

[cell.py](cell.py) uses the actual bond and neighbor tables from R741 via R769. Differencing log speeds at ρ=1±.001 agrees with α to 6.1×10⁻¹⁰ absolute. Uniform and identical-sequence controls give zero to numerical precision. [bloch.py](bloch.py) independently solves the complex 15,625-component Bloch problem using the mean-zero Schur complement. At h=.04 the phase speed relative to the cell limit differs by −8.24, −2.06, −.514, −.128 ppm for k=.06,.03,.015,.0075. The last sensitivity is .00572344. At h=.08 it is .01232231. This verifies the frozen-background acoustic calculation. The finite-k dependence also means a general pulse can disperse.

## A conditional exterior ray prediction

Take the resolved acoustic branch in a slowly varying static exterior. Require physical period and inverse gap length much smaller than wavelength, which in turn is much smaller than the background scale. The leading local Hamiltonian is

    ω² = c² p_perp² + v(ρ,h)² p_z².

At finite h a varying field sρ alone generally fails to solve the microscopic equations. It requires cell correctors. At leading order in slow background gradients the local cell is evaluated at the macroscopic amplitude. Corrections to the background, mode conversion, finite wavelength and terms with derivatives of the medium are omitted. The following is a predicted leading response of that branch, without a full evolving lens simulation.

Set Z=cz/v(1,h), so the asymptotic sound speeds agree in x and Z. Prescribe the weak monopole ρ=1−A/√(x²+Z²) with A=c×.8879636368 from the W profile as an illustrative normalization. This solves the leading static anisotropic exterior equation to first order. A real localized source at finite h could have a different A. The first-order travel-time functional along a straight reference path of stretched length element dℓ and direction n has excess

    δT = (αA/c) ∫ n_Z² dℓ/r.

Thus even a finite-period lens gives no leading effect on a purely transverse path. For endpoints (b,−H) and (b,H), integration and differentiation with respect to impact parameter give

    δT = 2αA asinh(H/b)/c,
    inward change of ray angle = 2αA H / [b √(H²+b²)].

The angles refer to the incoming and outgoing tangents in asymptotically calibrated coordinates. For this axial path the difference between tangent and wave-normal angles enters at second order. Numerical shooting in [rays.py](rays.py) instead interpolates the full cell speeds and integrates the ray equations between fixed endpoints. For b=1000, H=4000 the results are

| h | Angle (radians) | Linear prediction | Excess coordinate time | Linear prediction |
|---:|---:|---:|---:|---:|
|0|0|0|0|0|
|.002|3.3184×10⁻⁸|3.3201×10⁻⁸|.00010055|.00010057|
|.04|7.0275×10⁻⁶|7.0284×10⁻⁶|.0212901|.0212911|
|.08|1.51315×10⁻⁵|1.51319×10⁻⁵|.0458387|.0458389|

At b=5000 with H/b fixed the .04 angle is 1.40565×10⁻⁶ and the delay .0212909. These are coordinate propagation differences with the same material at infinity. The observation is a material correction to a neutral scalar mode. Evidence for an actual photon, an independent tensor degree of freedom, or a universal gravitational delay would require additional mechanisms.

Run `sh replay.sh` locally. See [protocol](protocol.md), neutral checks (`neutral.txt`), cell (`cell.txt`), Bloch (`bloch.txt`), rays (`rays.txt`).
