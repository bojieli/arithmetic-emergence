# R1023 · Can a rigid clock's scalar self field explain the directional shift?

**The calculation recovers the P sign reversal but fails the two-ppm test.** The phase-averaged field predicts −6.018 ppm at A and +22.817 ppm at B. The projected phase residuals after subtracting laboratory motion and the free wave are −7.076 and +10.998 ppm. A second failure is more direct. The tracked scalar field at A has a −32.9 ppm directional term for P and −9.1 for M, even though their projected residuals are −7.1 and +1.1. Assigning one unit of local clock gain per unit of central scalar change is inadequate.

## Comparison

[Protocol](protocol.md). Coarse clock scores were already known. No calibration was performed. Use R36 and half the plus-minus difference. All results are slopes over 480–680 in ppm, with the R1015 matched-path free contribution removed (−1.431930 at A, −1.221367 at B). The tracked mean column integrates the spatially interpolated label mean in saved records. The last two use R1000 velocity ratios from lab speeds with the isolated phase relation for that detector. Agreement with the phase would additionally assume a unit response to the change in the self field.

| Case | Graph linear | Graph quadratic | Transport | Self prediction | Tracked mean | Overlap | Projection |
|---|---:|---:|---:|---:|---:|---:|---:|
| R969 A W | +.450 | −.189 | +.749 | +1.010 | +1.602 | +1.116 | +.760 |
| R969 A M | −.469 | −2.641 | +4.111 | +1.001 | −9.123 | +7.928 | +1.055 |
| R969 A P | −7.561 | −2.778 | +4.322 | −6.018 | −32.909 | −8.577 | −7.076 |
| R990 B P | +23.799 | −.632 | −.350 | +22.817 | +19.555 | +12.568 | +10.998 |

Initial scores (`compare.txt`). Subtracting the rest mean at equal overlap phase changes the tracked result by at most .267 ppm. At P the change of site is +28.835 predicted, +52.464 measured in the tracked scalar and +18.073 measured by projection. Correct coarse signs for projection are exploratory. In particular the apparent agreement for M coexists with a wrong scalar sign.

## Derivation

At given physical radius r take the restored R494 periodic profile F including the 1 vacuum. This assumes the prepared scalar-stripped body has already rebuilt the isolated stationary profile. Write M=L/8 and ⟨·⟩ for the internal label average. The nonlinear scalar source S(X)=½⟨X M(X²)⟩ drives the neutral wave with sign −S. Translate the body rigidly by a along the axial coordinate. At relative coordinate z let Dᵢ(a+z)=hχ₀ᵢ be the actual box-centered series primitive of c²/Bᵢ−1. Use

    X = F + δ,       δᵢ = Dᵢ(a+z) Fᵢ′(r) z/r.

Average the following static response over 13 equally spaced phases. The source is cubic, the profile has harmonics up to four and the quadrature is exact for that phase dependence. By self-adjointness of M the perturbed source through order two is

    ΔS₁ = ⟨δ [½ M(F²) + F MF]⟩,
    ΔS₂ = ⟨½ δ² MF + δ M(Fδ)⟩.

For a rigid unperturbed center the unchanged S(F) cancels between translations. Approximate the self field by the static inverse Laplacian acting on ΔS/c². The 3D Green function is −1/(4πr). At fixed z, cylindrical integration converts ρ dρ/r to dr. Thus

    m_graph(a) = −1/(2c²) ∫ dz ∫[|z|,R] dr (ΔS₁ + ΔS₂).

The separate transport correction follows the R1015 effective scalar compliance f=D_forward χ̄ from the coupled vacuum static problem. Linearize axial scalar flux as c²(1−f)∂z m. For the unperturbed mean m₀=⟨F⟩ this adds ∂z(f ∂z m₀) to the Poisson right-hand side. Integrating by parts gives

    m_transport(a) = −½ ∫ dz f(a+z) z² ∫[|z|,R] m₀′(r)/r³ dr.

This truncates the unbounded Green integral after integration by parts. A constant speed change or a reflection-even environment around the original site gives zero odd contribution. The transport correction is heuristic. It uses the vacuum screened response while the graph source uses the original series strain. There is no closed derivation of the two terms together in a nonlinear rotating background. In particular we omit correlations between the optical fields and the spatial flux, and no self-consistent variation of the radial profile is solved.

[Code](model.py) evaluates radial integrals cumulatively at spacing .08, R=96, uses site-centered graph products and bond-centered transport, and interpolates the translated answer along the two nominal R945 trajectories. Integrate the half difference by trapezoids and fit its slope. Initial body phase and the actual rest velocity are absent from the forecast. No measured trajectories enter it.

## Checks and alternative assumptions

- Scalar reconstruction and convergence (`sensitivity.txt`). The unperturbed P mean minus vacuum is −.100879 versus −.100860 from the Poisson integral. Halving radial spacing changes either P prediction by less than .0003 ppm. Integrating to 160 changes either by less than .045. The omitted cubic term (`audit.txt`) contributes under .002 ppm. Neutral gradients alone give +2.581 and +.455 ppm including transport. Charged gradients give −4.450 and +22.067, indicating which channels generate the reversal in this closure.
- Subtracting the R1004 weighted preparation shift per label leaves ΔS₁'s integrated response unchanged. Every constant shift multiplies a kernel odd in z. The quadratic term changes P by −.314 ppm at B, whereas measured projected and overlap changes (`../../round1004/body/latest.log`) are +.309 and +.236 ppm. The small magnitude is compatible with centering having little influence. The detailed change has the wrong sign.
- Measured paths (`paths.txt`) yield −6.077 and +21.166 ppm for P. This does not close the gap. Taking a distributed detector (`extended.txt`) proportional to radial carrier intensity gives −1.039 and +17.677. Here the scalar Green factor 1/r is replaced by the potential of the normalized spherical weight by the shell theorem. The transport derivative is multiplied by enclosed weight.
- Replacing the series primitive by the entire static screened displacement changes P to −10.895 and +3.781 ppm. Projecting out that displacement's label mean gives +.780 and +1.685. These are response sensitivities with the same scalar transport. They illustrate the unresolved dependence on microscopic relaxation. The controls were run after the primary prediction.

## Prospective records

Forecast file (`forecast.txt`), [orientation](orientation.md) and hashes (`freeze.sha256`) predate local availability of the following clock outcomes. Below are predicted odd lab-adjusted projected shifts **including** the matched free incident wave. No velocity prediction is made. A single counter shift of P is a common phase change to every harmonic before multiplying by its individual D. All phase averages are therefore invariant, checked in audit.txt (`audit.txt`). This rules out any predicted R1021 shift relative to R990 within the model.

| Case | W | M | P |
|---|---:|---:|---:|
| R985 fine B | +.334 | +1.728 | +4.694 |
| R1014 fine A | +.185 | +2.454 | +1.338 |
| R1021 rotated coarse B | — | — | +21.596 |

Run `sh replay.sh` here to update current scores (`latest.txt`) from available records, or `sh replay.sh full` to recompute the frozen table and controls. The fine P A−B forecast is −3.356 ppm. These are falsification targets for this closure. Neither the Green function calculation nor the favorable signs establish an emergent metric or a universal scalar-age relation.
