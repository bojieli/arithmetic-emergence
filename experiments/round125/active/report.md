# How much scalar source does a moving wave generate?

**In the smooth weak-wave limit the direct source per unit quadratic energy tends to .00100000617946.** The same number applies to propagating neutral waves and to the resting or moving charged modes tested here. At fixed microscopic spacing it depends on wavelength and counter sector. It also fails for the energy stored in a spatially uniform neutral oscillation, whose direct edge source is identically zero.

The result concerns the scalar interaction in this model. It does not prove that every form of energy gravitates equally, that a particular body follows a metric, or that the emitted field is unscreened.

## What is counted

Use the affine law with the [R118 edge interaction](../../round118/finite/report.md) and the local potential S⁴/4 of [R124](../../round124/local/protocol.md). At ε = 1 this is the critical microscopic setup of R124. For refinement use K = K₀ε², H = 1+K₀−K and C = 12(1+K₀), with K₀ = .20890894205034952. The microscopic time and length steps are h = .2, and both macroscopic steps equal εh. Let P average the counter, Q = I−P, L be the positive graph Laplacian, T = I−L/C, J = Q+TP, S = TPd and v = Jd for physical deviation d. For β = S/√(ε²+S²) and weighted difference density M, the added potential is

    −γ Σ β M(v) + ¼ Σ S⁴,       γ = .001.

The total direct neutral source is γ Σ β′ M(v). The total acceleration due to both added terms is γ Σ β′ M(v) − Σ S³, because the endpoint force sums to zero. These are distinct observables. In a periodic stationary balance the restoring term can cancel the source. There is no inference of an externally measurable distant mass from the positive term alone.

Normalize the soft temporal eigenvector e to unit mean. Write f_n = .2 log |U_n| − .8 at the tuned checker samples, r = 1 + h² f₀, and e = 2(1,r,r,1)/(1+r). A unit incident field Φ means microscopic displacement ε e_n Φ. Brackets denote a four-tick average. The direct source conjugate to Φ, per site in the normalized action, is

    j = γ ε⁻³ ⟨ e_n spatial_mean[β′ M(v)] ⟩.

The scalar equation divides this quantity by Z = 1/⟨1/(e_n e_(n+1))⟩ = .999993820529. The source per energy below uses the conjugate force before division. Conversion to unit kinetic field would divide by √Z. All energies are perturbation energies relative to the prescribed checker carrier.

## Exact weak-mode identity at finite sampling

Let Lχ = λχ, Jχ = j_λ χ where j_λ = 1 for a charged harmonic and 1−λ/C for a neutral one. Consider a real rotating wave d_n = ε A Re(a_n χ) with a₀ = 1 and spatial averages mean(χ²) = 0, mean(|χ|²) = 1. An overall eigenvector normalization cancels. The four-tick Floquet solution is

    a_(n+1) = [2 + h²(f_n−λ)] a_n − a_(n−1),
    a_(n+4) = exp(−iθ) a_n,        ω = θ/(4hε),   0 < θ < π.

For this positive-frequency branch use the symplectic action I = A² Im(a₋₁)/(2hε) and energy E = ωI. At fixed sampling this is the positive Floquet action energy, not a claim of exact energy conservation for the full nonlinear evolution. In the smooth limit it equals the conventional quadratic Hamiltonian. At leading order in A,

    j = γ A² λ j_λ² ⟨ e |a|² ⟩/(2ε²),
    j/E = 4γ h² λ j_λ² ⟨ e |a|² ⟩ / [ θ Im(a₋₁) ].

This absolute expression can be checked without measuring a source. A uniform incident displacement changes λ in the temporal equation to λ − 2γ λ j_λ² e_n Φ at first order. The quartic curvature starts at order Φ². Taking the derivative of the recurrence, multiplying by the complex conjugate of a, and summing over a cycle gives a boundary term −2 Im(a₋₁) ∂Φθ. The interior term is 2γ h² λ j_λ² Σ e_n |a_n|². Consequently

    j/E = −∂Φ log ω at Φ = 0.

run.py computes both sides by separate methods, using the mode norm for the source and the derivative of the transfer matrix trace for the clock response. This is a reciprocal linear-response identity. Equality of the active and clock coefficients for each mode does not force different modes to have the same coefficient.

## Smooth limit and inertia

For λ = ε² Λ + o(ε²) define E₂ = ⟨e²⟩, E₃ = ⟨e³⟩ and E₄ = ⟨e⁴⟩. The averaged quadratic equation is Z φ″ = −E₂ H₀ φ where H₀ has eigenvalue Λ. The soft field convention is d = ε e φ to leading order. For a rotating mode with spatially averaged squared field V, the time-averaged energy is E₂ Λ V by kinetic and gradient equipartition. Its direct source is γ E₃ Λ V. Therefore

    j/E → γ E₃/E₂ = .001000006179461,
    (j/Z)/E → .001000012359008 approximately.

This holds for propagating neutral waves as well as charged waves since j_λ → 1. Counter rest frequencies arise from internal gradients, which contribute to both expressions. For finite sums of weak modes the quadratic totals add after spatial and temporal averaging when cross terms vanish. Very slow beats require a correspondingly long observation.

At fixed macroscopic momentum q on W, the limiting dispersion is ω² = ω₀² + c² q², with c² = (1+K₀) E₂/Z = 1.20892015. The canonical wave momentum is qI and group speed is v_g. Thus c² qI/v_g equals ωI in this limit. At rest use its continuous low-q limit. This is momentum divided by speed, not the longitudinal derivative of momentum with respect to speed. On the lattice the two energy diagnostics can differ substantially. The ratio extracted using c² qI/v_g is (j/E) ω v_g/(c² q), which is separately recorded for moving low modes. A lattice momentum convention beyond the first low branch is not unique.

## Numerical controls and one-constant fits

The low sweep uses counter harmonics 1 and 2 at modulus 5, harmonics 1 and 5 at modulus 25, and a neutral branch. Macroscopic momenta are 0, ±.25, .5, 1 and 2, omitting the zero-frequency neutral origin. Fifth strides retain their counter shifts. For positive coefficients between l and u, the minimax constant for relative prediction errors is 2lu/(l+u), with error (u−l)/(u+l). Bounds here refer to the sampled set.

* At ε = 1 the low sweep has best common error 21.77%. For example the charged harmonic 1 at modulus 5 gives .001000727 at rest and .001010520 at q = 2. The neutral wave at q = 2 gives .000650278 because both neutral vertices carry the spatial filter.
* At ε = 1/8 a fitted common coefficient gives .5203% error. The predicted limiting coefficient with no fit gives 1.0164% worst error across all modes, .0294% among charged modes only, and 2.2904% with momentum-based energy over moving modes. At 1/128 those three no-fit errors are .00397%, .000115% and .00886%. Thus 1% agreement is resolution and branch dependent.
* A separate ε = 1 scan includes the checkerboard complements with eigenvalues C−λ. The sampled charged ratios range from .001000727 to .001069798, giving best common error 3.336%. This passes 5% and fails 1%. Adding neutral modes close to the top edge makes any positive common fit poor, with one ratio 5.60 × 10⁻¹⁰. The small value follows from the neutral filtering. It is not representative of the soft sector.

The C++ validation evolves 93 unforced four-tick trajectories of the full affine and quartic equation. For carrying a definite momentum it uses W periods of 40/ε with ±one Fourier turn, or zero turns at rest. Active cases include higher-band checks. It measures the initial symplectic area from a spatial phase shift of the preceding slice, sums the microscopic edge density, and checks the net acceleration through a temporal Wronskian. The identity includes the signed restoring term. At normalized amplitude .001 the largest relative discrepancy from the weak-mode j/E is below 5.66 × 10⁻⁷. At .01 it is below 5.66 × 10⁻⁵. The largest relative Wronskian balance error is 2.24 × 10⁻⁷ and the maximum physical deviation is .05314 or less. These are single-cycle checks, without a long-time stability claim.

## Energy that is missed

For a uniform neutral deviation v there are no differences, so M(v) = 0 exactly, even with positive kinetic and quartic energy. In normalized variables Z φ″ = −E₄ φ³. At rest with φ = .25 the energy is .000976580604 while the direct integrated source remains zero. At macroscopic time 8 the averaged solution gives −.0258002732 and the exact sampled update at ε = 1/128 gives −.0258002810. This exception persists in the averaged model. For an oscillatory uniform field the restoring force alternates in sign and cannot supply a positive energy charge.

There is a second distinction for a neutral gradient held fixed at an instant. Without kinetic energy its leading gradient energy is half the propagating-wave total at the same squared gradients. Its direct source per gradient energy is twice the wave ratio. Thus the common weak-wave law should not be extended to arbitrary static, transient or self-bound configurations without a separate virial and source analysis.

## Replay

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py`. Python's standard library compiles check.cpp in a temporary directory. modes.json records the transfer and action calculations and fits. raw.txt lists case, microscopic action, direct source, restoring term, net Wronskian rate and peak. checks.json pairs them with the weak predictions. neutral.json records the absolute-error and uniform-mode tests. The isolated high-band sample is a sign-alternated spatial counterpart of each corresponding mode.
