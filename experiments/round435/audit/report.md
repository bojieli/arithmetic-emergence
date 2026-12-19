# Round 435 — Coherence audit of rounds 429–434, and the corrections it forces

An adversarial consistency audit of the night's findings (A = arithmetic, B = spectrum, C = flat direction classically,
D = one loop, E = gravity, F = matter theory, G = matter measured). **Verdict: they do not fit together as stated.**
Several hits land on my own work and are recorded here as corrections.

## 1. The pinned runs do not implement the one-loop theory — my framing was wrong

**[Theorem, and the sharpest hit]** Freezing k = 0 leaves **every k ≠ 0 mode of σ massless**, so the 1/r binding is
fully intact in those runs. The one-loop potential gives σ a mass **at all k**. So round431's pinned runs are evidence
about **the classical theory with the zero mode removed**, *not* about the physical theory.

**Round431 claimed they were "the physically meaningful ones, because one loop fixes ρ anyway." That inference is
invalid** and is withdrawn. What survives: one loop *does* stop the drain (a local potential gives mass at all k, which
halts the drift), so the drainage of round431 is absent from the physical theory — but **no local mechanism removes
k = 0 alone**, which is what the pin does. The pin is not a stand-in for the loop.

**[Theorem] A second correction to round431's framing.** "Finite-volume artefact" is right only for *one object in
otherwise empty space*. At finite mean density the drain time is **ρ/√ε̄ = 1/√(4πG_eff ε̄)** — the free-fall time —
**independent of L**. So the drain is physical in any cosmological setting; what is an artefact is only the
*box-set* value measured for an isolated lump.

**[Theorem] Wording:** "radiate" and "persist indefinitely" cannot both be asserted. The honest claim is no decay above
a stated bound over a stated time, which in a periodic box is weak because the radiation returns.

## 2. Round432's numbers are a 25-mode reduction, and the full model's must be larger

**[Theorem]** On the flat ray the Hessian is D M₀ D, so with a uniform background m_i² = μ_i ρ²/N, giving the
ρ-independent **G_eff m_i² = μ_i/(4πN)** — an algebraic number fixed by the algebra. Hence the exact identity

    (m_σ/m_l)² = (G_eff m_l²) · Σ(m_i/m_l)⁴ / 2π

which my figures satisfy: 4.11e−4 × 402.5/2π = **0.02633** against the 0.02635 computed directly. ✓

**But Σ(m_i/m_l)⁴ = Σμ²/μ_min² = 6.71875/0.1292² = 402.5 is a sum over 25 modes.** In the full model there are **624
massive modes, each contributing ≥ 1**, so the sum is **≥ 624** and therefore

    **m_σ/m_lightest ≥ 0.202** in the 625-component model, against the 0.162 quoted

Round432 did scope its number to the 25-cell reduction and did reject the naive ×25 scaling (correctly — 25 copies would
give 25 zero modes, contradicting the one-dimensional kernel). **What it failed to say is that the full model's ratio
must be *larger*, which narrows the Yukawa window further** — partially back toward the concern that round432's
correction withdrew.

**[Theorem] An inconsistency of mine:** I quoted G_eff m² = 5.5e−4 using μ = 0.1727 (multiplicity 16) but
m_σ/m using μ_min = 0.1292 (multiplicity 10). The same lightest state must be used for both. With μ_min throughout,
**G_eff m² = 0.1292/(4π·25) = 4.11e−4**, not 5.5e−4.

## 3. Round431's binding has no controlled regime once σ is massive

**[Theorem, from standard Schrödinger–Newton numbers]** The ground state has R₉₉m ≈ 9.9/(N_p α) and binding per quantum
≈ 0.16(N_p α)², with α = G_eff m². **Fitting inside the Yukawa range** R < 1/m_σ ≈ 6.2/m **requires N_p α ≳ 1.6**,
which gives binding of order **40% of the rest mass** — where the non-relativistic reduction that produced the Choquard
equation is invalid. For R ≫ 1/m_σ, σ exchange becomes a **contact** attraction and the reduction is exactly the
**focusing cubic NLS that round431 excluded**, supercritical and unstable in three dimensions.

**So round431 §4's orbital stability belongs to the classical theory only.** What plausibly remains are ordinary
oscillons of 1–6 Compton wavelengths with ε ≳ 0.2 — and at that ε, exp(−c/ε) is not a small number, so **the
long-lifetime argument is lost too.**

**[Expectation] Round431's radiation claim is also incomplete:** the exponential suppression covers *single*-σ emission.
The σ²φ² vertex exists because m² ∝ (ρ+σ)², and **φφ → σσ has no form-factor suppression.**

## 4. Smaller corrections

- **The X̂₁³X̂₂ vertex does not witness Z₅.** **[Theorem]** It permits a **U(1) with charges (1, −3)**, exactly. Pinning
  Z₅ needs a second vertex — e.g. X̂₀X̂₁²X̂₃, which with reality (q₋ₖ = −qₖ) forces 5q₁ = 0. *Round433 and the article
  both asserted the single vertex as a witness; both are now corrected.* Whether this V contains the second vertex is a
  question about M₀ that remains unchecked.
- **Weinberg–Witten is vacuous here** — there is no massless helicity-2 state for it to forbid; the degree-of-freedom
  count already settles it. Round429's WW argument is redundant rather than wrong.
- **Derrick excludes only finite-energy *static lumps*.** On the reading that V has a Z₂^625 sign symmetry with
  (1/8)M_ii(X_i² − a²)² a double well, **static planar domain walls exist.**
- **C and D cannot both be true of one theory**, and E's classical half, F and G are all stated in C's world. Under D
  there is no long-range force, so **γ_PPN is moot** — and the model contains **no light to bend** in any case, σ being
  its only massless field.

## 5. Cross-checks that pass

- **E's coefficient 6 equals Nordström's 24πG at G = 1/(4πρ²)** — E and C agree exactly.
- E's anomaly term follows from V_eff = Bρ⁴(ln(ρ²/v²) − ½) with m_σ² = 8Bv². ✓
- G's ρ̈ = −ε_m/ρ follows from m ∝ ρ. ✓
- F's virial result at X = 0 does not clash with objects at ρ ≠ 0, because the 1/r tail makes the second moment diverge. ✓

## 6. What survives as model-specific

Only three things, and they are all algebraic:

1. **The exact Harper-block spectrum and its trace**, with the five-fold degeneracies and the Z₅ selection rules.
2. **G_eff m_i² = μ_i/(4πN)** — dimensionless couplings that are *algebraic numbers fixed by the algebra*, with no
   continuous freedom beyond the overall coupling.
3. **The single invariant Σ(m_i/m_l)⁴**, fixed by tr M₀² and the lightest eigenvalue.

Everything else — Gildener–Weinberg, the Landau pole, Nordström gravity (which is the whole of E), Derrick, oscillons,
the conformal virial identity — is **standard field theory restated**. The dilaton-bound object is generic to any
scale-invariant model with one flat direction.

## 7. The four pillars, honestly

| claim | status |
|---|---|
| arithmetic | **input, not output** (multiplication is in the composition law) |
| three dimensions | **input** — quartic marginality and Hartree stability at d = 3 are consistency observations, not explanations, since degree 4 was chosen |
| relativistic time | **input** (the kinetic term is postulated); a common speed across components is protected by the symmetry; whether the *lattice rule* yields Lorentz invariance is **untested** |
| stable matter | **not established** — long-lived objects exist only classically, nothing is conserved to protect them, and the one-loop case is untested |
| gravity | **refuted twice** — Nordström classically, short-range Yukawa at one loop |

**A question the results would support:** *which low-energy data does a finite Heisenberg-symmetric quartic rule fix?*
Answer: mass ratios, selection rules, and a universal scalar force strength — classically.

## 8. The named next check

Diagonalise the **full 625×625 M₀**: confirm exactly one zero eigenvalue with a componentwise-positive kernel vector,
identify the true lightest μ, compute tr M₀², and recompute m_σ/m_l = √(Σμ²/(8π²Nμ_l²)) at N = 625. 

**That cross-check has been run, and it reconciles.** The exact identity is
(m_σ/m_l)² = Σμ²/(8π²N μ_l). Inverting it from 0.026346:

| μ_l used | implied Σμ² |
|---|---|
| **0.1291940014** (the true lightest) | **6.7187 = 215/32 ✓ exact** |
| 0.1727457514 (the other one) | 8.9836 |

So the audit's "≈ 8.95, which should come out rational" is **what one gets from the wrong lightest eigenvalue** — the
very inconsistency it correctly flagged in my G_eff m² figure, reproduced in its own cross-check. **Round432's
Σμ² = 215/32 and m_σ/m_l = 0.1623 are self-consistent.** Confirmed numerically:
G_eff m_l² = 0.1291940014/(4π·25) = **4.1124e−4**, and 4.1124e−4 × 402.5/2π = 0.026346 ✓.

**Secondary:** if X² means a group-algebra (convolution) square rather than a componentwise one, square-zero nilpotents
make V vanish on a larger set and "one flat direction" fails outright. The componentwise reading is what round432's
reconstruction assumed and what reproduced the exact eigenvalues, which supports it.
