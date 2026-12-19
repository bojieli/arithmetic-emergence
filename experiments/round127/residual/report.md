# Does the dilute profile satisfy the microscopic recurrence locally?

**A small correction to the internal cell is essential.** Across 144 sampled neighborhoods, the bare charged residual reached 122 times the local binding scale. After one correction, the worst charged root-mean-square residual was 0.572% of that scale. Its component along the slow charged mode was at most 0.377%. The largest neutral residual was 0.379% of its local source scale.

The test evaluates the actual microscopic stencil on interpolated profiles. It gives local consistency evidence. It cannot establish an exact bound state, a stable orbit over millions of ticks or spontaneous capture.

## Prescription and units

Use the [R125 radial shapes](../../round125/dilute/protocol.md) and [R126 physical conversion](../../round126/scale/report.md) for the sixth-power local potential S⁶/6, affine carrier, γ = .001 and positive bond law. The short weight is K₀ ε², the long weight is 1+K₀−K₀ ε² and the microscopic time step before rescaling is .2. No residual quartic term, external drive, boundary images or mean cancellation is included.

For counter harmonic r = 1 or 2, write the physical deviation as

    d_i(n,z) = m_i(n) + Re[ c_i(n) exp(2πi r z/5) ].

The temporal slope of the affine force is uniform in space. The interaction depends on the charged wave through its counter-averaged squared differences and a force linear in that wave given the neutral field. Consequently these two components close exactly. A y step multiplies the neighboring complex amplitude by exp(2πi r x Δy/5), including the true fifth stride. Real and complex components here are respectively a counter mean and a real cosine amplitude.

Let u and b denote the unit-mass radial matter and mediator shapes at ρ = |X|/R, with R, F and U the R126 radius, field and action-amplitude scales. The initial candidate has

    m = ε F b(ρ) e_n,
    c = ε U u(ρ) χ_x a_n / √ζ.

Here χ has unit spatial peak, a is the unit initial Floquet mode, e has unit temporal mean, and ζ converts squared cosine amplitude into action density. At the temporal boundary m repeats after four ticks. The charged amplitude acquires the phase exp[−.8i ε(ω + Δω)], with Δω = μ D/R² negative, D the averaged dispersion curvature coefficient and μ the dimensionless envelope eigenvalue. No phase adjustment was fit to the residual.

At each slow coordinate keep all five fast x classes and four time indices. A physical neighbor advances both its class and its slow coordinate by the actual step, .2 ε or ε. Interpolate the radial data with eight samples in log radius. Evaluating all classes at one continuous coordinate defines a local two-scale extension. A real lattice selects the corresponding class at each point. These tests do not enumerate the full lattice.

## What is evaluated

Let L₀ and L_r denote the ordinary and magnetic positive Laplacians. T = I−L₀/C, S = Tm, β = S/√(ε²+S²), and the mean density on incident links is

    M_i = ½ Σ_j w_ij [ (S_i−S_j)² + ½ |c_i−phase_ij c_j|² ].

Write B₀(S) or B_r(c) for the corresponding difference with endpoint weights w_ij(β_i+β_j). The acceleration residuals are

    R_m = (δ² + L₀ − f′)m − T { γ [β′ M + B₀(S)] − S⁵ },
    R_c = (δ² + L_r − f′)c − γ B_r(c).

These formulas use the full nonlinear edge term, including neutral feedback and spatial variation of β. A separate real calculation expands all five counter samples and directly applies P, T, the edge energy derivative and time stepping. In three verification neighborhoods the largest discrepancy between that real residual and the angular reconstruction was 1.74 × 10⁻¹⁶ in acceleration.

For each component use the 20-entry carrier vector v equal to e or χa. A projected coefficient is (v*,R)/(v*,v) using the complex inner product once. The full coefficient is ‖R‖/‖v‖. Normalize these coefficients by the following physical local scales.

    neutral = ε³ α U² u(ρ)² / mean(e²)
    charged = ε U u(ρ) |Δω| / [√ζ (dω/dλ)].

Here α is the homogeneous charged frequency shift per normalized scalar field. The first expression is the projected matter forcing in the microscopic equation. The second follows by converting a frequency displacement into a spatial-eigenvalue displacement. Neither denominator is the large bare carrier acceleration. The absolute one-tick error bound is .04 max(|R_m| + |R_c|) over the time and x classes, valid for all counter phases when both preceding slices of the trial state are given exactly.

## Local correction

At each coordinate freeze only the slow shifts, keeping the fast x permutations, y phases, temporal recurrence and the unperturbed carrier frequency. Call this finite matrix H. It annihilates the corresponding vector v. Solve

    H δ + v ξ = −R,     v* δ = 0.

Add δ to the local trial vector. When applying the full stencil again, compute the correction afresh at every neighboring slow coordinate. This preserves spatial derivatives of the correction. A raw radial envelope changes across a short x or y step. Its first derivatives generally drive other internal eigenvectors more strongly than the second-derivative binding term. The correction cancels that mismatch without changing the prescribed projection.

The maximum relative changes in the charged and neutral vectors were .000141 and .0000135 respectively. The largest sampled bound on absolute physical deviation after correction was .03852, safely within the unit affine neighborhood at these samples. The largest one-step error bound after correction was 3.80 × 10⁻¹². Before correction it reached 7.33 × 10⁻⁸.

## What remains after correction

The main sweep uses both harmonics, ε = 1 and 1/8, and dimensionless radial masses N = 1, 1/2 and 1/4. It samples ρ = 1, 6, 12, 20 along x, W and the body diagonal. At ε = 1 and N = 1 the first harmonic has worst full charged error .5712% and projected error .37475%. At N = 1/4 these become .5345% and .37635%. Making the profile more dilute reduces absolute errors but leaves an angular discrepancy.

The R126 radial ansatz replaces the true directional curvature by its average. The predicted signed residual from this substitution, normalized by the binding scale, is

    −(D_W−D_x)(cos²θ−1/3) [u″(ρ)−u′(ρ)/ρ] / [u(ρ)|μ|],

where θ is the angle from W. At ε = 1, N = 1/4 its worst absolute difference from the measured real projection is below 1.31 × 10⁻⁵ across both harmonics. This identifies a remaining error that further correction orthogonal to v cannot remove. At ε = 1/8, N = 1 saturation effects are more significant and this angular formula alone misses up to .00238 of the charged scale. At the same ε with N = 1/4 the worst charged projection is below .000065. The scaled sizes change with ε even at fixed N.

## Controls and limitations

At ε = N = 1 and harmonic 1, halving the radial log step .01 to .005 and then .005 to .0025 changes the real charged projection by at most 3.54 × 10⁻⁵ then 8.85 × 10⁻⁶. The corresponding neutral projection changes are 2.37 × 10⁻⁴ and 5.99 × 10⁻⁵. The outer neutral source is small, making relative errors there especially sensitive to interpolation and subtraction.

The preregistered single correction is the primary calculation. A second pass was explored at ρ = 6 along x. For the first harmonic at ε = N = 1 the full charged error fell from 19.97 before correction to .00229 after one pass and .000694 after two. At ε = 1/8 and N = 1/4 the second pass instead raised the error to .0643. There the binding scale is tiny and the second pass repeatedly differentiates corrected data through a poorly conditioned cell inverse. The result is consistent with amplification of numerical errors. Higher precision or a smoothed corrector would be needed before attributing this loss solely to roundoff. The second pass is not used to improve the headline figures.

The estimates cover only selected directions and radii. They are neither global residual bounds nor stability estimates. Over a binding time a systematic projection error can accumulate, and unstable untested modes could amplify an arbitrarily small local residual. The anisotropic slow envelope is the natural next correction to test.

## Replay

Run `shasum -a 256 -c protocol.sha256`, `python3 run.py` and `python3 assess.py`. The standard-library code uses the stored R126 coefficients and calls the R125 radial solver in memory with its iterate returned for interpolation. results.json stores each neighborhood, local normalization, projected and full errors and correction norms. assessment.json contains maxima, grid checks and second-pass controls.
