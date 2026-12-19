# A critical long-range response at the top of the spatial spectrum

**An alternating real carrier can have a static 1/λ response while every nonzero spatial mode avoids exponential growth.** The uniform mode is marginal and permits secular growth. The result requires an even graph, an externally prepared background and parameter tuning. At the original time step .2 the four-tick half-period construction works at short-step weight κ ≈ .20890894205. It fails at the default κ = .25. Neither nonlinear stability nor gravity follows from the linear pole.

## Which graph allows it?

Set σ = (−1)^(x+y+w) independently of counters. Every stride-one or stride-five edge changes its sign. Visible periods must be even, and for the usual modular transport use multiples of ten. The odd 5 × 25 slab in [R71](../../round71/alternating/report.md) cannot support this pattern. Doubling both visible periods suffices. The [150³ graph](../../round70/robustrings/report.md) with three internal counters already allows it. Modulo-five shifts of counters leave σ unchanged.

Let L denote the positive spatial Laplacian. With unit stride-five coefficients and three short-step weights κ its top eigenvalue is C = 12(1+κ). Indeed Lσ = Cσ and σLσ = CI − L as operators. Since L is positive semidefinite by its difference energy, every eigenvalue lies in [0,C]. This covers every counter-dependent state and both signs of momentum. The argument also applies when one long weight is B, with C = 8 + 4B + 12κ.

As a numerical cross-check, on the 10 × 50 × 5 × 20 one-counter cover at κ = .25 we diagonalized all 50,000 modes. Fourier transform in y, z and W leaves real 10 × 10 x matrices. The unit y move contributes 2κ[1−cos(2π(y_mode/50 + z_mode x/5))]. The long y move is independent of z. The counter-neutral sector spans 0 to 15, while the nonzero counter sectors span .258388003 to 14.741611997. Spectral pairing errors stay below 1.6 × 10⁻¹⁴. The proof for the larger three-counter graph uses sign conjugacy directly.

## Why the whole spatial spectrum can fit

Use u = σU(t) with U″ + [1+C − .1 log U²]U = 0. The perturbation of eigenvalue λ solves

    (λ − H)v = j,        H = −∂²_t − .8 + .1 log U².

The logarithmic singularities at crossings are integrable in continuous time. H has coefficient period P equal to half the oscillator period. Write p for its lowest periodic eigenvalue and a for its first antiperiodic eigenvalue. The first Floquet band is [p,a]. To see this, the trace of the one-period transfer matrix equals +2 at periodic eigenvalues and −2 at antiperiodic ones. The nodeless periodic ground state is simple. The next periodic eigenvalue cannot precede the first antiperiodic one, by the one-dimensional Sturm ordering. Equivalently on a reflection quarter, the two mixed boundary conditions occur between the first Neumann eigenvalue and the next Neumann or first Dirichlet eigenvalue by interlacing. The same argument uses cyclic and anticyclic symmetric difference matrices for discrete sampling.

In continuous time a = C and the next antiperiodic eigenvalue is C+.2. The time derivative and U are the respective mixed-boundary ground states, as [proved for the uniform oscillator](../../round69/collective/report.md). The instability interval (C,C+.2) contains no spatial eigenvalues. Tuning p = 0 then puts the entire spectrum in the first band. Every interior mode is bounded at linear order. At either simple band edge, the second solution grows linearly in time. This is marginal spectral stability only.

### Existence of the continuous-time tuning

For C = 15 and peak A = 1 the coefficient .8 − .1 log U² is everywhere positive, so the constant trial function gives p < 0. At large A the mean of this coefficient becomes negative, but that alone does not prove positivity of p. One can instead express H on the quarter from zero to peak using U = A sin θ and dt = dθ/√R, with

    R = 1+C−.2 log A + .1 + .2 sin²θ log(sin θ)/cos²θ.

The root below is located by Neumann shooting. A constructive sign check at A = 130 uses the Neumann Rayleigh quotient. Put Q = −.8 + .2 log |U|, b = 16 − .2 log A. Then b ≤ R ≤ b+.1 and Q increases with θ, as does the time weight 1/√R. Hence the time mean μ of Q is at least its unweighted mean −.8+.2 log(A/2) > .034. Its variance is bounded by √((b+.1)/b) times the unweighted variance .04π²/12, below .034. For a function of time with mean zero, the sup norm is at most the quarter duration d times the root mean square derivative. Its Q form is bounded below by minus ⟨|Q|⟩d² times the derivative energy. Here d ≤ π/(2√b), ⟨|Q|⟩ ≤ √⟨Q²⟩ < .20 by the same weight bound on Q². For a trial function with constant part m and derivative root mean square r, the form is therefore at least

    μ m² − 2 |m| d sqrt(Var Q) r + (1−.20 d²) r².

This is strictly positive since .034(1−.20 d²) > .034 d². Reflection gives the positive periodic ground state from the Neumann ground state. Continuity yields a crossing. Numerically the root is A ≈ 109.29854844. At λ = 10⁻⁵ the mean unit-force response χ gives λχ = .99999442 and the squared Floquet frequency divided by λ is 1.00002231. This is continuous time on a fixed spatial lattice.

## Finite time steps

With dt = .2, κ = .25 shoot an orbit that changes sign after m ticks with the zero halfway between ticks. For even m take equal adjacent peak samples, for odd m one centered peak. Compute p and a by diagonalizing H on the m samples with cyclic and anticyclic boundary conditions.

* m = 3 has sampled peak 3.61 × 10⁻²⁰, p = −9.84609 and a = 15.10788. The spectrum fits, but the ordinary static response stays finite. Even this tiny orbit remains above the numerical floor in |U|.
* m = 4 has peak 997.926, p = .493093 and a = 15.075707. The ordinary mode grows at .70163 per time unit.

Two distinct parameter changes restore the pole for m = 4.

1. At κ = .25 choose dt ≈ .196715678673104. Peak 84.79450 gives p ≈ 0 and a = 15.075696. The [independent check](../checkpole/report.md) examines the reduced four-sample problem.
2. At **dt = .2** choose κ ≈ .20890894205035. For fixed m and dt changing C by Δ multiplies the entire orbit by exp(5Δ). Every eigenvalue of H shifts by Δ. Therefore p(κ) = 12(κ−κ*) exactly for the continued orbit, with κ* = .25 − p(.25)/12. At κ* the four successive samples are approximately (84.793188, 35.209984, −35.209984, −84.793188). C = 14.50690730 and a = 14.58261431, a strict upper margin. For λ = 10⁻⁵, λχ = .99999691. This pole lies below all nonzero spatial eigenvalues on a connected finite graph.

For κ below κ* on that branch the response is screened with denominator λ+12(κ*−κ). For κ above κ* the lowest modes are unstable. These statements concern local parameter changes while tracking the commensurate orbit. They do not address arbitrary launches at fixed κ. No claim is made that every orbit of the original default parameters has been excluded.

## What the pole measures

For constant additive j the half-periodic particular solution uses (λ − H)⁻¹. Projection onto the periodic ground mode e gives

    χ(λ) = ⟨e⟩² / (⟨e²⟩ λ) + O(1)      at p = 0.

The ground mode is positive, so steady forcing couples to it. There is no bounded periodic response to a net uniform drive at the pole. In finite volume one must remove that component or prescribe compensating forcing. An arbitrary initial excitation can also project onto the linearly growing generalized mode. The source here is an imposed additive acceleration. Whether a localized object in this same field supplies such a source, feels the response universally, or destabilizes the carrier requires additional tests. A 1/λ susceptibility is insufficient to establish any of these claims.

The continuous-time spatial refinement in results.json changes only the W long weight as in R71. It drives C upward, and the tuned peak remains near 109 while the carrier gradient energy C A²/2 diverges. This limit is distinct from a finite-energy continuum field. Additional sampled refinement cases use separate rational periods, hence different energies.

## Replay and separate pilot check

Run `shasum -a 256 -c preregister.sha256`, `python3 run.py` and `python3 pilot.py` here. These CPU scripts use the Python standard library. Results include temporal and spatial spectra, forced susceptibilities, time-step changes and peak detuning. The critical Neumann shooting result at 128 and 1024 steps differs by 3.3 × 10⁻⁷ or less. The κ branch is an additional analytic continuation following the initial dt tests.

The separate pilot.json checks the [R70 Hill approximation](../../round70/robustrings/hill.py) using a different integration variable and quarter composition. With that model's 1.3 oscillator coefficient and δ = 1.0335520108566278 κ the exact first instability interval is 0 < δ < .2 by the same two mixed ground states. Our 1024-step calculation gives quarter duration 1.35796041717853. On common settings the half-traces agree within 1.32 × 10⁻¹⁰ and the predicted finite-time powers within 8.7 × 10⁻⁷ of its 8192-step output. At κ* the pilot half-trace is −1.995462 and the predicted finite-time power is 7.03803. This calculation concerns a different background. Its stable Floquet classification cannot establish simultaneous pilot transport and critical response.
