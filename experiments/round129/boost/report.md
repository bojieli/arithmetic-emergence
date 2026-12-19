# A revised scalar interaction gives the binding shift the same limiting time dilation as the carrier

At 0.68c the expected moving rate is 0.73321 times the rest rate. In the earlier model the binding correction alone **grew** to 8.71 times its rest value. Changing which links couple to a shared scalar field reduces that factor to **0.73435** for the first harmonic at ε = 1/8. The rest binding and the free dispersion stay the same. This comparison uses fixed action and stationary profiles moving uniformly through a weak-field envelope model.

## What a clock would register

Write Ω for the free carrier frequency at momentum p. Along the moving center the measured frequency is Ω − v·p − ν, where ν is the positive detuning produced by binding. The correction is very small. In the above example the rest frequency is 0.46467482 minus 0.0000016632, and the moving frequency is 0.34068051 minus 0.0000012214. A test based only on the total rate could miss an incorrect law for binding.

We test the dimensionless residual Γν(v)/ν(0) − 1 with Γ = (1 − |v|²/c²)^(−1/2). A positive residual means the magnitude of the correction exceeds the relativistic prediction. Each interval below covers harmonics 1 and 2, two actions, and motion along the untwisted W axis, the twisted X axis and the XW diagonal.

* At 0.68c the residual spans +0.0620% to +0.1572% for ε = 1/8. At ε = 1/32 this falls to +0.00386% through +0.00978%.
* At 0.9c the residual spans −0.6734% to +0.2633% for ε = 1/8. At ε = 1/32 it spans −0.04084% to +0.01636%. For harmonic 2 at ε = 1/8 and full action, the transverse result is −0.6733% and the diagonal result +0.2327%.
* The coarse ε = 1 axial residual spans +13.0% to +14.4% at 0.68c. Refinement matters. Every requested velocity was accessible on the selected rising branch.

The shift itself fell by about sixteenfold at quarter action. At ε = 1/8 changing the action changed the normalized moving ratio by at most 9.2 × 10⁻⁷ across these directions and speeds. The nearly quadratic reduction in the velocity residual with ε is consistent with the dispersion and scalar-charge expansion in this carrier sector.

## Why the new coupling matters

Use the [five-residue affine dispersion](../../round128/boost/report.md) with axial alias zero. Write Lₙ for the positive Laplacian using n successive generator steps, K = 0.20890894205034952 ε², J = 1.20890894205034952 − K, and q = 0.2 ε p. On the lowest transverse Bloch eigenvector u of L₁ the vacuum operator K L₁ + J L₅ has eigenvalue λ. The [revised scalar density](../../round128/control/report.md) uses

    E = K ⟨u, (0.8 L₁ + 0.2 L₄) u⟩.

L₄ and L₁ agree on the fast cell at rest because four steps equal one reversed step modulo five. L₅ then contributes zero. Consequently E = λ at rest. At nonzero twists we use the actual vector expectation. The orthogonal component of L₄u reached norm 0.298 in the scan. Taking a separate lowest eigenvalue of L₄ would discard the shared eigenvector condition. At first order, excursions into the orthogonal subspace make no contribution to the eigenfrequency derivative of an isolated branch.

For checker values A = 84.79318771573914 and B = 35.209983648649875 define f′(s) = 0.2 log|s| − 0.8, η = 1 + 0.04 f′(A), and e = 2(1,η,η,1)/(1+η). Use the physical mean field ε eₙ Φ at tick n. Linearizing the charged transfer in Φ with γ = 0.001 gives

    x = 2 + 0.04 [f′(A) − λ + 2γ e₀ E Φ]
    y = 2 + 0.04 [f′(B) − λ + 2γ e₁ E Φ]
    F = [(xy − 2)² − (x − y)²]/2 − 1
    Ω = arccos(F)/(0.8 ε)
    α = −∂ΦΩ at Φ = 0.

We solve ∇Ω(p) = v before computing D = Hess Ω(p)/2. The derivative of Ω − v·p at fixed v is −α by stationarity. At rest α/(γΩ) differs from unity by 17 and 21 parts per million for ε = 1/8, decreasing to about 7 parts per million at ε = 1/32. We normalize each case by the actual rest response. Rest binding agreed with the earlier prescription to within 10⁻⁸ relative for all actions and spacings tested. This does not imply an exactly unit microscopic normalization.

## Fixed action and the moving scalar

Let Eⱼ be the tick average of e⁽ʲ⁾ (pointwise powers), Bₛ = E₂(J + 0.04K), Z the reciprocal of the mean of 1/(eₙeₙ₊₁), and c² = Bₛ/Z. For a rigid profile moving through the scalar field we solve

    −Dᵢⱼ ∂ᵢ∂ⱼ ψ − α Φ ψ = −ν ψ
    −Bₛ [Δ − (v·∇)²/c²] Φ + ε² E₆ Φ⁵ = α |ψ|².

The scalar equation retains the restoring force of the sextic potential. The laboratory integral of |ψ|² is I, with reference actions 361340.22258 and 283697.17749 for the respective harmonics. Stretch the moving coordinate along v by Γ with the matrix T. The scalar Laplacian becomes isotropic and the stretched norm becomes ΓI. Diagonalize TDT, choose its Y component D₀ as reference and let dᵢ be its eigenvalues divided by D₀. Set

    R = 4π Bₛ D₀/(α² Γ I)
    Φ₀ = D₀/(α R²)
    β = ε² E₆ Φ₀⁴ R²/Bₛ.

In stretched coordinates divided by R, write Φ = Φ₀ b and ψ = [ΓI/(4πR³)]^(1/2) a. The equations reduce to

    −Σ dᵢ ∂ᵢ² a − b a = μ a
    −Δ b + β b⁵ = a²
    ∫a² = 4π
    ν = −μ D₀/R².

Hence the moving-to-rest binding ratio equals

    |μ(v)/μ(0)| Γ² [α(v)/α(0)]⁴ D₀(0)/D₀(v).

In the limiting dispersion D₀ falls as 1/Γ and the longitudinal coefficient falls as 1/Γ³. The stretch therefore restores isotropic kinetics. The revised density samples only short bonds whose leading term is independent of physical momentum. The derivative of the square-root dispersion then gives α(v)/α(0) → 1/Γ. These factors keep R and Φ₀ unchanged and give ν(v)/ν(0) → 1/Γ. In the original coupling the fifth links contributed to the scalar density, leading to α(v)/α(0) → Γ and a dilute binding ratio Γ⁷. The change was deliberately designed to remove that term.

## Numerical checks and limits

Axial runs (`results.json`) use a mass-constrained Newton solver with even polar harmonics through degree six. Directional runs (`offaxis.json`) use the full XW Hessian and independent Y curvature, with mixed Y derivatives zero by reflection. They retain all reflection-even real spherical harmonics up to degree four in the principal frame. Both use log-radius finite elements with steps 0.02 and 0.01, an exterior multipole Robin condition for b and the same finite radial range. The directional results also include W as a cross-check. Their checks arrays store μ, normalized mass, transverse and longitudinal rms distances in the principal frame, peak b, nonspherical weight, Newton iterations and update norm.

* The axial transfer slope agreed with a direct centered bias difference within 4.8 × 10⁻⁷ relative. The axial analytic longitudinal curvature agreed with finite differences to within 9.7 × 10⁻⁷ relative.
* Directional velocity errors stayed below 1.8 × 10⁻¹⁰. Doubling the momentum difference step changed derivative entries by under 10⁻¹⁰ in units of the Y curvature.
* Raising the directional angular cutoff from degree two to four changed μ by at most 4.1 × 10⁻⁵ relative. Halving the radial step changed it by at most 4.7 × 10⁻⁵. The two W solvers agreed on the normalized binding ratio to within 1.3 × 10⁻⁷ absolute. These are refinement checks, not rigorous error bounds.

The scalar peak stayed below 0.0146. The linearized interaction omits saturation, whose fractional correction to Φ at this peak would be about 0.00011 for Φ/√(1+Φ²). The source derivative changes too. This omission can matter at the level of the finest residuals. Only two harmonics at zero axial alias and three directions were examined. The calculation does not resolve higher bands, radiation, dynamic stability, or whether the complete nonlinear microscopic rule carries a traveling bound state. It tests a proposed scalar mechanism for time dilation of a binding correction. It cannot establish gravitational covariance.

Run `sh replay.sh` here with Python 3 and a C++17 compiler. It verifies the [protocol](protocol.md), recomputes both scans in a temporary directory and compares the JSON files byte for byte. The earlier normalization data are in legacy.json (`legacy.json`). Floating-point implementation differences on other platforms may affect exact byte matches.
