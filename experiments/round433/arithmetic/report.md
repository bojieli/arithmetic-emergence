# Round 433 — Is "arithmetic becomes physics" substantive or circular?

The article's TL;DR claims the model "turns arithmetic into physics in a precise sense: addition is a charge conserved
modulo five." Round428 had already found that Γ is discrete and carries no Noether current, which makes the charge a
selection rule. This round asks the harder question: is the claim substantive at all?

**Verdict: as an emergence claim it is circular.** The Z₅ charge is the **Pontryagin-dual label of a Z₅ translation
symmetry put in by hand** when M₀ was made translation-invariant. Equivalently: it is **crystal momentum on a five-site
ring, and X̂₁³X̂₂ is an umklapp process** — exactly as in a periodic FPU chain with N = 5. A real but small residue
survives; the emergence language does not.

*Assumptions used (all hold for this project): the counter is a direct factor, G = H₅ × Z₅; M₀ commutes with left
translations (round428); the kinetic term is diagonal in the index.*

## 1. Where the charge actually comes from

**[Theorem]** Let U be the counter shift c → c+1, U⁵ = 1, commuting with the dynamics. The Fourier modes
X̂_k = Σ_c ω^{−kc}X_c (ω = e^{2πi/5}) satisfy **U X̂_k = ω^k X̂_k**, with X̂_{−k} = X̂_k* by reality.
**[Theorem]** Any invariant monomial then obeys **Σkᵢ ≡ 0 mod 5** — the selection rule follows from invariance *alone*.
For the quartic this is a+b+c+d ≡ 0, and **X̂₁³X̂₂ passes because 1+1+1+2 = 5**.
**[Standard]** Charges add because **characters multiply**: ω^aω^b = ω^{a+b}. The additivity is the group law of Ẑ₅
under tensor product.

**So "addition is conserved" is loose wording for "a Ẑ₅-valued label, additive under composition, is conserved" — and
this is true of every abelian symmetry.** Electric charge does the same for (Z,+).

**[Theorem]** The indexing alone would *not* give the charge: a generic M₀ on a Z₅-labelled set has no Z₅ symmetry at
all. The real input is **"the couplings are translation-invariant"** — an assumption about the Lagrangian. That is where
the arithmetic enters, and it is an assumption, not a result.

## 2. The residue that does survive

**The symmetry is exactly Z₅ and not U(1) — but one vertex does not establish it.** *(Corrected by the round435
audit; as first written this section overstated.)* **[Theorem] X̂₁³X̂₂ alone is consistent with a U(1)**, namely the one
assigning charges **(q₁, q₂) = (1, −3)**: the vertex needs 3q₁ + q₂ = 0, which that assignment satisfies *exactly*. So
the single process is **not** a witness that the symmetry is finite.

Pinning Z₅ takes a **second** vertex. For instance X̂₀X̂₁²X̂₃ requires q₀ + 2q₁ + q₃ = 0, and with reality
(q₋ₖ = −qₖ, so q₃ = −q₂ = 3q₁) this forces **5q₁ = 0**. The honest claim is therefore about the *family* of allowed
vertices, not any one of them.

> **Round437 has now checked it: this V does contain both.** M̂(k) ≠ 0 for every k = 0…4, so the interaction contains
> the *entire* set of mod-5-neutral quartics, and an exhaustive search finds **no U(1) assignment consistent with all of
> them**. **The symmetry is exactly Z₅ — the residue claimed here stands, though not for the reason first given.**

**[Theorem] Conservation does not compute sums.** Scattering charges a and b gives a final state of total charge a+b
spread over arbitrarily many quanta. **No object labelled a+b is produced** unless a unique fusion channel happens to
be kinematically available. The model conserves a label; it does not perform addition.

## 3. What would make it emergence — six criteria, none met

| criterion | met? |
|---|---|
| charge group not the dual of a microscopic symmetry (accidental/IR symmetry) | **no** |
| charge topological, computed from the vacuum manifold | **no** — and the vacuum structure is **Z₂, not Z₅**: V depends only on X_g², so each flip X_g → −X_g is a symmetry, giving **625 independent parities** and 2^625 sign patterns |
| modulus computed rather than inserted | **no** — 5 is inserted |
| law survives generic perturbations ignoring the indexing | **no** — any non-invariant change to M₀ kills it |
| grading group not isomorphic to the index group | formally yes, **trivially** (the additive charges are characters of the abelianisation Z₅³, order 125, against a non-abelian index group of order 625 — that is the algebra of G^ab, not dynamics) |
| **symmetry discovered rather than stated** | **OPEN — and this is the one route to a real theorem** |

**The open route, stated precisely:** Aut(M₀) may be strictly larger than Γ (group automorphisms preserving the step
set, inversion-type maps). A statement of the form *"the full symmetry group of L is exactly S, therefore the complete
additive charge group is S^ab"* **would be non-trivial and model-specific. The project has not claimed it.**
(Round428 found three extra exact symmetries — xy-inversion, x-reflection with c → −c, and the sign flip X → −X on any
5-step sublattice — so Aut(M₀) ⊋ Γ is already known to be true; what is missing is the *complete* determination.)

## 4. The Heisenberg structure is inert for this charge — and busy everywhere else

**[Theorem] For the counter charge it does nothing.** The counter is a direct factor, so its characters are unchanged
if H₅ is replaced by the abelian (Z₅)³.

**[Standard] Elsewhere it is essential.** H₅ has 25 one-dimensional characters and 4 irreps ρ_c of dimension 5, labelled
by central character c ≠ 0 (25 + 4·25 = 125). In a sector with c ≠ 0, **T_xT_y = ω^c T_yT_x**, so x- and y-charges
**cannot both be defined**, and levels come in forced multiplets of dimension 5. Fusion is **not group-like**:
ρ_c ⊗ ρ_{c'} = 5ρ_{c+c'} for c+c' ≠ 0, while ρ_c ⊗ ρ_{−c} is the sum of all 25 characters. **Only the central charge
adds mod 5.**

**[Theorem] Non-commutativity *reduces* the additive charges**: (Z₅)³ would give Z₅³ of additive charges with
generically non-degenerate levels; H₅ gives only Z₅² of invertible charges plus the central Z₅ grading.

**[Theorem, conditional on M₀·1 = 0] The mass spectrum sees it.** Expanding about X_g = v gives mass matrix v²M₀; by
Schur this is scalar on characters and a 5×5 block, repeated five times, on each ρ_c — and for steps x^±1, y^±1 those
blocks are **Harper operators at flux c/5**.

> **Independent confirmation of round432.** That is precisely the operator round432 extracted from the code,
> `Mr(r) = [diag(4 − 2cos(2πr x/5)) − U − Uᵀ]/8` — a Harper operator at flux r/5 — derived there from the
> implementation and here from representation theory. Two routes, same operator.

**[Theorem] The cocycle encodes multiplication, not addition.** T_x^a T_y^b = ω^{cab}T_y^bT_x^a, so the product **ab mod
5** appears as a commutator phase. **If "arithmetic" is to mean anything beyond addition, this is the only place it
lives** — and it is the standard finite Weyl relation.

## 5. Five is not special

**[Standard]** The construction works over any Z_n: for prime p, p² characters and p−1 irreps of dimension p; for
composite n, intermediate dimensions n/gcd(c,n), with the selection rule intact. **[Theorem]** The specific vertex
X̂₁³X̂₂ pins 5 — but **every n has quartic umklapp vertices** (X̂₁⁴ for n = 4, X̂₁³X̂₀ for n = 3), so this is one instance
of a general pattern. Mild genuine distinctions: 5 is the smallest n admitting **no** quartic vertex built from charge-1
quanta and neutrals alone, and the smallest prime with **two inequivalent charged species** (X̂₁, X̂₂) under k ↔ −k.
**[Expectation] Nothing the project has stated forces 5** — no dimension count, spectral condition, or flat-direction
condition selects it; the scaling flat direction exists for every n. **If such a condition exists, exhibiting it is the
thing to do.**

## 6. Selection rule versus conservation law — and the classical theory has neither

**[Standard]** Quantum mechanically this *is* a genuine exact conservation law: [U,H] = 0 gives five conserved
projectors and a block-diagonal H, non-perturbatively. **What is missing without a current:** no charge density or local
continuity equation, no Gauss law, no chemical potential (only twisted traces Tr U^k e^{−βH}), no Goldstone mode on
breaking, no coupling to a continuous background gauge field.

**[Theorem] Stability is limited.** Five charge-1 quanta can annihilate to neutrals. **Only the lightest state in each
non-zero sector is stable**, and only if it lies below every multi-particle threshold of the same charge.

**[Standard] It is not superselection.** X̂₁ is a physical charged *local* operator, so coherent superpositions across
sectors are preparable. Superselection would require restricting to Γ-invariant observables — i.e. gauging.

**[Theorem] Classically there is no conserved Z₅-valued quantity at all** — a continuous function from a connected
phase space to a discrete set is constant. **The classical content is equivariance**: the equation for mode k is sourced
only by monomials of charge k. **This matters because the project's simulations are classical.**

**[Theorem] The only proper invariant charge subspace is charge 0.** A charge-1 excitation sources charge 3 via X̂₁³,
and from there every charge.

## 7. The strongest honest version, and what must go

> *"The model has an exact Z₅ translation symmetry acting on the counter. Quantum mechanically its Hilbert space splits
> into five sectors, labelled by the characters of Z₅, that the dynamics never mixes; labels of composite excitations
> add modulo 5. Quanta number is not conserved, and vertices such as X̂₁³X̂₂ show the symmetry is exactly Z₅ and not
> U(1). The Heisenberg factor is irrelevant to this charge, but it forces five-fold degenerate multiplets and
> non-group-like fusion in sectors of non-zero central charge."*

**To be dropped:**
- **"Turns arithmetic into physics."** The arithmetic is *input* (translation invariance), read back through Pontryagin
  duality.
- **"Addition is conserved."** A *label* is conserved; addition is how labels compose.
- **All emergence language.** No dynamical criterion in §3 is met.
- **Any suggestion that 5, or the Heisenberg group, is explained by or needed for the counter charge.**

## 8. Consequence

This is the most serious challenge of the whole programme to the article's headline framing, and unlike the gravity
verdict it concerns the *first half* of the research question rather than the second. The claim survives in a precise,
checkable, and much narrower form. **The one way to recover something genuinely non-trivial is §3's open route:
determine Aut(M₀) completely** and show the full additive charge group is its abelianisation. Round428's three extra
symmetries show the group is already strictly larger than Γ, so the question is well-posed and unanswered.

---

## Addendum: the open route, followed — Aut(M₀) computed

§3 named one way to make the claim non-trivial: *determine Aut(M₀) completely and show the additive charge group is its
abelianisation.* That is now done for the reduced (x,z) operator — the 25-index version with y suppressed.

### M₀ made explicit

Reconstructed as M₀ = Wᵀ diag(μ) W from the project's own mode basis: 25×25, symmetric, **rank 24, nullity 1** (the one
flat direction), **row sums zero** (so M₀ annihilates constants, confirming the condition §4 assumed), and only **four
distinct entries: −1/8, 0, 1/4, 1/2**. Its structure is exactly the twisted Laplacian:

- **hop in x always** — (dx = ±1, dz = 0) with weight −1/8, from every site;
- **hop in z by ±x** — so x = 1,4 couple at dz = ±1, and x = 2,3 at dz = ±2;
- hence the diagonal is **2/8 = 0.25 at x = 0** (no z-hop) and **4/8 = 0.5 for x ≠ 0** (two z-hops).

### The automorphism group

Brute-force search over all 25! candidate permutations, pruned by row signature, gives

    **|Aut(M₀)| = 20 exactly**, and Aut(M₀) = { (x,z) → (±x, ±z + c) } , c ∈ Z₅

with the two signs independent. The constraint that fixes it: preserving the **x-hop** requires the x-multiplier
a ≡ ±1 (since {±a} must equal {±1}), and preserving the **z-hop** then requires the z-multiplier b ≡ ±a. Element orders
are **{1:1, 2:11, 5:4, 10:4}**, identifying

    **Aut(M₀) ≅ D₅ × Z₂ ≅ D₁₀** (order 20; the isomorphism D_n × Z₂ ≅ D_{2n} holds because 5 is odd)

*(I first predicted the family {(x,z) → (ax, az+c)}, also of order 20. It is wrong: it and Aut overlap in only 10
elements, because it ignores the x-hop constraint a ≡ ±1. The computation corrected it.)*

### What it says about the charge

**[Theorem] The abelianisation is Z₂ × Z₂, not Z₅.** Since (D₅)^ab = Z₂, we get (D₅ × Z₂)^ab = **Z₂ × Z₂**, order 4.
The Z₅ of counter translations lies in the **commutator subgroup** — conjugating z → z+c by the reflection z → −z gives
z → z−c, inverting it.

**So following §3's open route does not vindicate the Z₅ claim; it refines and complicates it.** The honest consequences:

1. **The Z₅ label remains a perfectly good conserved quantum number for Γ** — the dynamics does commute with counter
   translation, and the five sectors are decoupled. Nothing here overturns §6.
2. **But Aut(M₀) ⊋ Γ, and the extra reflection makes charges k and −k symmetry-equivalent.** The five sectors are
   therefore only **three inequivalent classes: {0}, {±1}, {±2}.** This is the reality pairing X̂_{−k} = X̂_k* — derived
   here as a consequence of the symmetry group rather than assumed from reality.
3. **The "complete additive charge group" by §3's own criterion is Z₂ × Z₂**, which is *not* the group the arithmetic
   claim advertises. The route that could have made the claim non-trivial instead yields a different, smaller answer.
4. Round428's three extra symmetries are consistent with this: the x-reflection with c → −c is the element (x,z) →
   (−x,−z), and the x-sign and z-sign generators are exactly the Z₂ × Z₂ found here.

### Scope, stated plainly

**This is the 25-index (x,z) reduction, with y suppressed.** The full 625-index operator carries the y direction and the
Heisenberg cocycle, where the non-commutativity of §4 is active; **Aut may well be larger there, and this computation
does not determine it.** Extending it to 625 is the obvious next step and is pure linear algebra — the same pruned
search, with the cocycle included. What is settled is the method and the reduced case.

### Verification of the group structure

The addendum rests on my own backtracking search, so each step was re-checked by an independent route:

| check | result |
|---|---|
| the 20 maps are closed under composition | **yes** |
| all 20 satisfy PᵀM₀P = M₀ as permutation matrices | **20 of 20** |
| commutator subgroup order | **exactly 5** |
| commutator subgroup **equals the counter Z₅** {z → z+c} | **yes** — the claim the conclusion rests on |
| abelianisation order | **20/5 = 4** |
| element orders in the quotient | **{1, 2}**, so **Z₂ × Z₂**, not Z₄ |

So the Z₅ of counter translations is not merely *contained in* the commutator subgroup — it *is* the commutator
subgroup, and the additive charge group of the full symmetry is elementary abelian of order 4.
