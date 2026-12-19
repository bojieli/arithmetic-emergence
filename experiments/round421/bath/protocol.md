# Round 421 / bath — protocol (written before any production run)

Lane: round421/bath. Experiments **X5** (does a bath of massive modes lift the flat direction?) and
**X3** (does kinetic energy gravitate?) from the ranked plan in round415/review/report.md Part 3.
Remote working dir in `host`. Inputs read: round407/BRIEF.md (established list), round415/review/report.md
(all of it; 2.1, 2.3, 2.4, Part 3), round413/structure/report.md 2.1–2.5, round419/math/verify.md claim 4,
round405/mass/report.md, round401/beams/{protocol,report}.md + test.py, round410/formation/report.md
(coordinator's mid-lane message of 2026-12-15).

Everything here is classical. Nothing is fitted: every number in the "prediction" columns below is
computed from the lattice symbols in advance by `predict.py` (output in `predict.txt`) and compared
afterwards with measurements, with no free parameter anywhere.

---

## 0. Setting, and the one identity both experiments measure

### 0.1 The reduction (validated to machine precision before any production run, `validate.py` V0)

The canonical model is `H = (P'P + F(Q)'M_h F(Q) + Q'G_h Q)/2`, `F(Q) = Q + Q²/2`, `X = 1 + Q`, on a
periodic grid (positions) × Z₅ (counter). This lane uses the **plane-symmetric sector**: fields uniform
in two of the three spatial axes, keeping the *twisted* axis `x` live. That sector is exactly invariant
and reduces to a field `q[x,c]` on `Z_L × Z₅` with

    M_lat = M_x + M_y,  M_x f = Σ_l W_l (2f − T_x^{+l} f − T_x^{-l} f),  W_l = C_l/(5⁷·8)
                        M_y f[x,c] = (2 f[x,c] − f[x,c+x] − f[x,c−x])/8      (z-part identically 0)
    G_lat f = [16(2f − T_x^{±5}f) − (2f − T_x^{±10}f)]/300,   G_h = G_lat/h²

`M_y` keeps the single-step form because every stencil offset satisfies `d_j ≡ ±1 (mod 5)`
(`d_j mod 5 = 1,4,1,4,1,4,1`), so the counter shift `x·d_j` collapses to `±x` after the ± sum. This is
why the reduction is exact and not a truncation. V0 checks it against the full 3D operators of
round413/structure/h2_dilaton.py on a random y,z-uniform field: `max|M_3D − M_1D| = 2.8e-16`,
`max|G_3D − G_1D| = 8.3e-17`.

`G` carries `1/h²` under refinement and `M` carries none — the convention of R415 1.5 and of R401's
`test.py`, under which `M_h(k) = Msym(kh)` and `G_h(k) = Gsym(kh)/h² → k²`.

### 0.2 The exact identity

Both `M` and `G` are symmetric and annihilate constants, so averaging the equation of motion
`q_tt = −(1+q)M F(q) − G_h q` over the box gives, **exactly, at every spacing and amplitude**

    d²⟨q⟩/dt² = −⟨q · M_h F(q)⟩  ≡ −σ          (σ = the gravitational charge density)

`⟨·⟩` is the mean over all `L·5` components. σ is the lattice form of the Nordström source
`Q = −∫ρ³T_matter` of R415 2.1: it is the whole content of "charge = trace". Verified to 4.0e-11
(sampling-limited) in V3 before production. In a periodic box the monopole cannot make a `1/r` tail; it
appears instead as the secular acceleration of the mean amplitude, which is exactly what round410's P0
measured (`Y0 = 1 − ρ₀t²/2`, zero crossing at `√(2/ρ₀)`, confirmed there to 0.3–9 % with no fit). So
"far-field tail coefficient" and "drift rate of ⟨ρ⟩" are the same number here, and this lane measures it
to machine precision rather than by fitting an `A/r` profile.

### 0.3 The master prediction

For any normal mode `f` with frequency `ω` (so `q = a f cos(ωt)`), time-averaging gives

    χ ≡ σ̄ / e = ⟨f M_h f⟩ / ⟨f (M_h + G_h) f⟩ = M̂/ω² = 1 − Ĝ/ω²

i.e. **the gravitational charge is the energy minus twice the time-averaged gradient energy**. In
continuum language `M̂ = m²` and `ω = γm`, so `χ = 1/γ²`, which is R415 2.3's `Σm_i/γ_i` divided by
`E = Σm_iγ_i`. The same formula gives `χ = 1` for a mode at rest (the restoring force is inside the
accounting — round419/math claim 4) and `χ → 0` for a relativistic one (R415 2.3). Which of the two
readings applies is therefore not assumed here: it is read off the measured `χ` as a function of the
gradient fraction, which is a continuous dial.

---

## 1. X5 — does a bath of massive modes lift the flat direction?

### 1.1 Question

R413 2.5 conjectures, without computing it, that a bath of massive modes **at fixed action** makes the
vacuum amplitude drift rather than giving the long-range mode a mass. Round410 has since observed the
drift with a free background (its P0). What is still open, and what this lane measures: (a) whether a
screening mass exists at all, measured directly as the static long-wave response; (b) whether the drift
rate equals the bath trace and scales as 1/volume; (c) whether a bath carrying no trace drifts.

### 1.2 The two hypotheses, as numbers

Shifting `q → q + ε` changes the potential energy density by exactly
`u(ε) = u + ε σ + ε²⟨q M q⟩/2` (G and the constants drop out). Hence:

* **H_lift** — the bath's field amplitude is *frozen*, the uniform mode sees that curvature:
  `m²_screen = ⟨q M_h q⟩ = χ·e_bath`. For a cold bath (`χ = 1`) this is exactly `e_bath`.
* **H_flat** — the flat direction is exact and the bath follows adiabatically at **fixed action**
  (`J = E/ω` conserved, which is the regime for a dilaton perturbation of frequency `k ≪ ω_bath`).
  Then `ω(ε) = √((1+ε)²M̂ + Ĝ)` and `U(ε) = Jω(ε)` gives `U'' = E·M̂Ĝ/ω⁴`, i.e.
  `m²_screen = e_bath·χ(1−χ)`, which **vanishes for a cold bath and for radiation** and is at most
  `e_bath/4`. For a cold bath H_flat predicts exactly zero screening mass.

The cold bath therefore separates the two hypotheses maximally, and the prediction is not "zero or
something" but two specific numbers. Pre-registered response `R(k) = k²/ω²(k)`, `e_bath = 1e-4`
(`m²_lift = 1e-4`, `m²_flat = 0`), L = 1000, h = 1:

| k (box mode) | R, H_flat (= vacuum) | R, H_lift |
|---|---|---|
| 0.02513274 (n=4) | 1.0000028 | 0.863326 |
| 0.05026548 (n=8) | 1.0000437 | 0.961969 |
| 0.10053096 (n=16) | 1.0006713 | 0.990861 |
| 0.20106193 (n=32) | 1.0092164 | 1.006703 |

and at L = 2000, k = 0.01256637 (n=4): 1.0000002 (H_flat) against 0.612273 (H_lift). At `e_bath = 4e-4`
the H_lift numbers at the four k above become 0.612274, 0.863356, 0.962549, 0.999238. (At the largest k
the two hypotheses nearly coincide; the discrimination lives at small k, which is the point.)
The vacuum column reproduces R413 2.4's
1.009042 / 1.000658 / 1.000043 at k = 0.2/0.1/0.05 exactly (`predict.txt` section A), and extends it to
k = 0.025: **1.0000027**.

**Prediction fixed in advance (X5-A).** The flat direction is exact: there is no screening mass, the
measured response follows the vacuum column to within the measurement floor, and `R → 1` as `k → 0`
along the 1.009042 / 1.000658 / 1.000043 / 1.0000027 pattern. The alternative that is being tested
against is saturation, `R(k) ≈ k²/(k²+m²) → 0`.

**Analysis, fixed in advance.** The measured shift `Δω²(k) = ω²_meas − ω²_vac` is fitted to
`Δω² = m² + c k²` over the four k. A screening mass is a k-independent offset; a renormalization of the
wave speed by the bath (which is expected at some level and is not a mass) is the `c k²` term. Only `m²`
is the statistic of interest, and the pin is what makes the measurement possible at all: the collapse
time of the free background, `√(2/e_bath)`, and the period of the putative screening oscillation,
`2π/√(χ e_bath)`, are the same timescale, so no unpinned measurement can separate them. The pin removes
the `k = 0` mode only, and that mode's own dynamics is measured separately in X5-B.

**Decision criterion.** `|m²_implied| = |ω²_meas − ω²_vac| < 0.03 e_bath` for the cold bath at every k,
at both bath energies and in both boxes, with the no-bath run reproducing `ω²_vac` to ≤1e-9 relative,
refutes H_lift and establishes the flat direction as exact in the presence of matter. `m²_implied` equal
to `χ e_bath` within 20 % establishes H_lift. Anything else is reported as inconclusive with the number.

**Prediction fixed in advance (X5-A2, the quantitative content of H_flat).** For a *relativistic* bath
(`χ ≈ 0.42` at `qb = π/5`, h = 1) H_flat predicts a genuine but small screening mass
`m² = e_bath·χ(1−χ) = 0.244 e_bath`, against H_lift's `0.42 e_bath`. This is a weaker discrimination
(factor 1.7) and is reported as a secondary measurement, not as the decision.

### 1.3 Drift (X5-B)

**Prediction fixed in advance.** With the background free, `d²⟨q⟩/dt² = −σ̄ = −χ·e_bath` exactly, so
`⟨q⟩(t) = −χ e_bath t²/2` with χ computed from the initial data. Specifically:

* cold charged bath, `χ = 0.99797` for the nine-mode realization used (computed, not fitted): rate
  `χ e_bath`; at `e_bath = 1e-6, 4e-6, 16e-6` the rates are `9.98e-7, 3.99e-6, 1.597e-5` —
  **linear in the bath trace, factor 4 per step** (control: bath energy ×4). The energies are kept this
  small so that each run is short compared with the collapse time `√(2/e_bath)`.
* **box doubling at fixed total bath energy halves `e_bath` and must halve the rate**; at L = 1000,
  2000, 4000 with total energy fixed the rates must be `9.98e-7, 4.99e-7, 2.49e-7`. A fixed-*density*
  control at L = 2000 must give the unchanged `9.98e-7`, which is what shows the scaling is with volume
  and not with box size as such.
* **zero bath: no drift**, `|d²⟨q⟩/dt²| < 1e-18`.
* **massless-radiation bath: the rate is suppressed by χ_rad**, i.e. `2.27e-5·e_bath` at κ = 0.1005 and
  `1.25e-3·e_bath` at κ = 0.2011 (table in 2.2 below) — not zero, but smaller by 4–5 orders of
  magnitude. This is the sector control: a bath that carries no trace does not move the vacuum.
* **a bath of massive *neutral* modes drifts at the full rate** (`χ = 1`), even though it carries no
  counter charge. It is the trace that sources, not the charge. (The naive reading of "bath in the
  neutral sector only" is ambiguous: the counter-uniform sector contains both the massless branch and
  massive neutral bands at the 5-site scale. Both are run.)

**Refutation route.** If the drift rate is not proportional to the bath trace, or does not scale as
1/volume, or if a traceless bath drifts at the same rate, the identity in 0.2 is not what drives the
drift and R413 2.5 / round410 P0 are not closed.

---

## 2. X3 — does kinetic energy gravitate?

### 2.1 Question and design

Round419/math claim 4 (a stationary bound body gravitates in full, because the virial theorem kills the
pressure integral) and R415 2.3 (free radiation has charge density exactly zero; a hot gas of unbound
constituents gravitates less than its rest-mass sum) are consistent; which applies depends on whether
the confining system is inside the accounting. The design does not assume either: it measures `χ` along
a continuous family of normal modes whose gradient (kinetic) fraction runs from 0 to 0.96, so "bound at
rest" and "free streaming" are the two ends of one measured curve.

### 2.2 Massless-branch radiation — the lattice figure, pre-registered as a number

Along the exact flat direction a counter-uniform wave is free and sources nothing, so the continuum
answer is **exactly zero**, against 1 for general relativity. The lattice violates the flat direction at
order `(kh)⁸`, giving `β = M_h/G_h = 23.1 k⁶h⁸` (R415's correction to R413 2.4 — the exact coefficient
is `2ΣC_j d_j⁸/(5⁷·8!·8) = 231/10 = 23.1`, not 23.06, and the formula carries `h⁸`, not `(kh)⁶`).

Note on the "geometric factor" the brief asks for: the exact prediction is
`χ_rad = Msym(κ)/(Gsym(κ)/h² + Msym(κ))` with `κ = kh`, and the asymptote `23.1 k⁶h⁸` is **not** reached
at the κ used here — the symbol ratio `Msym/κ⁸` is 18.76, 21.93, 22.80, 23.03 at κ = 0.2, 0.1, 0.05,
0.025. The geometric factor is therefore (i) the exact-symbol correction `Msym(κ)/(23.1κ⁸)`, (ii) the
one-axis direction factor (the propagation is along the twisted axis; for a wave along the cube diagonal
the same `|k|` would give `3^{-3}` of this), and (iii) `1/(1+β)`. All three are included in the numbers
below. The expression "23.1 k⁶h⁸ divided by k²" in the brief double-counts the `k²`: `β = M_h/G_h` is
already `Msym(kh)/k²`.

Pre-registered `χ_rad` (= ΔQ/ΔE for a radiation bath), L = 1000:

| n (k = 2πn/L) | κ = kh | h | χ_rad predicted | 23.1κ⁶h² |
|---|---|---|---|---|
| 32 | 0.201062 | 1.0 | 1.250916751e-03 | 1.5261e-03 |
| 16 | 0.100531 | 1.0 | 2.265463979e-05 | 2.3846e-05 |
| 8 | 0.050265 | 1.0 | 3.678039752e-07 | 3.7259e-07 |
| 4 | 0.025133 | 1.0 | 5.802903412e-09 | 5.8217e-09 |
| 16 | 0.100531 | 0.5 | 5.663756181e-06 | 5.9614e-06 |
| 8 | 0.050265 | 0.5 | 9.195101916e-08 | 9.3147e-08 |
| 4 | 0.025133 | 0.5 | 1.450725859e-09 | 1.4554e-09 |
| 8 | 0.050265 | 0.25 | 2.298775637e-08 | 2.3287e-08 |

(`χ_rad` is the prediction; the final column is the asymptotic law it is approaching. Note that at fixed
κ the ratio of the h = 0.5 to the h = 1 entry is exactly 1/4, which is the `h²` of `β = 23.1κ⁶h²`.)

**The two power laws, pre-registered with the exact symbol corrections, not as the asymptotic integers:**

* double k at fixed h, κ 0.025133 → 0.050265: ratio **63.383**; κ 0.050265 → 0.100531: ratio **61.594**;
  κ 0.100531 → 0.201062: ratio **55.217** (asymptotic law 64 in all three; the approach to it is itself
  predicted). κ 0.201062 → 0.402124 gives 36.93, outside the asymptotic regime; reported, not used.
* halve h at fixed physical k, (κ = 0.050265, h = 1) → (κ = 0.025133, h = 0.5): ratio **1/253.53**
  (asymptotic law 1/256); (κ = 0.100531, h = 1) → (κ = 0.050265, h = 0.5): ratio **1/246.38**;
  (κ = 0.100531, h = 0.5) → (κ = 0.050265, h = 0.25): ratio **1/246.38**.
* box doubling at fixed κ and h must leave χ unchanged to ~1e-12.

**Control: pure radiation with no packet.** The tail must be this figure and nothing larger; in
particular it must be 4–5 orders of magnitude below the charge of an equal energy of cold matter.

### 2.3 Massive modes — the 1/γ² curve

Pre-registered `χ = M̂/ω² = 1 − Ĝ/ω²` for the lowest |charge| = 1 band (rest frequency
`m = 0.35943567`, i.e. `m² = 0.12919400`, at every h — M carries no 1/h²):

| qb·5/π | h = 1 | h = 0.5 | h = 0.25 |
|---|---|---|---|
| 0 | 1.000000000 | 1.000000000 | 1.000000000 |
| 0.25 | 0.840186651 | 0.567908549 | 0.247317376 |
| 0.5 | 0.582359739 | 0.258490997 | 0.080164004 |
| 0.75 | 0.443857289 | 0.166336610 | 0.047511304 |
| 1.0 | 0.418255223 | 0.152356838 | 0.043003068 |

General relativity predicts 1.000 for every entry. `χ = 1` at `qb = 0` is *exact* (not approximate):
`G` is a five-step gradient, so it annihilates period-5 states identically. That is the cleanest
possible realization of round419 claim 4 — a system whose restoring force is in the accounting
gravitates in full, with half its energy kinetic at any instant — and the rest of the column is
R415 2.3's deficit for unbound motion, on the same lattice, in the same observable.

Also pre-registered: the established charged rest frequencies come out of the same operator —
`validate.py` V5 finds `ω² = 0.17274575 = (5−√5)/16 = sin²(π/5)/2` exactly in the qb = 0 spectrum, i.e.
`m2 = 0.4156269378`, the established value (round413 H1).

### 2.4 The equal-energy comparison

Four configurations at the same total energy density `1e-5`: a localized charged packet (`lump`,
Gaussian width 40 on the qb = 0 mode); the same packet at half energy plus massless radiation
(κ = 0.2011) at half energy; the same packet at half energy plus *relativistic charged* modes
(qb = π/5) at half energy; and radiation alone at half energy. Prediction:
`χ = Σ_groups (share)·χ_group` with the χ above, i.e. ≈ 0.995, 0.498, 0.707, 0.00125. Equivalently
`ΔQ/ΔE = χ_group` for the added component: **0.00125 for radiation and 0.418 for the hot charged
component, against 1 for general relativity.** The packet is a localized wave packet, not an exact bound
solution (the plane-symmetric sector has none); it disperses, and the model then predicts that its χ
*falls* as the gradient fraction grows. That is measured as a time series rather than a single number.

### 2.5 Convergence and controls (both experiments)

Two time steps (0.05, 0.025), two box sizes (1000, 2000; 4000 for the drift scaling), two spacings
(h = 1, 0.5, plus 0.25 in the χ curve), two seeds, amplitude ×2 and ×4 (the predictions are linear-order,
so a measured χ independent of amplitude is part of the test), energy conservation reported per run,
and the exact identity 0.2 monitored in every run. Probe response is measured as the *difference*
between a probe-on and a probe-off run with the identical bath realization, which removes the bath's own
content at the probe wavenumber; the strided second-difference frequency estimator is inverted exactly
for both the Verlet and the sampling bias, so the vacuum runs must return `ω²_vac` to ≤1e-9 relative —
if they do not, no response number is quoted.

### 2.6 What is *not* tested here, and the scope limit to carry

The plane-symmetric sector cannot carry a genuine bound object or a literal `1/r` far field; this lane
measures the monopole charge through the exactly equivalent periodic-box identity 0.2. The claim
"χ = 1 for a true bound object" rests on round411 (Q = E to 8e-11–1e-9 across a 13-member family) and
round405, not on this lane. The round405 radial continuum solver cannot see the `(kh)⁸` figure at all —
its spatial operator is a fourth-order Laplacian plus the exact continuum `M₀`, so its prediction for
radiation is exactly zero and its measurement is a floor, not the coupling. If it is run here, it is run
as the continuum control, and that is how its number is to be read.

---

## 3. Files

`lat.py` operators and modes; `validate.py` V0–V6 (run first, output `validate.txt`);
`predict.py`/`predict.txt` every pre-registered number; `cfg.py` the configuration table (imported by
both, so pre-registration and production cannot diverge); `run.py` the runner; `res/*.json` summaries;
`analyze.py` the tables in report.md.

---

## 4. Amendment (written after sections 1–3 were fixed and after the first production runs)

Everything in sections 1–3 was written before any production run and is pre-registered. This section
was written later. It records three additions, and it is kept separate so that the distinction between
a pre-registered prediction and a post-hoc one is never in doubt. Where an addition carries a
prediction, the prediction was still written here *before* the run that tests it, except where marked
"designed after seeing".

### 4.1 X5-D — background dependence of the drift law (coordinator message 2, mid-lane)

The coordinator's derivation replaces the drift law of section 2.5. The exact statement is

    d²ρ/dt² = -T̄/ρ ,    T̄ = trace density of everything except ρ itself,

not `ρ₀²` and not `√(2/ρ₀)`. Predictions fixed before the run (`rho0.py`):

* the flat direction is exact at every background ρ₀, not only ρ₀ = 1;
* at FIXED bath action (amplitude scaled so that E ∝ ρ₀, the adiabatic family), `d log|ρ̈|/d log ρ₀ = 0`
  and `d log t_collapse/d log ρ₀ = +1/2`;
* at FIXED bath energy density, `d log|ρ̈|/d log ρ₀ = -1` and `d log t_collapse/d log ρ₀ = +1`.

In both families the exponent is positive for the collapse time, never `-1/2`. Round410's `√(2/ρ₀)`
is the fixed-action case with the source scaled along with the background, as the coordinator says.

### 4.2 X5-C — periodic box against an isolated lump (coordinator message 2, mid-lane)

Averaging the identity 0.2 over a window W rather than the whole box gives

    d²⟨q⟩_W/dt² = -T̄_W + B_W ,

where `B_W` is a pure boundary term, because M and G are differences of translations and the sum over W
telescopes to its edges. Predictions fixed before the runs (`gauss.py` on the lattice, `mass2.cpp` in
the 3D radial continuum):

* `B_W = 0` identically for t < R (nothing has reached the edge) and the window average falls as
  `-T̄_W t²/2`;
* `B_W → -T̄_W` for t > R, i.e. **exact cancellation**, and the window average stops accelerating;
* the transition is at t = R for every R, i.e. it tracks the light-crossing time and nothing else;
* the whole periodic box has no edge and never stops.
* In 3D the stronger statement holds: the ball average is `-(3M/8πρ₀R³)·min(t,R)²`, so it stops moving
  altogether and plateaus at `-3M/(8πρ₀R)`. In 1D the retarded field of a point source grows linearly
  in time, so there the second derivative vanishes at t = R but the first does not. Both forms are
  measured; only the 3D one is the coordinator's literal prediction.

### 4.3 Analysis of the long-wave response with a bath (designed after seeing the first r_* runs)

The static-source estimator returns a fitted `P = k² + m²`. With a bath present the fit residual grows
with the fitting window, so a single number is not well defined. Added after seeing this: report
`m² = P_fit - P_vac` over 1, 2 and 4 free periods separately, take the 1-period value (lowest residual)
as the estimate, and quote the window dependence as the systematic. Report `m²/e_bath`, which is the
quantity the two hypotheses predict (`H_lift: +1`, `H_flat: χ(1-χ)`), and scan it against the bath's χ
(`s_*` configurations). The controls that make this measurement mean something were pre-registered in
2.5 and are unchanged: zero bath, neutral-sector bath, bath energy varied fourfold, two boxes, two
spacings, two time steps, two seeds, probe amplitude varied fourfold.

### 4.4 Full 3D lattice (added as a scope control)

`lat3.py` builds the operators on `L³ × 5` with no symmetry assumption and is checked against
round413's sparse 3D construction. It exists only to show that the flat direction, the identity 0.2,
χ and the drift are not artifacts of the plane-symmetric reduction. No new prediction: the numbers
must agree with the reduced ones.
