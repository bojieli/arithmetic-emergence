# Round 432 — The one-loop lifting, computed from the actual spectrum

Round 429 (gravity) and round 431 (binding) both ran into the same split: the classical theory has an exactly flat
direction, a massless mediator and a 1/r force, while at one loop the flat direction lifts, ρ is fixed and the force
becomes Yukawa. The article draws on both. This round settles which, by computing the lifting rather than estimating it.

## 1. The lifting is unavoidable, for a reason stronger than "no symmetry protects it"

**[Theorem]** The one-loop running obeys μ dV/dμ = (1/32π²)Tr[(V″)²], which on a flat ray equals **2Bρ⁴ > 0**. So
*"M₀ has a kernel" is not an RG-invariant statement* — it can hold at **one scale only**. The flat direction is not a
property of the theory; it is a property of a choice of renormalisation point.

Nothing protects it: there is no supersymmetry, σ's shift symmetry is *nonlinearly realised scale invariance* and scale
invariance is anomalous, and a 4D scalar quartic has no interacting fixed point where β = 0 could rescue it.
**[Standard]** With only scalars in the loop, **B > 0 strictly** whenever any mᵢ ≠ 0.

Gildener–Weinberg then gives V₁(ρ) = Bρ⁴[ln(ρ²/⟨ρ⟩²) − ½] with B = (1/64π²)Σᵢcᵢ², cᵢ ≡ mᵢ²/ρ², and

    m_σ² = 8B⟨ρ⟩² = (1/8π²) Σᵢ mᵢ⁴/⟨ρ⟩² ,    V_min = −B⟨ρ⟩⁴/2 < 0

One thing *improves*: ρ ≠ 0 becomes **derived** (V_min < 0 beats the origin) rather than assumed.

## 2. The spectrum, computed

The operator is **Mr(r) = [diag(4 − 2cos(2πr x/5)) − U − Uᵀ]/8**, x = 0…4, U the 5-cycle — a Harper-type matrix per
charge sector. The 25-cell spectrum, with the sector-0 zero mode removed:

| μ (eigenvalue of Mr, = the quoted m²) | multiplicity |
|---|---|
| 0 | 1 |
| **0.1291940014** | 2 |
| **0.1727457514** | 4 |
| 0.2856606152 | 2 |
| 0.3872358709 | 2 |
| 0.4522542486 | 4 |
| 0.4780536869 | 2 |
| 0.6685517500 | 2 |
| 0.7719463131 | 2 |
| 0.7915936334 | 2 |
| 0.8627641291 | 2 |

**Validation:** the two lowest entries are exactly **(5−√5)/16 = 0.1727457514** and
**(15−√5−√(70+2√5))/32 = 0.1291940014**, the project's known closed forms. The operator is the right one.

**Σᵢμᵢ² = 6.71875 = 215/32 exactly** over the 25-cell reduction. (In the normalisation fixed in §3 the dimensionless
couplings are cᵢ = μᵢ/N, so Σcᵢ² = Σμᵢ²/N²; the quantity entering m_σ² is ⟨μ²⟩ = Tr M²/N = 0.26875.)

## 3. The verdict, in the project's own normalisation

**A correction to my first pass.** I initially read the eigenvalues as the dimensionless couplings directly
(cᵢ = μᵢ) and concluded m_σ/m = 0.81, i.e. **no window at all**. That was wrong: it is not this project's
normalisation. Three independent checks fix the convention as the **uniform background Xᵢ = 1, hence ρ² = N = 25**,
with the quoted m² equal to the eigenvalue μ and therefore **cᵢ = μᵢ/N**:

1. The project's own one-loop coefficient is Tr(M²)/32π²**N²** — the explicit N² requires cᵢ = μᵢ/N.
2. The quoted m² = μ is consistent only if ρ² = N, i.e. a uniform background of unit components.
3. The project's Landau pole sits **eight orders of magnitude** above its Planck scale. With Λ_L ~ ρexp[O(1)m²/m_σ²],
   convention B gives m²/m_σ² = 38 → exp(~19) ≈ 10⁸ ✓, while cᵢ = μᵢ would give 1.52 → a factor of 2 ✗.

With Σμ² = 215/32, N = 25 and μ_min = 0.1291940014:

    <mu²> = Tr M²/N = 0.26875
    m_σ²/m_min² = <mu²>/(8π² μ_min) = 0.26875/10.200749 = **0.02634610**
    **m_σ / m_lightest = 0.16231** ,  Yukawa range = **6.16 ×** the matter Compton wavelength

**So a window does exist**, spanning about six times the Compton wavelength of the matter the force binds — modest, but
not absent. The suppression is **4.16× a bare loop factor** in m² (1/16π² = 0.006333), the enhancement coming from the
multiplicity-weighted ⟨μ²⟩/μ_min ≈ 2.08 and from 8π² against 16π². **This is approximately "suppressed below the others
by a single loop factor", which is what the article already says** — so this round *confirms* the article's existing
treatment rather than overturning it.

The lesson is the one the night keeps repeating: I asserted a decisive negative result from an assumed convention
instead of reading the project's own. The caveat I had flagged turned out to carry the entire conclusion.

## 4. The force is weak, as claimed

**[Theorem]** G_eff m² = λ/4π. In this normalisation λ = μ/N = 0.1727/25 = 0.0069, so **G_eff m² ≈ 5.5 × 10⁻⁴** — the
attraction between two quanta at their Compton wavelength is genuinely weak, not of the order of the contact
interaction. My first pass claimed the opposite, again on convention A; it is withdrawn.

**[Theorem]** What remains true, and is a real constraint, is that **the hierarchy m_σ ≪ m and perturbative control are
the same condition**, both Nλ/8π² ≪ 1. A larger multiplet pushes m_σ *up* toward m. The theory cannot be made to have
a parametrically light dilaton while staying weakly coupled; the factor of 6 above is as much as this spectrum allows.

## 5. What survives, item by item

| claim | status at one loop |
|---|---|
| exact m ∝ ρ | **fails** — holds only up to logarithms, d ln m/d ln ρ = 1 + γᵢ, γᵢ ~ O(Nλ/16π²) and **species-dependent** |
| universal coupling of σ to mass | survives *approximately*; equivalence-principle violation at O(Nλ/16π²), **composition-dependent** |
| G_eff = 1/(4π⟨ρ⟩²) | **survives** up to (1 + O(loop)), decay constant f = ⟨ρ⟩, and is now a *fixed* constant rather than a drifting one |
| 1/r range | **fails** |
| R = 6T | **fails** as an exact or covariant statement |
| ρ drifts (round431 §6) | **fails** — the drift stops; this is the one place the loop *helps* |

**The anomaly's effect on R = 6T is structural, not small:**

    R = 6T − 24B ln(ρ²/⟨ρ⟩²) = 6T − 3(m_σ²/⟨ρ⟩²) ln(ρ²/⟨ρ⟩²)

The new term depends on the conformal factor *relative to a preferred value*, so it is not a function of curvature and T
and **the equation is no longer a covariant relation in g alone**. It is massive Nordström: (□ − m_σ²)σ ∝ T. The
consistency check holds: PCDC gives m_σ²⟨ρ⟩² = 16|V_min| = 4|⟨T^μ_μ⟩|.

## 6. Triviality, and a premise that does not survive it

**[Standard]** β > 0 gives a Landau pole: no interacting continuum limit, so this is an effective theory below some
Λ < Λ_L, with **[Theorem]** Λ_L ~ ⟨ρ⟩exp[O(1)·16π²/(Nλ)] ~ ⟨ρ⟩exp[O(1)·m²/m_σ²]. The cutoff is exponentially far only
when the §4 hierarchy holds — and it does not. **With m_σ ≈ 0.81 m the pole sits near ρ itself and nothing is
controlled.**

This bounds the infrared predictions (the Yukawa force, m_σ and G are cutoff-insensitive) but it destroys two things
outright: any claim of a **fundamental or UV-complete** emergent gravity, and the premise **"no mass terms"** —
**[Standard]** with a physical cutoff, scalar masses of order λΛ²/16π² are generated unless tuned away. **Classical
scale invariance is a fine-tuning here, not a symmetry of the effective theory.**

## 7. Bottom line

**The classical and one-loop theories make incompatible claims at r ≳ 1/m_σ, and only the one-loop picture can be
asserted.** Computed from the real spectrum in the project's own normalisation, **m_σ/m_lightest = 0.162**: the force is
Yukawa with a range about six times the Compton wavelength of the matter it binds, and the coupling is weak
(G_eff m² ≈ 5.5 × 10⁻⁴). **A window exists but is narrow, and it is bounded by the theory's own structure** — widening
it means strengthening the coupling, since the hierarchy and perturbative control are one condition.

**This round therefore confirms the article's existing one-loop treatment rather than overturning it.** The negative
verdict on emergent gravity continues to rest on round429's grounds — no helicity-2 mode, γ_PPN = −1, Weinberg–Witten —
and not on the size of the lifting, which is as the article describes.

**A technical correction to how the flat direction has been stated:** σ is the *only* tree-level massless mode only if
the background has every Xᵢ ≠ 0 **and** ker M₀ is one-dimensional. Otherwise there are extra moduli. Zero modes of the
Hessian D M₀ D (D = diag(X)) include every component with Xᵢ = 0 and every v with Dv ∈ ker M₀.


---

## Corrections from the round435 audit

1. **A normalisation slip of mine.** I quoted G_eff m² = 5.5e−4 using μ = 0.1727457514 (multiplicity 16) while quoting
   m_σ/m using μ_min = 0.1291940014 (multiplicity 10). The same lightest state must serve both. Corrected:
   **G_eff m_l² = μ_min/(4πN) = 4.1124e−4.** The force is still weak; the figure moves by 25%.
2. **The exact identity**, worth recording because it ties the round's quantities together with no free input:

       (m_σ/m_l)² = (G_eff m_l²) · Σ(m_i/m_l)⁴ / 2π ,   equivalently  Σμ²/(8π²N μ_l)

   Verified: 4.1124e−4 × 402.5/2π = **0.026346** against 0.0263461 computed directly, and inverting it returns
   **Σμ² = 215/32 exactly**. Both of this round's numbers are self-consistent.
3. **The full model's ratio must be larger than the 25-cell figure.** Σ(m_i/m_l)⁴ = 402.5 is a sum over 25 modes; the
   625-component model has **624 massive modes each contributing ≥ 1**, so Σ ≥ 624 and

       **m_σ/m_lightest ≥ 0.202 in the full model**, against 0.162 here

   **Superseded by round436, which computed it.** That bound is wrong: it held G_eff m_l² fixed at its N = 25 value
   while scaling the mode count up, but G_eff m_l² = μ_l/(4πN) **falls as 1/N**, so the effects nearly cancel.
   Diagonalising the full 125-component Heisenberg operator gives Σμ² = **625/16 exactly** and
   **m_σ/m_lightest = 0.1750**, a Yukawa range of **5.71** Compton wavelengths — only 16% up from this round's 0.1623,
   not the 0.202 the bound claimed. This round's figure was a reduction, as it said, and the true value is only slightly
   larger.
4. **G_eff m_i² = μ_i/(4πN) is ρ-independent** — an algebraic number fixed by the algebra with no continuous freedom
   beyond the overall coupling. Round435 identifies this as one of only three model-specific results that survive.
