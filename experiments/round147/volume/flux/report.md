# The initial momentum label does not determine the subsequent trajectory

A positive axial phase in the initial field gives a nonzero signed-charge current. Its integral agrees increasingly well with the circular center on larger tori. The prescribed line with speed c²k/.90 can end more than one physical length unit away. For the anisotropic preparation this discrepancy matters more to the clock score than the circular estimator at L=120.

## Exact free current

Let δ=.2/d, ε=1/d, β=((1+1/r)/2)², g=(1,r,r,1) repeating. At fixed time the canonical momentum half kick is

    P → P − (δ/2ε²)g² L U.

At the position drift U → U + δP/(gg′), the local charge −Im(conj(U)P) is unchanged. At the kick each oriented positive W bond i→j of physical length ℓ carries signed transfer (δ/2ε²)g² wᵢⱼ Im(conj(Uᵢ)Uⱼ). Its contribution to the first moment on a line is ℓ times this quantity. On a torus this defines a flux that counts transport across the seam with the physical bond length. Summing two adjacent half kicks, using Parseval, gives for one interval

    ΔX = δ [gₙ² J(Uₙ) + gₙ₊₁² J(Uₙ₊₁)]/(2Q),
    J(U) = Σ δ[K sin(δp) + 5H sin(5δp)] |Û|² / ε².

Here p is axial wave number, the sum runs over all modes and bands, and Q is the total canonical signed charge. We take unitary normalization or divide both sums by the volume. This identity is exact at γ=0. In the code the integrated current over one sampling interval is accumulated as a quadratic form in the mode's initial (U,P). At L=120 the recomputed charge path and drift sensor differ from the original spectral calculation by at most 1.78×10⁻¹⁴ in position or absolute complex amplitude.

Define X at zero by the same launch phase derivative used for the metadata line. This convention makes the integrated flux a comparison with that line. A finite torus has no distinguished unwrapped position. Its circular moment at launch can differ. The flux is also a global observable. Tracking it would require information about currents throughout the volume.

In the long wavelength limit the stroboscopic canonical drift coefficient is β. For P₀=−iαU₀, the initial flux velocity approaches c²〈p〉/(βα), where 〈p〉 is the mean under |Û₀|². Over time the canonical intensity is generally variable. In the limit its mode factor is cos²(ωt)+(βα/ω)² sin²(ωt), with ω²=m²+c²|p|². Thus replacing the current by its initial value is not an identity, even in the limiting Klein–Gordon equation. For a pure positive-frequency launch the mode intensities are constant stroboscopically, but the corresponding integrated charge depends on frequency.

## Tests at T=30

The primary launch uses k=.125 or .20 with transverse widths .30 and axial .20. The box length is physical. X values refer to L=120. The last column compares |X_circular−X_flux| at L=360 and 120.

| d | k | X circular | X drift | X flux | Error ratio |
|---|---|---|---|---|---|
| 2 | .125 | −2.106 | −2.779 | −2.069 | .12 |
| 2 | .20 | −3.039 | −3.902 | −2.979 | .13 |
| 8 | .125 | −1.919 | −2.779 | −1.880 | .12 |
| 8 | .20 | −2.742 | −3.902 | −2.680 | .13 |

Both forecasts hold across all four comparisons. The initial-speed line misses by .71 to 1.22 at focus. The circular-to-flux disagreement shrinks by over 85% when tripling L. All first circular resultants exceed .71. At L=360 the measured delay relative to flux-path prediction is .99964 and 1.00429 at d=2, .96027 and .96154 at d=8. The corresponding fractions of samples within ±5% are .213, .187, .333 and .347. An endpoint near unity does not establish the elapsed time law throughout the experiment.

See [plan](plan.md), raw summary (`out.log`) and scores (`results.json`). Run python3 run.py in this folder, with the parent files in place. To rebuild the finite-volume records from scratch, omit the .data files from a fresh copy first. The solver uses C++17 and the system Hermitian LAPACK eigensolver.
