# What would it take to simulate the dilute bound profiles?

For the least dilute of the [R125 radial profiles](../../round125/dilute/protocol.md), the predicted root-mean-square radius is **8,207 sites for counter harmonic 1 and 6,770 sites for harmonic 2** at ε = 1. Resolving a single radian of binding phase takes about 1.78 million and 1.40 million updates respectively. A much smaller packet at the same weak amplitude has far too little attraction to balance its gradient energy. These are scale estimates for a proposed stationary envelope, without a demonstration of microscopic stationarity or spontaneous capture.

## From sampled waves to envelope coefficients

Use the five-counter affine carrier, γ = .001, [R118 interaction](../../round118/finite/report.md), and local energy S⁶/6 with a possible residual δ S⁴/4. The short weight is K = K₀ ε², the fifth weight H = 1+K₀−K, and microscopic time and spatial steps in the scaled coordinates are .2ε. Lengths and times below use those model coordinates. They have no assigned SI units.

For an envelope ψ normalized to action density, scalar displacement Φ and carrier frequency ω, use the proposed energy above rest

    ∫ [ D |∇ψ|² + B |∇Φ|²/2 + b₆ Φ⁶/6 + δ E₄ Φ⁴/4 − α Φ |ψ|² ] d³x.

Use the unit-mean fast temporal mode e and E_j = mean(e^j). The static stiffness B = E₂(H+.04K). The physical perturbation is ε e Φ, so b₆ = ε² E₆ after dividing the action density by ε⁴. Omitting that ε² would compare different laws. The analytic expansion assumes a weak and slowly varying field.

The calculation independently multiplies four temporal transfer matrices to obtain ω and its derivative with respect to the spatial eigenvalue λ. The longitudinal Schrödinger coefficient is D_W = ε²(H+.04K) dω/dλ. For each transverse direction replace K in the second term by K times the lowest magnetic-cell Bloch curvature, normalized so a free unit step has curvature one. run.py uses both x and y twists with extrapolated symmetric curvature. The scalar radial approximation takes D = (D_W+2D_transverse)/3. At ε = 1 the longitudinal and transverse coefficients differ by .680% and .435% for the two harmonics. Radial averaging omits this anisotropy.

Normalize the internal profile x to unit peak and the complex Floquet waveform a to a₀ = 1 with a_(n+4) = exp(−iθ) a_n. The perturbation ε times a real cosine amplitude u has action density ζu², averaged over the internal states, where

    ζ = Im(a₋₁) mean(x²)/(2 × .2 ε),
    α = γ λ mean(x²) mean(e |a|²)/(2 ε² ζ).

Thus α measures the shift of frequency, including its absolute normalization, as in [R125/active](../../round125/active/report.md). At ε = 1 the values (ω,D,B,α,ζ) are (.464840,1.08131,1.00836,.000465178,.0700302) and (.537574,.936982,1.00836,.000538096,.0744134). The integrated envelope action here uses physical volume and the counter average. A sum over every microscopic entry has a different normalization.

## Dimensional conversion and checks

Let a(ρ), b(ρ) be the real normalized radial profiles solving

    −Δa − b a = μ a,    −Δb + N⁶ b⁵ = a²,    ∫ ρ² a² dρ = 1.

Here N is the dimensionless radial mass parameter used in R125, unrelated to a simulation box length. Define

    R₀ = [ b₆ D⁴/(B α⁴) ]^(1/6),    F₀ = D/(α R₀²),    A₀² = B F₀/(α R₀²).
    R = R₀/N,    Φ = F₀ N² b(r/R),    ψ = A₀ N² a(r/R).

Substitution gives the stated dimensionless equations. The physical action is 4π A₀² R₀³ N. The detuning is |μ|D/R². The binding energy per action is a separate quantity E D/R², where E is the normalized radial energy. The conservative peak estimate maximizes over the four fast samples the sum of the neutral and charged peaks,

    ε [ e_n F₀ N² max b + |a_n| A₀ N² max a / √ζ ].

Here a_n is the temporal waveform, while a(ρ) denotes the radial shape. An independent Gaussian trial in the linear mediator limit predicts normalized rms radius 9.210 and |μ| = .07958. The N = 1 radial result is 9.367 and .07971. The trial is a scale cross-check only.

## Size, timing and refinement

At ε = 1 and N = 1 the first harmonic gives radius 1,641 physical units, peak deviation about .0344, carrier period 13.52, and detuning 2.807 × 10⁻⁶. The one-radian binding time is 356,285. The second gives radius 1,354, peak .0389, carrier period 11.69 and one-radian time 279,728. A complete beat takes 2π times as long. The rest carrier has zero visible axial momentum. A useful length comparison is the wavelength of a long neutral wave at the carrier frequency, 2π√(B/Z)/ω, about 13.57 and 11.74. Z is the temporal stiffness. This length differs from the envelope wavelength 2πR/√K_radial, about 6,755 for the first harmonic. K_radial is the dimensionless integrated squared gradient of the radial profile.

At ε = 1 and N = .25 the first radius increases to 6,498, with peak .00219 and 27.9 million ticks per radian. Reducing N makes the weak-field approximation better and the trajectory longer. At ε = 1/8 and N = 1 the radii are 900 and 742, but their site counts are 36,006 and 29,667. Keeping N fixed changes physical action under refinement. Holding the first harmonic's ε = 1 action of 361,340 fixed instead gives N ≈ .3814 at ε = 1/8, radius 2,336 and 24.0 million ticks per radian.

At the first reference point the detuning fraction is 6.04 × 10⁻⁶. The estimated squared ratio of light-crossing time to binding time is 2.10 × 10⁻⁵. The change from replacing b(S) by its linear slope at the peak is about 6.86 × 10⁻⁵. The axial fourth-order spatial correction at the rms envelope momentum is of order 10⁻⁷. These small parameters support the scale separation. They do not bound secular error, instabilities in other modes, radiation or a finite box's neutral offset. The local peak is well inside the intended unit affine neighborhood.

## Sensitivity to a residual quartic potential

The coefficient entering the normalized radial scalar equation is

    q₄ = δ E₄ F₀² R₀² N² / B.

For N = ε = 1 the residual quartic force equals the sextic force at the core for δ ≈ .0001367 and .0001657 respectively. This comparison weakens as N⁴ at smaller N. For a finite exterior aperture the first-order added loss of normalized flux is q₄ ∫ρ² b³ dρ. Out to 20 rms radii of the unperturbed solution, 1% extra loss corresponds to δ ≈ 1.75 × 10⁻⁵ or 2.12 × 10⁻⁵. Re-solving both coupled equations at these coefficients gives .978% direct quartic loss. At the first harmonic's core-equality coefficient the direct quartic loss is already 6.66% at that aperture, yet the rms radius grows only 1.43%. Contamination changes the inferred exterior flux more strongly than this core size.

As a sensitivity example, δ = 3.96 × 10⁻⁵, comparable to the magnitude of the slow cubic restoring coefficient in the original [logarithmic reduction](../../round117/scaling/report.md), gives 2.16% added quartic loss for harmonic 1. Restoring the logarithmic law would also change other terms. The affine prescription has no residual on-site quartic unless one is explicitly added. The coefficient-one quartic of R124 is far outside this small-contamination comparison.

Any positive δ destroys a strictly positive asymptotic flux on the decaying radial branch. A nonzero limiting flux would give b proportional to 1/ρ, so the exterior integral of ρ² b³ would diverge logarithmically. This contradiction does not rule out a large finite-radius signal. The numerical outer condition approximates a Coulomb tail at a finite radius and cannot by itself settle the infinite-radius question.

## Could a compact launch approach this branch?

For a lower-band Gaussian cosine peak u in microscopic deviation units, envelope width w and shape exp(−r²/(2w²)), the action is M = π^(3/2) ζ (u/ε)² w³. Even before sixth-order screening, the absolute Coulomb attraction divided by gradient energy in this reduction is

    α² M w √(2/π) / (12π D B).

At ε = 1, u = .1 and w = 9.5 the ratios are 1.33 × 10⁻⁷ and 2.19 × 10⁻⁷. At w = 24 they are 5.43 × 10⁻⁶ and 8.92 × 10⁻⁶. This comparison is for a low-band Gaussian. It cannot be applied to a different strong, upper-band packet. A positive initial energy does not strictly forbid capture of a smaller radiating remnant, but these launches do not directly test the predicted dilute balance.

Even a periodic cube of side eight rms radii for the first N = ε = 1 example would have about 65,658 sites per direction. Two dense double-precision slices at five counter states require roughly 22.6 decimal petabytes before work buffers. A periodic isolated source also needs its missing exterior flux balanced by volume restoration. Eight rms radii is a cost illustration, not a verified box-size criterion. A reduced envelope trajectory with radiative boundary checks is a more tractable next test. A stationary constrained solution neither proves convergence from an arbitrary launch nor supplies dissipation.

## Replay

Run `shasum -a 256 -c protocol.sha256`, `python3 run.py`, `python3 sensitivity.py`, then `python3 launch.py`. Only the Python standard library is needed. The main calculation reads R125's radial solver and verifies its normalized shape data against the archived results (`../../round125/dilute/results.json`), adding a finite-aperture flux integral. It calculates the physical coefficients independently. The follow-up sensitivity program adds the quartic term to the archived radial residual, Jacobian and energy in memory, checking the integral flux balance. It uses a .015 log mesh instead of the .005 reference. results.json, sensitivity.json and launch.json separate the original conversion and the two follow-up tests.
