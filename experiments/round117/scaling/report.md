# The positive edge interaction weakens in the finite-action limit

At fixed γ = .001 the [R114 interaction](../../round114/edges/report.md) gives a source of order ε and a reciprocal response of order ε² on smoothly varying, canonically scaled perturbations of the tuned carrier. The original logarithmic law also gives a finite cubic force. It can transfer amplitude between charged and neutral components even as the positive edge interaction disappears. That transfer reverses under total field reversal. These are different effects.

## Scales and normalization

Use dt = h = .2 before rescaling, macroscopic time and distance multiplied by ε, short weight K = K₀ε² and stride-five weight B = 1+K₀−K. Here K₀ = .20890894205034952. Every edge flips the checkerboard σ. Consequently C = 12(1+K₀) and the [eight-tick carrier](../../round72/topband/report.md) σU remain fixed. The time evolution is the centered second difference with acceleration −Lu + f(u) and the negative gradient of the added potential. The on-site force is f(u) = u(−1+.2 log|u|).

For slowly varying fields retain the coordinates modulo five and the internal counter. On this sector L/ε² tends to H = −(1+K₀)Δ + K₀ L_cell, with L_cell the positive short difference matrix on residues and counter. Thus the spatial part has a finite continuum limit. The neutral temporal soft mode e has period four and mean one. With r = 1+.04 f′(A), it is 2(1,r,r,1)/(1+r). Write ⟨·⟩ for fast-time averaging.

For spatially and temporally smooth perturbations of order ε, kinetic and gradient action densities are order ε⁴ after removing the background and averaging the fast oscillations. The count of space-time sites in a fixed macroscopic region grows as ε⁻⁴. This gives finite nonzero perturbation action without an ε-dependent overall multiplier. The full carrier has divergent energy density under such rescaling. This concerns an effective theory of perturbations, not a finite-energy vacuum construction.

The normalized envelope φ enters through

    u = σU + ε e φ + ε² σ d φ² + …

The expansion suppresses a temporal corrector proportional to the slow velocity. It vanishes for the resting launches at their initial midpoint. Ground-state transformation of the temporal quadratic form gives fast bond coefficients e_n e_(n+1). Minimizing the bond energy for fixed total change over one cell sets their flux constant. The temporal stiffness is therefore Z = 1/⟨1/(e_n e_(n+1))⟩ = .999993821. The spatial stiffness factor is E₂ = ⟨e²⟩ = 1.000003090. A further constant factor √Z gives unit kinetic normalization without changing powers of ε.

## Why the fast correction matters

The nonlinear remainder about the carrier starts with .1 σ v²/U − v³/(30U²). The first term is staggered. Its leading correction satisfies

    (δ² + C − f′(U)) d = .1 e²/U.

With d = (x,y,−y,−x) extended antiperiodically, the matrix has diagonal C−f′(A)−25 and C−f′(B)−75 and off-diagonal 25. It gives x = −.01004716, y = −.004205407. The soft cubic restoring coefficient is

    G = ⟨e⁴/(30U²) − .2 e² d/U⟩ = .0000396334522.

A direct log-remainder projection at amplitude 1/128 gives .0000396334528. The leading slow equation is Z φ″ = −E₂ H φ − G φ³. For fixed microscopic displacement the cubic term divided by ε² grows, so extrapolating a purely linear long-wave limit at that displacement is uncontrolled. For amplitudes smaller than ε the cubic effect vanishes too.

Let P be the counter mean, Q = I−P and T = I−L/C. The added potential is −γ Σ b(S) M(w), with w = Q u, S = T P u, b(S) = S/√(1+S²), and M the half-sum of incident weighted squared differences. Then S = ε e Pφ to leading order. The charged difference energy has two terms of order ε⁴. The ordinary gradient comes from the smooth part. The staggered correction flips sign over each long edge, making its squared difference equally important. Cross terms cancel on averaging the two parities. Writing M_H for the continuum gradient density plus internal bond density associated to H, the leading added potential after action normalization is

    −γ ε Σ (Pφ) [ E₃ M_H(Qφ) + D (Q(φ²))² ],
    E₃ = ⟨e³⟩ = 1.000009269,     D = C ⟨e d²⟩ = .000859422071.

This is the leading term linear in γ. The high correction is stationary in the uncoupled action, so its first variation is already accounted for. For the prepared pure charged amplitude ten, the two bracket terms averaged over the internal cell are 3.246055 and .238427. The projected exact edge density after division by ε⁴ differs from their sum by 7.86 × 10⁻⁸ at ε = 1/256.

The direct coupling and the fractional frequency response to a normalized incident field each carry a factor γ ε. Two successive vertices therefore give order γ²ε² for ordinary mediated exchange at fixed macroscopic scales away from secular amplification. The derivative of an internal harmonic-1 clock frequency with respect to a uniform normalized field has magnitude .00000390627 at ε = 1/256, approaching γ ε E₃/E₂. This is a linear probe prediction at zero imposed displacement.

## Dynamic tests

The exact invariant reduction keeps x mod 5, z mod 5 and checkerboard parity, with all other coordinates entering only through parity. There are 50 entries per slice. We use the full nonlinear log remainder and positive edge force, including the charged feedback term. We launch the first two slices symmetrically at the peak using the quadratic correction above. Measurements average adjacent peak samples at macroscopic time 6.4 and divide by ε e₀. The independently evolved slow system has 25 components with H = K₀ L_cell. It has no long spatial gradients, so the tests isolate internal response and do not measure a radial force.

* A uniform initial φ = 20 evolves to 14.38412 at ε = 1/256. The slow cubic model gives 14.38795. Convergence is nonmonotone at intermediate scales because the staggered branch has a small temporal gap.
* For a resting lower harmonic-1 cell normalized to unit peak, take half the difference between the neutral means at ±γ and divide by ε. The result is .000334638 at ε = 1 and .000333630 at ε = 1/256. The slow first-variation estimate is .000333617. At amplitude ten the fine result is .035184 versus .035046. Thus the finite normalized displacement itself goes to zero with ε.
* The charged projection even in γ after subtracting γ = 0 is −1.092 × 10⁻⁷ at ε = 1 and −1.051 × 10⁻¹⁰ at ε = 1/32 for the unit launch. After division by ε² the respective values are −1.092 × 10⁻⁷ and −1.080 × 10⁻⁷. Finer weak cases lose precision in that subtraction. At amplitude ten the scaled value at 1/256 is −1.26 × 10⁻⁵. The even component includes local nonlinear feedback as well as exchange.
* For the sum of harmonics 1 and 2, both with amplitude ten, the γ = 0 mean tends toward −.080809, with −.081714 measured at ε = 1/256. Reversing the launch gives the opposite mean. This is the surviving intrinsic cubic transfer. It cannot be identified as a positive energy source.

The coefficient expansion assumes smooth low modes, finite macro time and a controlled high branch. It gives no uniform error bound for long times, arbitrary high-frequency data, or singular amplitudes. Rescaling only the readout cannot restore a physical fractional phase response. Changing b to a function of S/ε would keep the coupling bounded at macroscopic field amplitudes while retaining a nonzero first derivative with respect to φ. That is a different microscopic law and also modifies the fast correction.

## Reproduction

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py`. The standard-library script builds micro.cpp and slow.cpp in a temporary folder and writes raw.txt and results.json. Raw columns are case, ε, γ, ticks, normalized neutral mean, normalized initial-profile projection and mean bond density weighted by b′ divided by ε⁴. Cases 0 through 4 are the uniform launch, unit and tenfold first harmonic, and opposite mixed launches. The slow references use two independent temporal resolutions, with the linear-in-γ prediction from a centered difference of trial coefficients ±.0001. Harmonic and cubic diagnostics are included in results.json.
