# R423 math: verification of seven claims from R417/relational and R412/dimension

2026-12-15. Pure mathematics. Sources read: `round417/relational/report.md` (claims 1 to 6, 12) and
`round412/dimension/report.md` (orbit formula, binding exponent), plus `round412/dimension/orbit.py`, `orbit.txt`,
`expo.txt` and `round417/relational/readout.py` for definitions. Symbolic checks are in `checks.py` in this directory
(`uv run --with sympy python3 checks.py`; all assertions pass). Each identity marked "[checked]" below is asserted there.

Notation. H = P·P/2 + U(Q) on R^2n, U ≥ 0 and C². X_H = (P, −∇U) is the Hamiltonian vector field, {f, H} = df(X_H) =
P·∇_Q f − ∇U·∇_P f. An equilibrium is a point with P = 0, ∇U = 0. "Orbit" means the image O of a maximal solution.

Summary of verdicts

| # | claim | verdict |
|---|---|---|
| 1 | relational data = unparametrized orbit | proved under stated extra assumptions (three wording repairs) |
| 2 | dt = P·dQ/P·P, Jacobi | proved; "extends continuously" and "Jacobi's principle" need to be stated more exactly |
| 3 | good clocks are exactly a·t + b | proved, and stronger than stated: holds for n ≥ 2; refuted for n = 1; four hypotheses must be explicit |
| 4 | origin, sign, unit are the only redundancies | each item proved; completeness proved under stated extra assumptions; not complete for n = 1 or on a single orbit |
| 5 | where relational time does not exist | proved; (c) is true but is the weakest form of the obstruction |
| 6 | time dilation identity | proved; "every covariant timescale" needs one qualifier |
| 7 | orbit formula; binding exponent | formula proved for the stated test-body model; "only d = 3" needs "among d ≥ 3"; exponent proved under stated assumptions and does not need degree-four homogeneity |

Nothing was refuted outright. The one error of substance is in claim 3 (the role of n ≥ 3) and it errs on the cautious
side. One slip of a factor λ is noted there.

---

## 1. Relational data are the unparametrized orbit. PROVED UNDER STATED EXTRA ASSUMPTIONS

Definition: R_F = F(O) ⊂ R², F = (θ, s).

(a) Proved. R_F is defined from the set O only. A reparametrization changes the map t ↦ y(t), not its image.

(b) True only in a weaker form than written. From F and R_F one can form F⁻¹(R_F), which contains O. It equals O iff no
point off O has its F-value in R_F. Injectivity of F on O does not give that. What is true:

- If F is injective on a known set S ⊇ O, then O = (F|S)⁻¹(R_F).
- Two real readouts can be injective only on a set of dimension at most 2 (invariance of domain), so for n ≥ 2 a single
  pair never separates orbits of the full phase space. One needs a separating family (for example the 2n coordinate
  functions, or 2n − 1 functions on an energy surface), with R_F the image in R^2n.

(c) Proved. On a connected arc A with {θ, H} ≠ 0, dθ/dt is continuous and never zero, so it has one sign and θ|A is
strictly monotone, hence injective. S := s ∘ (θ|A)⁻¹ is a well-defined function on the interval θ(A) and
F(A) = graph(S). It is C¹ with dS/dθ = {s, H}/{θ, H}. Uniqueness is immediate. Caveat: the set R_F of the whole orbit
may have several points above one θ; S is a branch of it, and choosing the branch requires knowing the arc.

(d) Proved, with a one-line argument that the report omits. If O ≠ O′, take y in one and not the other, say y ∈ O \ O′,
and θ(z) = |z − y|². Then 0 ∈ θ(O) and 0 ∉ θ(O′). This works even when O′ is dense near y.

What fails at a turning point of the clock. Let {θ, H} vanish and change sign at y* = y(t*), with θ̈(t*) ≠ 0.

- θ is two-to-one near y*: θ − θ* ≈ θ̈*(t − t*)²/2. Only values on one side of θ* are attained.
- R_F is locally a fold, with two branches S±(θ) = s* ± ṡ* √(2(θ − θ*)/θ̈*) + O(θ − θ*). It is not the graph of a
  function of θ, and dS/dθ diverges as an inverse square root unless ṡ* = 0 as well.
- Nothing is lost if s is monotone there: the same set is the graph of θ as a function of s. So the orbit is still
  determined; only the choice of independent variable fails. A point where both brackets vanish and F is not injective
  nearby is a genuine loss.
- Order along the orbit is not in R_F. Passing through the fold, the set does not say which branch is earlier.

Three repairs to the wording.

1. "Exactly the unparametrized orbit" means the unoriented orbit as a set. Orientation is extra data. (It is recovered
   if P is among the readouts and the kinetic form is known, since dQ = P dt.)
2. "With a counting (unwrapped) clock the whole orbit is one oriented graph": an unwrapped phase is not a function on
   phase space. It is a function on the history, defined using continuity and order along the orbit. So this sentence
   uses the ordered one-parameter history, which the report elsewhere lists as an assumed input. It is consistent, but
   it is not a consequence of coincidences alone.
3. "The phase of a (Q, P) pair has no turning points" is not true in general. For θ = atan2(p, q) of one pair,
   dθ/dt = −(p² + q ∂U/∂q)/(q² + p²), which keeps its sign iff p² + q ∂U/∂q > 0 along the motion. That holds for a
   pair with a restoring force about q = 0 and fails otherwise.

## 2. Elapsed time from the orbit and the kinetic form. PROVED

Formula. Hamilton's equation dQ = P dt gives P·dQ = P·P dt, so dt = P·dQ/P·P where P ≠ 0. Since P·P = 2(E − U) and
|dQ| = |P| dt, also dt = |dQ|/√(2(E − U)). With a general kinetic form P·M⁻¹P/2 the same steps give dt = P·dQ/(2T).

Which data each form uses.
- First form: the oriented phase-space arc and the kinetic form. U does not enter. This is the precise sense of
  "kinetic form alone".
- Second form: the configuration path, U and E. It is not "kinetic form alone".

Isolated zeros of P. Proved as stated. If P(t0) = 0 then Ṗ(t0) = −∇U(Q(t0)). If that vanishes, (Q(t0), 0) is an
equilibrium and, by uniqueness of solutions (Picard–Lindelöf; ∇U locally Lipschitz), the orbit is that point. Otherwise
P(t) = −∇U(Q0)(t − t0) + O((t − t0)²) ≠ 0 for 0 < |t − t0| < δ.

"Extends continuously": true in the following sense, and only in that sense.
- On a non-equilibrium orbit X_H ≠ 0, so the orbit is a smooth immersed curve and dt is the smooth 1-form on it dual to
  X_H. P·dQ/P·P equals it where P ≠ 0, so it has a smooth extension. The extension is not given by the formula (0/0).
  A formula valid everywhere on the orbit is dt = (P·dQ − ∇U·dP)/(P·P + ∇U·∇U); it uses U.
- Using only P·dQ/P·P, the time through a turning point is an improper integral that converges. With τ = t − t0 and
  g = |∇U(Q0)|: arc length from the turning point σ = gτ²/2, E − U = gσ + …, and
  ∫ dσ/√(2gσ) = √(2σ/g) = τ [checked]. The integrand in arc length is unbounded, ∝ σ^(−1/2), so "continuous" is false
  for the configuration-space density.
- At a turning point the solution is time-symmetric, Q(t0 + τ) = Q(t0 − τ) (reversal symmetry plus uniqueness), so the
  configuration path retraces itself. The configuration image as a set does not say how many times an arc is traversed;
  the phase-space orbit does.

Net statement: t(b) − t(a) = ∫ P·dQ/P·P over the oriented phase-space arc, an improper integral at the isolated zeros of
P. Correct. The numerical remark in the report (residual set by the integrator step) is not a mathematical claim and was
not re-run.

Identification. This is not Jacobi's principle; it is the time-recovery equation that accompanies it. Precisely:
- Maupertuis–Jacobi principle (Arnold, *Mathematical Methods of Classical Mechanics*, §45 D; Landau & Lifshitz,
  *Mechanics*, §44): in the region U < E, the configuration paths of energy E are the geodesics of the Jacobi metric
  ds_J² = 2(E − U) dQ·dQ, that is, extremals of ∫ √(2(E − U)) |dQ| at fixed endpoints. Time does not appear.
- Time is then restored by the energy integral (dσ/dt)² = 2(E − U), dσ = |dQ|, equivalently dt = ds_J/(2(E − U)).
  This second line is exactly claim 2. It is what Barbour calls ephemeris time.
- The geodesic statement was not used or proved in R417. Standard caveat: the Jacobi metric degenerates on U = E, which
  is where the improper integral above occurs.

## 3. Admissible clocks. PROVED, STRONGER THAN STATED (n ≥ 2); REFUTED FOR n = 1

Formula. With ds = λ dt and ′ = d/ds: Q′ = P/λ and
Q″ = (1/λ) d/dt (P/λ) = −∇U/λ² − ({λ, H}/λ³) P = −∇U/λ² − μP [checked, n = 3, arbitrary λ(Q, P)].
Equivalently Q″ = −∇U/λ² − (ln λ)′ Q′. Slip in the report: consequence (ii) writes the extra term as −μ Q_s; it is
−μλ Q_s = −({λ, H}/λ²) Q_s.

Hypothesis, made exact. On an open set W of phase space, Q″ = −G(Q) for some vector field G that depends on Q only.
(The report takes G = ∇Ũ; the gradient property is not needed and comes out as a conclusion.) Then

  (*) G(Q) − ∇U(Q)/λ² = μ P on W.

The report's argument, n ≥ 3. Correct. Fix Q. The left side of (*) lies in S(Q) = span{G(Q), ∇U(Q)}, of dimension at
most 2 and independent of P. The P-fibre of W over Q is open in R^n. If n ≥ 3, S(Q) is a proper subspace, so P ∉ S(Q)
on an open dense subset of the fibre; there μP ∈ S(Q) forces μ = 0; by continuity μ = 0 on W. Then G = ∇U/λ². Where
∇U ≠ 0 this gives λ² = |∇U|/|G|, a function of Q. Then μ = 0 reads P·∇_Q λ(Q) = 0 for an open set of P, so ∇λ = 0 and
λ is locally constant. Also G = ∇(U/λ²), a gradient.

Exactly where n ≥ 3 is used: only to make S(Q) a proper subspace when G and ∇U are linearly independent. If G ∥ ∇U the
same argument works for n = 2.

n = 2: the conclusion still holds; the report's proof does not reach it. Write P = |P| e, e = (cos φ, sin φ),
e⊥ = (−sin φ, cos φ), a = ∇U, b = G at a fixed Q.
- Normal component of (*): b·e⊥ = a·e⊥/λ². So λ⁻² = r(Q, φ) := (b·e⊥)/(a·e⊥): λ depends on the direction of P, not on
  |P|.
- Then {λ, H} = |P| e·∇_Q λ − (a·e⊥) λ_φ/|P|, so μ|P| = |P|² (e·∇_Q λ)/λ³ − (a·e⊥) λ_φ/λ³.
- Tangential component of (*): b·e − (a·e) r = μ|P|. The left side does not depend on |P|, and |P| ranges over an
  interval, so e·∇_Q λ = 0 and b·e − (a·e) r = −(a·e⊥) λ_φ/λ³ = (a·e⊥) r_φ/2.
- With D = a₁b₂ − a₂b₁: the left side is −D/(a·e⊥) and the right side is +D/(2 a·e⊥) [checked]. Hence D = 0, G ∥ ∇U,
  r does not depend on φ, λ = λ(Q), and e·∇_Q λ = 0 for an open set of e gives λ constant.
So for n = 2 the admissible clocks are again a·t + b.

n = 1: the conclusion fails. There is no normal direction, and (*) is one scalar equation for λ. Take any Φ with Φ′ > 0
and set
  λ(q, p) = |p| / √(2[Φ(H) − Φ(U(q))]), with λ = Φ′(U)^(−1/2) at p = 0.
λ is smooth and positive. Since q′ = p/λ, (q′)²/2 + Φ(U(q)) = Φ(H) is conserved, so q″ = −dΦ(U)/dq: an autonomous
Newtonian law with Ũ = Φ∘U [checked for Φ = exp]. Simplest instance, Φ(u) = u²: λ = (H + U)^(−1/2), Ũ = U², and
{λ, H} ≠ 0 [checked]. The clock is not affine in t on any orbit, yet the s-law has the admissible form. Why: for n = 1
the orbits are the level sets of H in every case, and the only content of the law is one energy relation, which a
state-dependent clock can absorb.

Hypotheses that must be stated with the theorem.
1. Open set of phase space, not one orbit. On a single embedded orbit arc every clock is admissible: put
   Ũ = −|Q′|²/2 + const on the curve and extend it off the curve with normal derivative −Q″_⊥ (tubular neighbourhood).
   So the theorem is about a family of motions seen with one clock. This is the exact content of the report's "needs
   another subsystem to watch".
2. The force must not depend on velocity. "Autonomous and second order" alone excludes nothing: wherever P ↦ P/λ(Q, P)
   is locally invertible, Q″ = −∇U/λ² − μP is some function F(Q, Q′).
3. ∇U ≠ 0 on a dense subset of the Q-projection of W. On an open set where U is constant, any first integral is
   admissible, for example λ = |P| (arc length: free motion has Q″ = 0).
4. One and the same G on W. λ = g(H) has μ = 0 and gives s = g(E)·t, affine on every orbit, but ∇U/g(H)² depends on P,
   so it is excluded only by requiring one law across energies. Also "constant" means locally constant: one value per
   connected component.

Remarks.
- Explicitly time-dependent universal clocks s = τ(t) give Q″ = −∇U/τ̇² − (τ̈/τ̇³)P, autonomous in s iff τ̈ = 0.
- If the clock is a separate, uncoupled subsystem (λ depends on clock variables only, and one watches an independent
  subsystem with n_o ≥ 1), the proof is shorter and needs no dimension count: in (*) restricted to the observed
  components the left side does not depend on the observed P_o while μ does not either, so μP_o constant in P_o forces
  μ = 0; then λ must be one number for all clock states.

## 4. Redundancies of the time parameter. ITEMS PROVED; COMPLETENESS PROVED UNDER STATED EXTRA ASSUMPTIONS

(a) Origin. H has no explicit t, so y(t + b) is a solution when y(t) is. Proved.

(b) Sign. H(Q, −P) = H(Q, P). If (Q(t), P(t)) is a solution, (Q̃, P̃)(t) = (Q(−t), −P(−t)) satisfies dQ̃/dt = P̃ and
dP̃/dt = −∇U(Q̃). Proved.

(c) Unit. For H_c = P·P/2 + c²U put Q_c(t) = Q(ct), P_c(t) = cP(ct): d²Q_c/dt² = c² Q̈(ct) = −c²∇U(Q_c). Proved. Two
precisions:
- This is not a symmetry of a fixed H. It is a relabelling within the family {P·P/2 + c²U}: configuration orbits are
  identical, momenta are rescaled by c, energy by c². It is the statement that the overall scale of U relative to the
  kinetic form is a choice of time unit.
- "Only frequency ratios are observable" follows, because every frequency of every solution is multiplied by |c|.

Completeness. Combine claim 3 with (a) to (c):
- For n ≥ 2, ∇U ≠ 0 on a dense set, and clocks of the form ds = λ(Q, P) dt or s = τ(t), the reparametrizations that
  keep the form "Q″ = position-dependent force" on a connected open set are exactly s = a·t + b, a ≠ 0. This is the
  affine group of the line. b is (a); the sign of a is (b); |a| is (c) with c = 1/|a|. So within this class the list is
  complete.
- Not complete for n = 1 (claim 3 counterexample), nor on a single orbit, nor per energy shell (λ = g(H)) unless one
  law is required across shells.
- Not complete in the smooth limit: the choice of time slicing (boosts) is a further redundancy. The report lists it as
  4(d), so the "only three" wording applies to the finite-dimensional H alone.

One relation the report does not state, relevant to "unit". If U is homogeneous of degree k, then for a fixed H,
Q(t) ↦ κ Q(κ^((k−2)/2) t) maps solutions to solutions (mechanical similarity, Landau & Lifshitz §10): acceleration
κ·κ^(k−2) Q̈ = −κ^(k−1)∇U(Q) = −∇U(κQ). For the smooth limit with V of degree four in 3+1 dimensions the corresponding
symmetry is X(x, t) ↦ κ X(κx, κt). So there the time unit is tied to the amplitude and length units by an actual
symmetry acting on the solution space, in addition to being a relabelling of H. This does not add a redundancy of the
parameter on a given orbit; it says no solution-independent time unit exists. If the lattice U contains a quadratic
gradient term with fixed spacing it is not homogeneous and has no such symmetry.

## 5. Where relational time does not exist. PROVED; (c) IS THE WEAKEST FORM

(a) Proved. An equilibrium orbit is one point; R_F is one point for every F.

(b) Proved. A periodic orbit is an embedded circle; every phase-space readout is T-periodic along it, so readouts
determine t modulo T at best (exactly modulo T if F is injective on the orbit). Addition: on a non-closed recurrent
orbit (dense winding on a torus) the orbit is an injectively immersed line, so time is recoverable from the ordered
history, but not from R_F as a subset of the plane with its subspace topology, since nearby points of R_F can be
arbitrarily far apart in time.

(c) Proved as stated: {τ, H} = dτ(X_H), and X_H = 0 at a critical point of H. H has critical points here (the line of
equilibria at P = 0).

How it relates to the standard statement. The global time problem (Hájíček 1986; Kuchař 1992; Isham 1993; cited from
memory, not re-read) is the non-existence of a function on the constraint surface whose level sets are crossed exactly
once by every dynamical orbit. For an unconstrained system the analogue is a function increasing along every orbit of
the phase space with equilibria removed. Claim (c) only uses the equilibria, which that formulation removes anyway. The
obstruction that survives their removal is recurrence:
- On a periodic orbit of period T, ∫₀ᵀ {τ, H} dt = τ(y(T)) − τ(y(0)) = 0, so {τ, H} > 0 cannot hold on it. Thus (b)
  already implies a stronger (c): no continuous time function on any invariant set containing a periodic orbit.
- On a compact invariant set a continuous τ attains its maximum, where dτ/dt = 0.
- On a compact regular energy surface the flow preserves the Liouville measure, so almost every point is recurrent
  (Poincaré recurrence theorem) and no continuous function increases strictly along all orbits.
- General form: Conley's theorem (C. Conley, *Isolated Invariant Sets and the Morse Index*, 1978) gives a continuous
  function strictly monotone along orbits exactly off the chain-recurrent set. A global time exists iff, away from
  equilibria, nothing is chain recurrent, and then one needs in addition a global section (Hausdorff orbit space).
So (c) is correct but should be stated as: no global time because of recurrence, of which equilibria and periodic orbits
are the two simplest cases. The Unruh–Wald remark in the report is a quantum statement and is not checked here.

## 6. Time dilation as an identity. PROVED; ONE QUALIFIER ON "EVERY TIMESCALE"

Setting: □X = ∇V(X), □ = −∂_t² + Δ, c = 1, X a multiplet of scalars.

Step 1, invariance. Let t′ = γ(t − vw), w′ = γ(w − vt), x⊥′ = x⊥, γ = (1 − v²)^(−1/2), and X_v(x, t) = X(x⊥, w′, t′).
Chain rule: ∂_t = γ(∂_t′ − v∂_w′), ∂_w = γ(∂_w′ − v∂_t′), so ∂_t² − ∂_w² = γ²(1 − v²)(∂_t′² − ∂_w′²) = ∂_t′² − ∂_w′²
[checked]. V acts on values only. So X_v is a solution iff X is.

Step 2, scalar readouts. Call f a local scalar readout if fX (`p`) is a function of X(p) and of Lorentz-invariant
contractions of its derivatives at p (∂_μX_i ∂^μX_j, □X_i, and so on). Then fX∘Λ⁻¹ (`p`) = fX (`Λ⁻¹p`), by the tensor
transformation of derivatives and invariance of η.

Step 3, the worldline. At (w, t) = (vt, t): w′ = γ(vt − vt) = 0 and t′ = γ(t − v²t) = t/γ [checked]. Hence
f_v(0, vt, t) = f(0, 0, t/γ) for all t. QED.

Stronger statement. No property of X was used: not periodicity, not stationarity, not localization, not finite energy.
The whole history h(t) = f(0, 0, t) on the rest worldline is mapped to h_v(t) = h(t/γ). Therefore every quantity
computed from that history (interval between zero crossings, instantaneous frequency, decay or drift time, time to
reach a given value) is multiplied by γ in laboratory time, with the same γ for every f and every species. More
generally, f_v at (x⊥, vt + a, t) equals f at (x⊥, γa, t/γ − γva): any comoving point has rate factor 1/γ and a constant
offset −γva.

The qualifier. "Every covariantly defined internal timescale is dilated by γ" is true for timescales between events at
the same rest-frame position. For two events with rest-frame separation (Δt′, Δw′) the laboratory separation is
Δt = γ(Δt′ + vΔw′). A timescale defined between events at different places in the object (a tick at the centre and its
arrival at a shell, say) is not multiplied by γ alone.

What is not covered, because the readout is not a local scalar on the worldline.
1. An integral over a surface of constant laboratory time (aperture or cell integral). Exactly,
   ∫ f_v(x, t) d³x = γ⁻¹ ∫ f(x⊥, w′, t/γ − vw′) d²x⊥ dw′: a laboratory slice samples rest times spread over v × (size).
   For a strictly periodic f each harmonic k keeps the rate kω/γ but is reweighted by the profile's form factor at
   wavenumber kωv, so amplitude and waveform change. For a drifting, radiating f there is no identity with the rest
   aperture integral at any single time.
2. A centroid defined on laboratory slices, ∫ x g d³x / ∫ g d³x. Same tilt, now weighted by position. For a
   non-stationary packet it need not move at v. Exception: the centroid of the energy density T⁰⁰ of an isolated
   finite-energy solution moves at exactly P/E (conservation of the boost charge), which is v for the boost of a
   zero-momentum solution; but T⁰⁰ itself is not a scalar.
3. Tensor components at a point: ∂_tX (the canonical momentum), T⁰⁰, charge density. At the centre of a lump even in
   w′, ∂_tX_v = γ ∂_t′X. So a phase built from the pair (X, ∂_tX) is not a scalar readout; it becomes one if the
   proper-time derivative u^μ∂_μX along the worldline is used, which is ∂_tX/γ at such a centre. `readout.py` does use
   p/γ, so the R417 phase is covered for packets symmetric about the worldline.
4. Global slice integrals: energy (×γ, a vector component). Spectra taken at a fixed laboratory point (Doppler
   shifted). Any two-point readout pairing laboratory-simultaneous points.

The report's exclusions (i) to (iii) (preparation, lattice, finite box) are correct and are not mathematical gaps in the
identity.

## 7. Orbit formula and binding exponent. PROVED UNDER STATED EXTRA ASSUMPTIONS

### 7a. κ²/Ω²

Model (this is what `orbit.py` integrates and what the formula assumes): a test body whose rest mass is mρ(r), in a
static exterior ρ = 1 − C/r^(d−2), harmonic in d dimensions; x = 1 − ρ = C/r^(d−2) ∈ (0, 1).
L = −mρ(r)√(1 − ṙ² − r²φ̇²).

Derivation. Conserved: E = mργ, ℓ = mργ r²φ̇. Then φ̇ = ℓ/(E r²) and γ⁻² = m²ρ²/E² give
E² ṙ² + W(r) = E², W = m²ρ² + ℓ²/r².
- Circular orbit: W′ = 0 ⇒ ℓ² = m² r³ρρ′.
- Ω² = ℓ²/(E² r⁴). Radial: E² r̈ = −W′/2 ⇒ κ² = W″/(2E²).
- W″ = 2m²(ρ′² + ρρ″) + 6ℓ²/r⁴ = 2m²(ρ′² + ρρ″ + 3ρρ′/r).
- κ²/Ω² = W″r⁴/(2ℓ²) = 3 + rρ″/ρ′ + rρ′/ρ.
- With rρ′ = (d − 2)x, rρ″/ρ′ = −(d − 1): κ²/Ω² = (4 − d) + (d − 2)x/(1 − x) = [(4 − d) + 2x(d − 3)]/(1 − x)
  [checked]. Agrees with `orbit.txt` (for example d = 3, x = 0.2: 1.25000 predicted, 1.24961 integrated).
Also E²/m² = ρ(ρ + rρ′) = (1 − x)(1 + (d − 3)x) [checked]. The formula is exact in x for this model, not a weak-field
expansion.

Consequences.
- d = 3: 1/(1 − x) > 0 for all x, and → 1 as x → 0 (Newtonian closed orbits, Bertrand's theorem). Stable at first
  order. Binding 1 − E/m = 1 − √(1 − x) ≈ x/2. Proved.
- d = 4: 2x/(1 − x) > 0 for all x ∈ (0, 1), → 0 as x → 0. Since Ω² ∝ x/r², κ² ∝ x²: neutral at first order, stable at
  second. E² = m²(1 − x²), binding ≈ x²/2. Proved.
- d = 5: (4x − 1)/(1 − x) > 0 iff x > 1/4. d = 6: 2(3x − 1)/(1 − x) > 0 iff x > 1/3. Proved. In general for d > 4:
  stable iff x > (d − 4)/(2(d − 3)), tending to 1/2.

Corrections and limits of the statement.
1. "Stable at first order only for d = 3" is true among integer d ≥ 3. The Newtonian term 4 − d is positive for every
   d < 4; at d = 2 the general formula 3 + rρ″/ρ′ + rρ′/ρ gives 2 + rρ′/ρ > 0. (The power-law formula does not apply at
   d = 2, where ρ is logarithmic.) The report's own table says this; the one-line summary should too.
2. Stable is not the same as bound. E < m iff x > (d − 4)/(d − 3): never an issue at d = 3, 4; at d = 5 only for
   x > 1/2, at d = 6 only for x > 2/3. So at d = 5 the orbits with 1/4 < x < 1/2 are linearly stable but have E > m: a
   local minimum of W behind a barrier, not a bound state. The report does not say this.
3. The d = 5, 6 thresholds are strong-field statements (x of order 1). They hold only as far as the model holds there:
   exactly harmonic exterior, mass exactly ∝ ρ, no back-reaction of the body on the field, no scalar radiation. The
   first two are where degree-four homogeneity enters, as the report says. The first-order statements (4 − d) need only
   the 1/r^(d−2) field of a massless mode.
4. Stability here is linear radial stability in the orbital plane. Out-of-plane oscillation in a central field has
   frequency Ω and is neutral in every d.

### 7b. Binding exponent 2/(4 − d)

Derivation. In the small-charge limit the lump is wide and its frequency tends to the mass m of the charged mode, so
the non-relativistic reduction applies: a slowly varying envelope χ with N = ∫|χ|² ∝ J, attracted to itself through a
static massless field φ. This is the Schrödinger–Newton (Choquard, Hartree) system in d dimensions:
  −Δχ/(2m) + mφχ = εχ,  Δφ = g|χ|²,
with kernel ∝ |x|^(−(d−2)).
- Scaling: if (χ, φ, ε) is a solution so is (a²χ(ax), a²φ(ax), a²ε), with N ↦ a^(4−d)N.
- Hence ε ∝ N^(2/(4−d)) exactly within this system, and since E = mN + E_SN with E_SN ∝ Nε, the binding fraction
  1 − E/(mJ) ∝ J^(2/(4−d)). The size scales as J^(−1/(4−d)).
- Heuristic version: kinetic N/(mR²) against potential −gN²/R^(d−2); a minimum at finite R exists iff d − 2 < 2.
- Values: 4/3, 2, 8/3, 4 at d = 2.5, 3, 3.25, 3.5 [checked]. The arithmetic in the report is right.

Assumptions the exponent needs.
1. The mediator is exactly massless, so the kernel is |x|^(−(d−2)) out to the lump size, which diverges as J → 0. With
   any mediator mass μ the attraction becomes a contact term once the size exceeds 1/μ, the balance is N/R² against
   N²/R^d, and for d > 2 there is no small-charge bound branch. Essential.
2. 2 < d < 4. d < 4 is L²-subcriticality of the Hartree problem with this kernel (existence of the ground state:
   Lieb 1977 for d = 3; d = 4 is the critical case, with a threshold charge instead of a power law, consistent with the
   report's J_min). d > 2 is needed for a decaying field and a finite free-mass reference mJ.
3. A conserved charge and a nonzero mass of the charged mode at the chosen point on the line of equilibria.
4. The mass of the charged mode has nonzero first derivative along the massless direction (linear coupling). The
   attraction is then automatic in sign.
5. Other self-interactions are subleading. A quartic contact term contributes N²/R^d, smaller than the long-range term
   by R⁻² → 0. Relativistic and mediator-nonlinearity corrections are of relative order of the binding fraction itself.

Does it need degree-four homogeneity? No. It needs assumptions 1 to 5 only, and 1 and 4 are what the line of equilibria
supplies. Homogeneity of degree four is one way to obtain them without tuning: if X₀ is a critical point so is κX₀
(∇V is homogeneous of degree three), V = X·∇V/4 = 0 there, and the Hessian is homogeneous of degree two, so every
mass is exactly proportional to ρ and dm/dρ = m/ρ ≠ 0. It fixes the coefficient and the form of the corrections, not
the exponent. A potential with an exact flat direction and position-dependent mass but no homogeneity gives the same
2/(4 − d). The report's attribution ("needs only the exactly massless attractive mode") is correct, with assumption 4
added.

On the measured values. From `expo.txt` the fitted exponents exceed the prediction by 0.1%, 1.7%, 3.8% and 7.0% at
d = 2.5, 3, 3.25, 3.5, and by 17% at d = 3.75 (9.374 against 8; not quoted in the report). The excess grows steadily
towards d = 4, the fitted size exponents deviate more (−2.358 against −2 at d = 3.5), and the fit windows are narrow
(J spans a factor 1.37 at d = 3.5 and 1.11 at d = 3.75, at binding fractions 10⁻³ to 10⁻²). Relativistic corrections of
the order of the binding fraction are too small to account for 7%. So the data support 2/(4 − d) to a few per cent for
2.5 ≤ d ≤ 3.5; they do not confirm it to the precision the quoted digits suggest, and the source of the systematic
excess (finite box is the obvious candidate, since size grows as J^(−1/(4−d))) is not identified. This is a remark on
the existing table, not a new computation. The d = 1 and d = 2 rows of `expo.txt` (1.064 against 0.667, 1.281 against
1) lie outside the range of the derivation.

---

## Standard results invoked

- Picard–Lindelöf uniqueness (claims 2, 5).
- Maupertuis–Jacobi principle and Jacobi metric: Arnold §45 D; Landau & Lifshitz, *Mechanics*, §44 (claim 2).
- Mechanical similarity: Landau & Lifshitz §10 (claim 4).
- Invariance of domain (claim 1b).
- Poincaré recurrence theorem; Conley's theorem on complete Lyapunov functions (claim 5).
- Lorentz invariance of the d'Alembertian; centre-of-energy theorem (claim 6).
- Bertrand's theorem; Newtonian epicyclic relation κ² = 3Ω² + Φ″ (claim 7a).
- Scaling of the Schrödinger–Newton (Choquard) system; Lieb, Stud. Appl. Math. 57, 93 (1977) (claim 7b).

References to Hájíček, Kuchař, Isham, Conley and Lieb are from memory and were not re-read for this review.
