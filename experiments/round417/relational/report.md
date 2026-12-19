# R417 relational: the external time parameter is recoverable from inside; what is and is not an input

2026-12-15. Written by the round417 agent; saved by the coordinator because the agent's own write was blocked. CPU only
(python/numpy plus one small C++ integrator). Protocol: `protocol.md`, written before the analysis. "pp" means
percentage points of a tick-rate ratio.

**Verdict: established for the continuous-time law, with stated inputs remaining.** External t is redundant: it is the
ephemeris time of the orbit. "Assumed" should now attach to three specific things, not to t.

## Setting

Lattice: H = P′P/2 + U(Q), U = (F′MF + Q′GQ)/2 ≥ 0 (R372). Smooth limit (R404): L = −⟨∂X·∂X⟩/2 − V(X), X a multiplet
of Lorentz scalars. A readout is a function on phase space. Relational data of readouts F = (θ, s) on an orbit O is the
set R_F = {(θ(y), s(y)) : y ∈ O}: coincidences, with no order and no t.

## Claims

**1. Relational data are exactly the unparametrized orbit. PROVED (elementary).**
- (a) R_F depends only on the set O, so it is invariant under every reparametrization.
- (b) If F is injective on O, R_F determines O as a set.
- (c) On any arc where {θ, H} ≠ 0 the arc is the graph of a unique function s = S(θ), fixed by coincidences alone. With
  a counting (unwrapped) clock the whole orbit is one oriented graph.
- (d) Two motions have the same relational data for all readouts iff they trace the same orbit.
- Scope: needs a clock monotone on the arc and readouts that separate points. A single real field value has turning
  points; the phase of a (Q, P) pair does not.

**2. Kinematically the parametrization is free; the kinetic form fixes it. PROVED; checked numerically.**
- On a non-equilibrium orbit, dt = P·dQ / P·P, equivalently |dQ| / √(2(E−U)), because dQ = P dt.
- P vanishes only at isolated times (if P(t0) = 0 then Ṗ = −∇U ≠ 0, otherwise the orbit is an equilibrium), and the form
  extends continuously there.
- So t(b) − t(a) is a functional of the oriented orbit arc and the kinetic form only.
- Check (`ephemeris.txt`): reconstructed elapsed time over 100 units from unlabelled snapshots:

| snapshot spacing | species 1 | species 2 |
|---|---|---|
| 0.4 | 100.162 | 100.281 |
| 0.2 | 100.044 | 100.077 |
| 0.1 | 100.0147 | 100.0255 |
| 0.05 | 100.0074 | 100.0128 |

- The last halving gives a factor 2, not 4: the residual 7e-5 to 1.3e-4 is the Verlet step (0.05), not the quadrature.

**3. The admissible clocks are exactly a·t + b, and a bad clock is detectable from inside. PROVED for n ≥ 3.**
- Let ds = λ(Q, P) dt with λ > 0; every subsystem phase is of this type. Then Q_ss = −∇U/λ² − μP with μ = {λ, H}/λ³.
- Suppose Q_ss = −∇Ũ(Q) on an open set. Then ∇Ũ − ∇U/λ² = μP. The left side lies in a span of two P-independent
  vectors; for n ≥ 3 generic P lies outside it, so μ = 0 and ∇Ũ = ∇U/λ².
- The second relation makes λ independent of P wherever ∇U ≠ 0; then μ = 0 reads P·∇λ = 0 for all P, so λ is constant.
- Consequences: (i) good clocks are exactly a·t + b; (ii) a bad clock shows a universal term −μQ_s on every subsystem and
  species plus a common drift of all force constants, which is an internal test; (iii) any two good clocks are affine in
  each other, so choosing among them is a convention.
- Scope: needs another subsystem to watch. No physical localized clock is exactly good in the data (claim 10). Whether
  an exactly periodic localized solution with infinitely many harmonics exists is open (R406/audit), so "no perfect
  physical clock" is measured, not proved.

**4. What is redundant. PROVED.**
- (a) Origin: H is autonomous.
- (b) Sign: (Q, P, t) → (Q, −P, −t) maps solutions to solutions.
- (c) Unit: H_c = P′P/2 + c²U has solutions Q(ct) with identical configuration orbits; only frequency ratios are
  observable.
- (d) In the smooth limit, the foliation (claim 6). Not on the lattice (claims 8, 9).
- Not redundant: which orbit; that the history is a one-dimensional ordered continuum; the autonomous second-order form;
  the positive kinetic term and its sign relative to Q′GQ (R372 states this is an explicit assumption).

**5. Where relational time does not exist. PROVED.**
- (a) At an equilibrium (constant vacuum) the relational data are one point.
- (b) On a periodic orbit only t modulo the period is recoverable. Example: X_i = σ_i f(t) of R406/audit §5.
- (c) No smooth τ with {τ, H} > 0 exists on all of phase space, because {τ, H} vanishes at critical points of H. This is
  the classical global time problem (Hájíček 1986; Kuchař 1992 §6).

**6. In the smooth limit, time dilation is an identity for boosted states. PROVED (all of ℝ³).**
- □X = grad V(X) is Poincaré invariant with X scalar. If X(x, t) is a solution, so is
  X_v(x, t) = X(x⊥, γ(w − vt), γ(t − vw)).
- For every local scalar readout f, f_v(vt, t) = f(0, t/γ). Hence θ_moving(t) = θ_rest(t/γ) for all t.
- Stationarity is not used, so this holds for radiating, drifting clocks, the only kind R406/audit allows.
- Not covered: (i) whether a prepared moving packet is the boost of the rest packet; (ii) lattice and time step; (iii) a
  finite box, which selects a rest frame (Brans & Stewart 1973; Barrow & Levin 2001); (iv) non-scalar readouts such as
  time-slice aperture integrals and lab-slice centroids.

**7. Numerical check of claim 6 with exactly boosted clocks. VERIFIED (continuum 25-component sector).**
Setup: `sim3d.cpp`, fourth-order Laplacian, velocity Verlet, analytic moving-tail exterior with sponge; R392 profiles at
amplitude 1; T = 300, v = 0.31; one clock per universe. Readout on the worldline w = vt. "Identity rms" is the rms of
θ_moving(t) − θ_rest(t/γ).

| species | h | dt | identity rms (rad) | history rate error (pp) | simple rate error (pp) | centroid speed |
|---|---|---|---|---|---|---|
| 1 | 5 | .25 | 0.0320 | −0.091 | −0.115 | 0.30753 |
| 1 | 4 | .25 | 0.0113 | −0.046 | −0.069 | 0.30904 |
| 1 | 3 | .25 | 0.0033 | −0.024 | −0.047 | 0.30974 |
| 1 | 2 | .25 | 0.0046 | −0.016 | −0.039 | 0.31000 |
| 1 | 2 | .125 | 0.0032 | −0.021 | −0.045 | 0.30975 |
| 1 | 2 | .0625 | 0.0032 | −0.023 | −0.046 | 0.30969 |
| 1 | 1.5 | .25 | 0.0053 | −0.014 | −0.037 | 0.31005 |
| 1 | 1 | .25 | 0.0054 | −0.013 | −0.037 | 0.31006 |
| 2 | 5 | .25 | 0.0374 | +0.195 | +0.038 | 0.30819 |
| 2 | 4 | .25 | 0.0222 | +0.020 | −0.134 | 0.30918 |
| 2 | 3 | .25 | 0.0020 | −0.004 | −0.158 | 0.31163 |
| 2 | 2 | .25 | 0.0066 | −0.008 | −0.162 | 0.31310 |
| 2 | 2 | .125 | 0.0021 | −0.009 | −0.169 | 0.31222 |
| 2 | 2 | .0625 | 0.0018 | −0.010 | −0.170 | 0.31201 |
| 2 | 1.5 | .25 | 0.0078 | −0.008 | −0.162 | 0.31337 |
| 2 | 1 | .25 | 0.0081 | −0.008 | −0.162 | 0.31348 |

- (a) The phase identity holds to 0.002–0.008 rad, about 2e-5 to 7e-5 of the accumulated phase, for both species. The
  history rate error is −0.01 to −0.02 pp and the two species agree within 0.015 pp.
- (b) Convergence: from h = 5 to 3 the species-1 rms falls 0.032, 0.011, 0.0033 (ratios 2.8 and 3.4; h⁴ gives 2.4 and
  3.2). Below h = 3 there is a floor of 0.002–0.008 rad that responds to dt (species 2: 0.0066, 0.0021, 0.0018) but not
  to h. The species-1 rate error stays at −0.013 to −0.023 pp. Reported as an unexplained systematic of about 0.02 pp.
- (c) Estimator bias: the "simple" estimator is off by −0.04 pp (species 1) and −0.16 pp (species 2) at converged
  resolution, and by −0.034 and −0.086 pp at v = 0.22. The rest clock deviates from affine in t by 0.015 rad (species 1)
  and 0.052 rad (species 2), and the two fits cover different proper-time windows. The lab-slice centroid of species 2
  moves at 0.312–0.313 although the identity holds on the 0.31 worldline.
- (d) The relational law S(θ) of the centre mean field agrees between moving and rest clock to normalised rms 0.05–0.08
  at h ≤ 2, and degrades to 0.14–0.33 at h = 4, 5.
- Control: the 3D rest clock against the independent radial integrator differs by at most 0.024 rad over 300 time units.

**8. Where a grid breaks the identity. VERIFIED for the gradient stencil; the microscopic M_h was not simulated.**
- (a) Second-order Laplacian control, same boosted data, tracked centre, history estimator:

| species | h | rate error (pp) | fitted speed | S(θ) mismatch |
|---|---|---|---|---|
| 1 | 2 | −0.054 | 0.3067 | 0.23 |
| 1 | 3 | −0.157 | 0.3025 | 0.50 |
| 1 | 4 | −0.305 | 0.2962 | 0.83 |
| 2 | 2 | −0.025 | 0.3068 | 0.19 |
| 2 | 3 | −0.010 | 0.3025 | 0.41 |
| 2 | 4 | +0.057 | 0.2957 | 0.92 |

  Species 2 is non-monotone: the packet is strongly disturbed, so the rate alone under-reports the violation.
- (b) The R372 gradient symbol, read from `core392` `rows()`, is G(k) = (4/25h²)(s² + s⁴/3) with s = sin(5kh/2). That is
  a fourth-order Laplacian of spacing 5h: G = k²[1 − (5kh)⁴/90 + …] (checked: −9.9e-4 at kh = 0.11).
- So the fourth-order runs at h = 5 and 4 are the gradient-equivalent of lattice h = 1 and 0.8. Rate errors: −0.09 pp
  (species 1) and +0.20 pp (species 2) at h = 1; −0.05 and +0.02 pp at 0.8; at the floor at 0.6.
- Scope: this grid is collocated; the lattice staggers residues and uses the seven-link M_h. The boosted data are
  sampled from the continuum, so part of the h = 5 deviation is the excitation from putting a continuum solution on a
  coarse grid.

**9. Analytic size of the breaking. Expansions PROVED; the tick-rate estimate FAILED its control by a factor 2.7–3.7.**
- For a linear carrier with ω² = m² + k² − a·kⁿ: (ω − k·v_g)/m − √(1 − v_g²) = −a·kⁿ/(2mω), with k = γmv.
- Second-order stencil: n = 4, a = h²/12. R372 gradient: n = 6, a = (5h)⁴/90.
- Velocity Verlet: relative tick-ratio error [γ⁴(1 − 3v²) − 1]m²dt²/24 = −0.004 pp at dt = 0.25, consistent with the dt
  rows above.
- Control: predicted −0.020, −0.046, −0.081 pp (species 1, second order, h = 2, 3, 4); measured −0.054, −0.157, −0.305.
  The h dependence is right, the size is not. Cross terms with the packet's internal wavenumbers (6k²q²) are of the
  missing size; no controlled formula was obtained.
- The carrier-only number for the R372 gradient at h = 1 (−0.005 pp) is therefore an underestimate; use claim 8(b).

**10. Existing lattice trajectories (R395/R397 data in `round408/clocks/legacy`). VERIFIED; one limitation.**
N540, h = 1, T = 420, about 23–27 cycles. Results in `existing.txt`.
- E1, rms about the best affine map inside one rest run:

| species, amplitude | centre phase vs t (rad) | aperture phase vs centre phase (rad) |
|---|---|---|
| 1, 1.0 | 0.032 | 0.021 |
| 2, 1.0 | 0.067 | 0.022 |
| 1, 1.2 | 0.117 | 0.066 |
| 2, 1.2 | 0.118 | 0.070 |

  Two readouts of one packet are affine in each other only 1.5–3 times better than in t. The packet is not a stationary
  clock. The centre second-harmonic phase is a bad clock (2.5–7.7 rad from affine), identified by comparison alone.
- E2, relational law of the centre mean field against centre phase, normalised rms, late half: numerical floor
  0.015–0.13 (dt 0.25 vs 0.125); N540 vs N700 0.04–0.11; **moving vs rest 0.15–0.64** (0.39 and 0.57 for species 1 at
  amplitude 1.0). Pairing by θ and by t/γ agree (0.392 vs 0.395); pairing by equal t is 1.5–4 times worse.
- E4, tick ratio from the slope of θ_moving against θ_rest: amplitude 1.0: +0.049, +0.065 pp (species 1; v = 0.22, 0.31)
  and +0.034, +0.029 pp (species 2). Amplitude 1.2: +0.228, +0.224, +0.070, +0.497 pp.
- The rest rate depends on amplitude (species 1: 0.3376 at 1.0, 0.3183 at 1.2), so "the same clock" has to be tested, and
  S(θ) is the test.
- Limitation: no existing file has two different clocks in one trajectory. R373/pair has two identical packets related by
  symmetry; R406/matter kept window summaries, not phase traces.
- Cross-check: lattice rest rate against continuum sector: 0.33755 vs 0.33746 (species 1), 0.39795 vs 0.39634
  (species 2).

**11. One universe, three clocks, t eliminated. VERIFIED (one configuration, two time steps).**
A: species 1 at rest. B: species 2 at rest. C: species 1 boosted to 0.31. Mutual distances about 104; T = 200; h = 2.
- Raw relations are single-valued and affine to 0.055, 0.051, 0.066 rad rms.
- Prediction with no fitted parameter: θ_i = Θ_species(τ_i), where Θ is the isolated rest history on the same grid and
  τ_i = ∫(1 + S_i)√(1 − v_i²) dt. S_i is the scalar potential of the other two packets (initially −0.029, −0.034,
  −0.029); v_C comes from C's own track; transverse infall (4–5 units) from a point-particle model.

| relation | rms (rad) | late rate error (pp) | same at dt = 0.125 |
|---|---|---|---|
| θ_B(θ_A) | 0.012 | −0.055 | 0.012 / −0.046 |
| θ_C(θ_A) | 0.036 | +0.041 | 0.036 / +0.036 |
| θ_C(θ_B) | 0.036 | +0.095 | 0.036 / +0.082 |

- Without the potential: 0.20 rad (B against A) and 0.18 rad (C against B), rate errors −0.54 and +0.60 pp.
- dθ_C/dθ_A = 0.94727 against √(1 − v_C²)(1 + S_C)/(1 + S_A) = 0.94721 with measured v_C = 0.3219.
- Deviations from protocol: with the nominal speed the prediction fails by −0.35 pp (a packet boosted in isolation and
  then placed in a −0.03 potential keeps its momentum, has 3% less rest energy, and moves at 0.322; the protocol did
  specify the in-run speed). The infall model was added after kinematics alone failed; its ingredients were fixed earlier
  and nothing was tuned. θ_C(θ_B) misses the 0.05 pp target. Centre amplitude on the fixed read-out line falls from 0.77
  to 0.62 (A), partly from the packet moving off the line. No h refinement of the three-clock run.

**12. Space. LOGICAL STATEMENT, not tested.**
- Supplied now: (a) the incidence and fixed weights of Q′GQ (three axes, step 5), which fix dimension, the Euclidean
  metric and, with the kinetic term, the light cone; (b) the seven-link incidence of M.
- For connectivity to be generated, the weights w_ij(t) ≥ 0 on a larger set of candidate links must become dynamical
  variables with momenta and their own Hamiltonian, with the present graph as a stable state rather than a parameter.
- In the smooth limit a weight field on link directions e_a is a symmetric rank-2 field,
  Σ_a w_a(x) e_a e_a = g^ij(x), entering as g^ij ∂_iQ ∂_jQ. Three axes give only the diagonal; at least six directions
  are needed. A dynamical weight on the kinetic term is the lapse, so the same promotion makes the time row local.
- The present theory has only the conformal factor dynamical (R404: Nordström-type, zero long-wave light bending).
  **Promoting link weights to dynamical fields is therefore the same extension as supplying a rank-2 field for gravity:
  one extension addresses both rows.**
- Success would require all four: (1) from non-geometric initial weights, relaxation without tuning to a pattern passing
  the R396 dimension criterion with dimension three; (2) fluctuations containing a massless mode with exactly two
  helicity-2 polarizations on the matter cone, and no extra long-wave scalar or vector weight modes, which needs a
  constraint removing four of six components; (3) nonzero long-wave light bending with universal coupling; (4) packet
  rods and clocks measuring the same emergent metric.
- Obstacle to state alongside: Weinberg–Witten (1980). A lattice evades it only by breaking Lorentz invariance, which
  must then be recovered. Precedent: Konopka, Markopoulou & Smolin, quantum graphity. Both cited from memory and not
  re-verified this round.

## Literature (classical here, quantum there)

- **What this round proves** is Jacobi's principle in Barbour's reading: time is redundant but recoverable as ephemeris
  time, δt = √(Σ m_i δx_i² / 2(E − V)). Sources: Barbour 1994; Barbour arXiv:0903.3489 eq. 3; Clemence 1957; Barbour &
  Bertotti 1982. The relation-between-readouts language is Rovelli's partial observables (Rovelli 1990, 1991, 2002;
  Dittrich 2006, 2007).
- **Page & Wootters (1983; Wootters 1984)** is a quantum statement: the Schrödinger time is unobservable, a closed system
  can be taken stationary, and dynamics is the dependence of conditional probabilities on a clock reading. The model
  here is not constrained (H is a true Hamiltonian), and none of the quantum objections is tested.
- **Kuchař 1992, §13**, has three objections to the conditional-probability interpretation: wrong localization for a
  Klein–Gordon system; conditioning on a clock projector violates the constraint; two-time questions give delta
  functions instead of the propagator. His third objection is not the multiple-choice or global-time problem.
- **Responses:** Dolby 2004; Gambini, Porto, Pullin & Torterolo 2009 (conditioning on Dirac observables, correct
  propagator); Giovannetti, Lloyd & Maccone 2015 (sequential-measurement statistics); Höhn, Smith & Lock 2021
  (equivalence of the three pictures; Frontiers 2021 for Klein–Gordon); Marletto & Vedral 2017.
- **Classical counterparts:** there is no constraint to violate, and two-time questions are answered by composing the
  deterministic law S.
- **Unruh & Wald 1989:** in Schrödinger quantum mechanics no dynamical variable correlates monotonically with t.
  Classically a monotone clock exists on every non-periodic, non-equilibrium orbit but not globally (claim 5c).
- **Also relevant:** Hájíček 1986 and Isham 1993 (global time problem and classification); Smith & Ahmadi 2019, 2020
  (quantum clocks and time dilation); Moreva et al. 2014 (experimental illustration).

References:
- Page, Wootters, PRD 27, 2885 (1983). Wootters, IJTP 23, 701 (1984).
- Barbour, Bertotti, Proc. R. Soc. A 382, 295 (1982). Barbour, CQG 11, 2853 (1994). Barbour, arXiv:0903.3489. Clemence,
  RMP 29, 2 (1957).
- Kuchař, Proc. 4th Canadian Conf. GR (1992), reprinted IJMPD 20 Suppl. 1, 3 (2011). Isham, arXiv:gr-qc/9210011. Unruh,
  Wald, PRD 40, 2598 (1989). Hájíček, PRD 34, 1040 (1986).
- Dolby, arXiv:gr-qc/0406034. Gambini et al., PRD 79, 041501 (2009). Giovannetti, Lloyd, Maccone, PRD 92, 045033 (2015).
  Höhn, Smith, Lock, PRD 104, 066001 (2021); Front. Phys. 9, 587083 (2021). Marletto, Vedral, PRD 95, 043510 (2017).
- Rovelli, PRD 42, 2638 (1990); 43, 442 (1991); 65, 124013 (2002). Dittrich, CQG 23, 6155 (2006); GRG 39, 1891 (2007).
- Moreva et al., PRA 89, 052122 (2014). Smith, Ahmadi, Quantum 3, 160 (2019); Nat. Commun. 11, 5360 (2020).
- Brans, Stewart, PRD 8, 1662 (1973). Barrow, Levin, PRA 63, 044104 (2001). Arnold, Mathematical Methods of Classical
  Mechanics §45.
- Not re-verified: Weinberg, Witten, Phys. Lett. B 96, 59 (1980); Konopka, Markopoulou, Smolin, arXiv:hep-th/0611197.
- Bibliographic data were checked against publisher or arXiv records. The body text of Page–Wootters, Wootters 1984,
  Barbour 1994 and Clemence 1957 was not read. The Kuchař statements come from a scanned preprint. Arnold's metric
  normalisation was not checked.

## Findings that bear on R408 and R411

- **Kick is not boost.** The lattice packets launched by a phase-gradient kick do not obey the rest packet's relational
  law: mismatch 0.15–0.64 against a numerical floor of 0.015–0.13, and 0.05–0.08 for exact boosts.
- **The "simple" estimator is biased** by −0.04 pp (species 1) and −0.16 pp (species 2) even for exactly boosted
  continuum packets, because the clocks are non-stationary and the two fits cover different proper-time windows. The
  history estimator is not biased.
- **The gradient stencil matters at h = 1**: −0.09 pp (species 1) and +0.20 pp (species 2), opposite signs; −0.05 and
  +0.02 pp at 0.8; at the floor at 0.6. That is the size of the residuals R397/R408 report.

## Scope limits

- S1. Claims 1–5 are for the continuous-time Hamiltonian law; nothing is said about a discrete-time rule.
- S2. Claims 6–9 and 11 use the 25-component invariant sector of the R404 smooth limit, not the microscopic lattice. Its
  invariance for non-radial fields is taken from R404/R406; it was not re-derived.
- S3. Separated clocks were paired at equal lattice time, an external foliation. A fully internal version, pairing by
  coincidences or signals, was not done.
- S4. The grid coordinate served as the ruler for v. Space is supplied.
- S5. Durations are 16–27 clock cycles; nothing here is a long-time statement.
- S6. One amplitude (1.0), one profile family, v = 0.31 (0.22 at one resolution).
- S7. The 0.02 pp systematic in claim 7 is unexplained.
- S8. `sim3d.cpp` is C++, not numpy as the brief suggested, because numpy was too slow for h ≤ 1.5. It was validated
  against the radial integrator and by the h, dt sequence.

## The one sentence for the article's time section

"The external time of the model is not an independent input: it is the ephemeris time of the orbit, recoverable up to
origin, sign and unit from correlations between subsystems, and in the smooth limit a moving clock's √(1−v²) slowdown is
an identity for boosted states; what the model assumes is a one-parameter ordered history and a second-order law with a
positive kinetic term, and what the lattice adds is a grid frame detectable at about 0.1 percentage points at unit
spacing."

## Suggested article changes

- Status table, time: "partial: external time is redundant (ephemeris time of the orbit, R417); assumed: ordered
  one-parameter history and second-order law with positive kinetic term; lattice frame detectable at ~0.1 pp at h = 1."
- Moving-clock section: say the simulations measure preparation, estimator and stencil; prefer the history estimator; use
  the relational law S(θ) as the test that a moving packet is the same clock.
- Status table, space: making link weights dynamical is the single extension addressing both supplied connectivity and
  scalar-only gravity.

## Replay

    uv venv .venv && uv pip install --python .venv/bin/python numpy scipy
    clang++ -O3 -march=native -std=c++17 sim3d.cpp -o sim3d
    .venv/bin/python radial.py 1 1 1 .25 .05 ; .venv/bin/python radial.py 2 1 1 .25 .05
    .venv/bin/python existing.py ; .venv/bin/python ephemeris.py
    ./queue1.sh ; ./run_single.sh SP V H DT ORDER     # h = 4, 5 at order 4 were run separately
    .venv/bin/python analyze_single.py
    ./run_multi.sh 2 0.25 200 ; .venv/bin/python analyze_multi.py multi_h2_dt0.25

`run_single.sh` was edited while `queue1.sh` was running, which made a few wrapper instances exit after their simulation
had finished. Every `.out` used has the full 601 samples; the analysis rejects others.

## Files

All in round417/relational/: `protocol.md`; scripts `existing.py`, `radial.py`,
`ic.py`, `sim3d.cpp`, `readout.py`, `restcheck.py`, `analyze_single.py`, `analyze_multi.py`, `ephemeris.py`,
`run_single.sh`, `run_multi.sh`, `queue1.sh`; results `existing.txt`, `single.txt`, `multi_h2_dt0.25.txt`,
`multi_h2_dt0.125.txt`, `ephemeris.txt`; raw data `s*_v*_h*_dt*_o*.out` and `multi_*.out` (centre-line dumps, about
650 MB in total), `hist{1,2}.npz`, `rest{1,2}.npy`; a local `.venv` (108 MB) with numpy and scipy.

---

## Corrections from round423/math (independent verification)

See round423/math/verify.md. No claim was refuted; claim 3 is stronger than
stated, and several need more careful hypotheses.

- **Claim 1 weakened.** "Injective on the orbit" is too weak: injectivity is needed on a known set containing the orbit,
  and two real readouts can never separate the orbits of a phase space with n ≥ 2. At a clock turning point the relation
  folds into two square-root branches and is no longer a function of that readout, though the orbit is still determined
  if the other readout is monotone there. An unwrapped clock is a function of the ordered history, not of phase space.
- **Claim 2 attributed correctly.** This is not Jacobi's principle itself but the energy-integral time-recovery equation
  that accompanies the Maupertuis–Jacobi geodesic principle (Arnold §45 D); the geodesic statement was never used. The
  form with √(2(E−U)) needs U and E, not the kinetic form alone, and "extends continuously" holds only as a convergent
  improper integral, the density diverging as an inverse square root at a turning point.
- **Claim 3 is stronger than stated, and has four hypotheses that must be explicit.** The conclusion also holds for
  n = 2, by splitting into normal and tangential components, which forces the two gradients parallel and hence zero. It
  **fails for n = 1**, with the explicit family λ = |p|/√(2[Φ(H) − Φ(U)]) giving q″ = −dΦ(U)/dq, the simplest case being
  λ = (H+U)^(−1/2) with Ũ = U². The hypotheses: the law must hold on an open set of phase space (on a single orbit
  every clock is admissible); the force must be velocity independent, since "autonomous second order" alone excludes
  nothing; ∇U must be nonzero on a dense set; and one law must hold across energies, otherwise λ = g(H) survives. Also
  a slip in consequence (ii): the extra term is −μλQ_s, not −μQ_s.
- **Claim 4 qualified, and one redundancy was missed.** The unit is a relabelling within a family of Hamiltonians, not a
  symmetry of a fixed H. Completeness holds as the affine group for n ≥ 2 within the clock class of claim 3, and fails
  for n = 1, on a single orbit, and in the smooth limit where the foliation is a further redundancy. **Missed:** for the
  degree-four smooth limit, X ↦ κX(κx, κt) is a genuine symmetry, tying the time unit to amplitude and length.
- **Claim 5(c) is the weakest form of the obstruction.** The critical-point argument is correct but uses only the
  equilibria, which the standard global time problem removes anyway. The real obstruction is recurrence: any periodic
  orbit, compact invariant set or compact energy surface already forbids a global time (Poincaré recurrence, Conley's
  theorem).
- **Claim 6 confirmed, with its scope sharpened.** The identity uses no periodicity, stationarity or localization.
  "Every covariant timescale dilates by γ" holds for events at the same rest-frame position; otherwise
  Δt = γ(Δt′ + vΔw′). Not covered: laboratory-slice aperture integrals (an exact tilted-slice formula is given),
  laboratory-slice centroids, pointwise tensor components such as ∂_tX and T⁰⁰, and spectra taken at a fixed laboratory
  point. This report's phase readout uses p/γ, so it is covered for packets symmetric about the worldline.
