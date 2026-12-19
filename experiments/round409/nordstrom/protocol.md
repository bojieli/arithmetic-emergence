# Does the canonical model deflect fast bodies like Nordström, Newton or Einstein?

Pre-registered before any measurement run. Round 409, directory round409/nordstrom. Written 2026-12-15 early morning
(UTC+8). Setup/calibration runs listed in section 6 were made before this file was finalised and are *not* part of the
registered measurement; they only fix which carrier wavenumbers and amplitudes are usable.

## 1. Question

R404 showed that the smooth limit of the canonical R372 rule is a Nordström-type scalar gravity: matter moves in the
conformally flat metric g = ρ²η with ρ = √⟨X²⟩ the collective amplitude. R405 showed the gravitational charge of a
localized object equals its total energy. R373/R374/R382 measured static inverse-square attraction between two slow
packets. All of that is shared by Newtonian gravity and by general relativity. The first place where the three part
company at leading order in GM is the **velocity dependence** of the deflection of a fast body, and the **velocity
dependence of the active (field-sourcing) charge**. This round measures both in the microscopic lattice model.

## 2. Derivation of the predictions (done before running)

### 2.1 Equation of motion of a slow-varying packet in g = ρ²η

With η = diag(−1,1,1,1) and g = ρ²η, the proper time of a worldline is

    dτ = √(−g_{μν}dx^μdx^ν) = ρ √(dt² − dx²) = ρ √(1−v²) dt,

so a point-like matter packet of rest mass m has the Lagrangian

    L = −m ρ(x) √(1−v²).                                                  (1)

From (1),

    p = ∂L/∂v = m ρ γ v,     E = p·v − L = m ρ γ,     γ = 1/√(1−v²),      (2)
    dp/dt = ∇_x L = −m √(1−v²) ∇ρ = −(m/γ) ∇ρ.                           (3)

Equation (3) is the whole content of the prediction: the *passive* response to a field gradient carries a factor 1/γ,
not γ. The inertia in (2) carries ρ γ. Both factors are fixed; nothing is adjustable.

### 2.2 Normalisation of ρ against the measured static field

The static field of a packet is, at large r,

    ρ(r) = 1 − GM/r,     G = 1/(4π) in model units.                        (4)

Verification of (4) from the existing code and from earlier rounds, not fitted here:
* The solver's tabulated static tail S(r) (second array in profile1.bin, the same file used by R392/R395/R397)
  satisfies S(r)·r → −1.7938874681916637 = −m₀c₀/(4π) with m₀ = dprof[0] = 0.3594356707 and c₀ = dprof[1] =
  62.716799151, i.e. the installed field is exactly −(1/4π)(a²m₀c₀)/r for amplitude factor a (the solver's `seed`
  argument is a²). For the standard a = 1.2 this gives **GM = 1.44 × 1.7938874682 = 2.5831979542**.
* R373 measured the static two-body acceleration of its (different, R16) packet as a·D² = 2.270, 2.319, 2.269 at
  D = 128, 160, 192 with an independently measured isolated energy 29.284, against the parameter-free prediction
  GM = E/(4π) = 2.3302: agreement to 2.7 %, 0.5 %, 2.7 %. This fixes both G = 1/(4π) and charge = energy.
The present round re-measures the 1/r coefficient of the source's own field directly (section 4, M1) and uses the
measured value, not the tabulated one, in the final comparison.

### 2.3 Deflection angle

Source of charge M at rest at the origin, test packet on the unperturbed straight line x(t) = (0, b, vt),
r² = b² + v²t². To first order in GM/b, (3) with ∂_yρ = GM y/r³ gives

    Δp_y = −(m/γ) GM b ∫dt (b²+v²t²)^(−3/2) = −2GMm/(γ v b) < 0  (attractive),
    α = |Δp_y| / p = 2GM/(γ²v²b) = (2GM/b)·(1−v²)/v².                      (5)

For comparison, with the same G, M, b:

    Newton (inverse square, non-relativistic mechanics):  α = (2GM/b)/v²
    General relativity (weak-field Schwarzschild):        α = (2GM/b)(1+v²)/v²

Define the dimensionless discriminant and its model-independent form

    Λ(v) ≡ α v² b /(2GM) = 1 + c v²,   c = −1 (Nordström), 0 (Newton), +1 (GR).   (6)

v → 0 gives the Newtonian limit in all three. v → 1 gives α → 0 for Nordström, which is the zero long-wave bending of
light-like beams already measured in R401, and 4GM/b for GR. **c is the single headline number of this round.**

Sanity checks on (5): the sign is attractive for y = +b; at v = 0.5 the three values of Λ are 0.75, 1, 1.25; at
v = 0.53 they are 0.719, 1, 1.281.

### 2.4 Active charge of a moving source (promoted to a primary test)

The long-range scalar in R404 is sourced by the trace T of the matter stress tensor. For a point particle
T^μ_μ = −m∫dτ δ⁴(x−z(τ)) = −(m/γ)δ³(x−z(t)): the **scalar charge density** carries 1/γ, so the total scalar charge of
a body moving at any speed is its **rest mass m**, i.e. E/γ, not its energy E = γm. Because the scalar field is a
scalar, the field of a uniformly moving source is its rest-frame field read at the Lorentz-contracted distance,

    ρ(x) = 1 − Gm/r',   r'² = r_⊥² + γ²(w − vt)²,                          (7)

so in the plane transverse to the motion (w = vt) the deficit is exactly −Gm/r_⊥, **independent of v**. If instead the
source were the total energy (the Newtonian/GR-like bookkeeping, and what R405 established for a body at rest), the
transverse deficit would be −GE/r_⊥ = −Gγm/r_⊥, i.e. larger by γ.

    Define  κ(v) ≡ [r_⊥ (1 − ρ)]_(transverse plane) / [r_⊥ (1 − ρ)]_(v=0, same packet).
    Nordström / trace source:     κ(v) = 1          for all v
    Energy source:                κ(v) = γ(v)
At v = 0.53, γ = 1.179; at v = 0.6, γ = 1.25. Both are far outside the achievable measurement error.

Consistency note (no contradiction with section 2.3): the *mutual* impulse in a flyby is symmetric, because the 1/γ of
the active charge is compensated by the γ-contraction of the moving source's field in (7) — explicitly, the impulse on
the resting body is −G m_s m_m b ∫dt (b²+γ²v²t²)^(−3/2) = −2G m_s m_m/(γ v b), equal and opposite to Δp_y of the mover.
Newton's third law therefore holds for the integrated impulse, and the active/passive asymmetry per unit **energy**
(1/γ active, 1/γ² passive) shows up only in the field measurement (7) and in the deflection (5), not in the recoil
ratio. Measuring the recoil is therefore a *check* on momentum bookkeeping, not an independent discriminant; the sharp
test of the trace coupling is κ(v).

Corollary for the charge-versus-energy series requested by the coordinator: two counter-propagating packets of total
energy 2γm carry total scalar charge 2m = (total energy)/γ < total energy, and pure radiation (γ → ∞) carries ≈ 0,
which is what R401 found. Measuring κ(v) for a single packet establishes the whole series at leading order; an explicit
two-packet run is a secondary confirmation.

### 2.5 Beyond leading order

(5) and (6) are the pre-registered discriminant, but the measurement is *not* compared to (5) directly. For each run the
predicted trajectory is obtained by numerically integrating the two-body equations of motion of each of the three
theories (Nordström: (3) with the tabulated ρ profile for both bodies; Newton: inverse square with active = passive =
measured energy; GR: first post-Newtonian two-body equations), using the independently measured GM, energies and
incoming speed, and then applying the *same* asymptote fit to the predicted and the measured trajectory. This removes
the small-angle and straight-line errors, which are O(α) and are not small at the lower speeds. Residual error of the
predictors is O((GM/b)²) ≲ 0.1 % plus retardation and radiation corrections, and is bounded in practice by comparing
runs at three impact parameters (section 5).

## 3. Microscopic setup

Solver: the existing CUDA solver core.cu of R392 (remote copy /tmp/core392.ruo2vd4X/s1/core.cu, also used by R393,
R395, R397), patched *only* in `init` (two packets instead of one, with a transverse offset and independent carriers)
and in `measure` (tracking balls with a two-dimensional centre, transverse momentum density, radial field shells). The
time-stepping kernels `step`, `lap`, `rows` are untouched, so the dynamics is byte-identical to R392. The patch is
produced by build.py as a list of asserted string substitutions, exactly as R397's build1.py does.

Pre-registered replay check: with srcA = 0, movA = 1, impact parameter 0 and w0 = 0 the patched binary must reproduce
R392's run n700_s1_a12_dt250_v31_3.dat (args 700 20 0.25 420 1 1 0 1.2 1.44 0.5 25 0 0.11420224391326758 1) in every
shared column to within 1e-9 absolute / 1e-8 relative. If it does not, nothing else in this round is reported.

Parameters held fixed: N = 700, dt = 0.25, R = 20, amp = 1.2, seed = amp² = 1.44, bc = 1 (frozen exterior beyond
r = N/2−16 = 334 with a quadratic sponge of width 25, i.e. absorbing from r = 309 — this removes periodic images
entirely, unlike R373 where image effects between box 540 and 660 had to be checked), damp = 0.5, sample period 1.

Geometry: the **source** packet sits at rest at the box centre with its static self-field installed. The **mover**
starts at (x = 0, y = b, w = −w0) with carrier K and travels to w = +w0. w0 = 200 except where noted, so the mover's
2R measurement ball stays inside r = 290 < 309 at all times.

Speeds: the carrier K is set from the calibration of section 6 and the **actual** incoming speed is measured in each
run from the mover's own centroid; the measured speed, not the nominal one, enters the predictions.

## 4. Measurements

M1 (normalisation, source-only run). Mean cell field ⟨Q⟩ (the z-average of q, to which the carrier contributes exactly
zero because Σ_z cos(2πz/5) = Σ_z sin(2πz/5) = 0) in radial shells 30–50, 50–70, 70–90, 90–110, 130–150, 170–190,
210–230 at t = 0 and at the end of the run. Fit r(1−ρ) and report GM_measured and its drift. Also total box energy and
its drift.

M2 (deflection, primary). Transverse centroid y_c and longitudinal centroid w_c of the mover, from the energy-weighted
tapered window used by R392 (two windows, 2R and 1.5R taper), iterated in both y and w to |δ| < 1e-5 sites each sample.
α is defined as arctan(dy_c/dw_c) over the outgoing window w_c ∈ [+3b, +w0] minus the same over the incoming window
w_c ∈ [−w0, −3b], both by least squares, applied identically to the measured and the three predicted trajectories.

M3 (momentum transfer, cross-check). Transverse and longitudinal momentum density −Σ_z π ∂_i q summed over the mover's
2R ball, with ∂_y taken along the twisted lattice step (x,y,z) → (x,y+1,z+x mod 5) which generates the exact lattice
symmetry (a plain untwisted difference is recorded as well). Δp_y of the mover and of the source, which must sum to
approximately zero.

M4 (active charge, primary). Mean cell field ⟨Q⟩ in **co-moving transverse rings** r_⊥ ∈ [25,35), [35,45), [45,55),
[55,65) restricted to |w − w_c| ≤ 5, around a single packet of speed v, measured at the end of a T = 400 solo run.
κ(v) is the ring value divided by the v = 0 ring value at the same radius.
Circularity control: the initial condition installs the *rest-frame* field, which is already the Nordström answer, so a
null result could be an artefact of the initial condition. Every κ measurement is therefore repeated with seed = 0, so
that the field has to build up from nothing, and the two must agree.

M5 (retention and integrity). Energy and carrier action inside the mover's R and 2R balls at every sample, relative to
t = 0; the centroid iteration count (it = 32 means non-convergence, i.e. the packet is no longer a single lump); and
the total box energy drift.

## 5. Controls, convergence and pass/fail

Controls, all run:
* C1 no-source control: identical run with srcA = 0 (mover alone at the same y = b). Measures the intrinsic lattice
  drift and the speed in isolation.
* C2 mirrored offset: mover at y = −b. The signal is antisymmetric in b, lattice artefacts are not (the lattice's y
  step is twisted, so y → −y is not a symmetry). The reported α is the antisymmetrised (α(+b) − α(−b))/2 where C2 was
  run; the difference between the raw and antisymmetrised value is reported as a systematic.
* C3 source carrier phase flipped (srcA = −1), to bound residual coherent interference between the packets.
* C4 source-only run, to check that the source's field is static and to measure GM (M1).

Convergence, all run at (v ≈ 0.47, b = 130):
* time step dt = 0.25 → 0.125
* box N = 700 → 540 (with w0 reduced to keep the same clearance from the sponge)
* impact parameter b ∈ {90, 130, 170} at every speed where the geometry allows, so that the O(GM/b) second-order
  corrections can be extrapolated away linearly in 1/b.

Declared criteria, fixed now:
1. *Validity gate.* |α_control(C1)| < 0.15 |α| at each (v, b); mover energy retention in the 2R ball > 60 % at the end
   of the measurement window, with the retention stated for every run; centroid iteration converged (it < 32) over the
   whole fitting window; total box energy drift < 2 %. A run failing any of these is reported but excluded from the
   fit, and the exclusion is stated.
2. *Convergence gate.* Halving dt changes α by < 5 %; changing N changes α by < 8 %. Larger changes ⇒ the result is
   reported as inconclusive rather than as a verdict.
3. *Discrimination.* Fit Λ(v) = 1 + c v² to the b → ∞ extrapolated Λ at each speed, weighted by the spread across
   b and controls. Verdict:
   * **Nordström** if |c + 1| < 0.35 and c < −0.5 with the Newton (c = 0) and GR (c = +1) values outside the error band.
   * **Newton** if |c| < 0.35, **GR** if |c − 1| < 0.35, by the same standard.
   * Otherwise *inconclusive*, or *none of the three* if the error band is tight and excludes all of −1, 0, +1.
   A necessary auxiliary condition for Nordström is that Λ decreases monotonically with v across the tested speeds.
4. *Active charge.* κ(v) must be 1 within 5 % for all tested v (trace source) or γ(v) within 5 % (energy source); the
   seed = 0 and seed = 1.44 variants must agree within 10 %. If κ lands between, report the measured exponent n in
   κ = γ^n with its uncertainty.
5. Any run where the mover's measured speed drifts by more than 3 % over the incoming leg is reported but its α is
   flagged.

## 6. Setup calibration already done (not part of the registered measurement)

Single-packet runs with the unmodified R392 binary (N = 700, bc = 1, amp 1.2, seed 1.44) gave carrier-to-speed pairs
K = 0.07883 → v = 0.2200 and K = 0.11420 → v = 0.3100 (from R395/R397) and, new here, K = 0.20197 → 0.4683,
K = 0.29920 → 0.5312, K = 0.46640 → 0.606. The relativistic form v = K/√(K²+k₀²) with k₀ = 0.3498 holds at the two low
speeds and fails above v ≈ 0.45: the group velocity saturates near 0.6. Retention of the carrier action in the 2R ball
over 550 time units was 93 % at v = 0.47, 66 % at v = 0.53 and 42 % at v = 0.61, and the centroid iteration stopped
converging at v = 0.61. A further sweep over amplitude (0.8, 1.0, 1.2) and K is being used to choose the final working
points. **The registered speeds are therefore v ≈ 0.2, 0.35, 0.47 and 0.53, with v ≈ 0.6 run and reported as
exploratory only.** The discriminant spread between the three theories at v = 0.53 is 0.72 : 1 : 1.28.

## 7. What would make this round negative or inconclusive

* Packets that do not survive the flyby at v ≳ 0.5 with > 60 % retention: then the velocity law cannot be measured in
  this model with this packet, and that is the result.
* α dominated by the no-source control, or not antisymmetric under b → −b.
* No convergence in dt or N.
* κ(v) differing between the seed = 0 and seed = 1.44 preparations: the active charge measurement would then be an
  artefact of the initial condition.
These outcomes will be reported as plainly as a positive one.

## 8. Replay

Remote working directory in `host`. build.py regenerates flyby.cu from R392's core.cu; launch.py runs the registered
list; score.py produces results.txt from the .dat files; predict.py integrates the three theories.
