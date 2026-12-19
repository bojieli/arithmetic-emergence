# Round 440 — Two of the review's "easy" items, both deflationary

## 1. The full operator's symmetry group is at least 625, not 20

Round433 computed |Aut(M₀)| = 20 = D₅ × Z₂ ≅ D₁₀ and drew conclusions from it ("five sectors are really three classes";
"the complete additive charge group is Z₂ × Z₂, not Z₅"). **That computation was for the 25-cell operator.** For the
full 5⁴ = 625 operator the answer is different, and the review predicted why: **the hops are right multiplications, and
left multiplications commute with them by associativity.**

Built the 625 operator explicitly (symmetric, row sums exactly 0) and tested all 625 candidate permutations

    **L_(a,b,c,d) : (x,y,w,z) → (x+a, y+b, w+d, z+c+a·y)**

| | |
|---|---|
| candidates tested | 625 |
| **are automorphisms** | **625** |
| are not | **0** |

    **|Aut(M₀)| ≥ 625, containing Heis(Z₅) × Z₅ acting by left multiplication** — CONFIRMED

**So the selection rules are Heisenberg fusion rules**, not the coarse Z₂ × Z₂ that round433's 20-element group
suggested. Round433 is not wrong, but it describes a smaller operator and **its charge-group conclusion must not be
quoted for the full theory.**

**A control that corrected me.** I expected the right y-step to be an automorphism too ("it is a hop") and wrote that
expectation into the script. **It returned False, correctly.** Right multiplication by a generator is a *hop in* the
operator, not a symmetry *of* it: in a non-abelian group right multiplications do not commute with one another, so they
do not preserve M₀, while left multiplications commute with all of them. Being a hop is precisely what stops it being a
symmetry.

## 2. The "only at d = 3" property is just φ⁴ marginality

An earlier round recorded that a lump's internal structure is independent of the ambient field **only at d = 3**, which
read as a hint that the construction selects three dimensions. The review suspected it was dimensional analysis.
**It is.** For L = (∂X)²/2 − λX⁴ in d space dimensions (D = d+1 spacetime), [X] = (D−2)/2 and

    **[λ] = (d+1) − 4·(d−1)/2 = 3 − d**

| d | 1 | 2 | **3** | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| [λ] | +2 | +1 | **0** | −1 | −2 | −3 |

Zero exactly at d = 3, so **only there is X → a·X(a·x) a symmetry of the quartic action**, and only there can the
ambient amplitude be scaled out of a lump's internal structure. **This is the standard marginality of φ⁴ in 3+1
dimensions — true of every quartic scalar theory, with nothing specific to this construction.**

> **Net effect of this round: the project's one apparent hint that three dimensions are selected is withdrawn, and the
> symmetry group used to characterise its charge structure is replaced by one 31× larger.** Both corrections run
> against the construction's claims, and both were obtained in a few lines from the review's suggestions.

## 3. "No free parameters" means one point in a 313-dimensional space

The review flagged that sign-flip symmetry permits any Aut-invariant Σλ_ij X_i²X_j², and that RG will generate them —
so the parameter count is not zero. **Orbit counting puts a number on it.**

The 625 left multiplications act **regularly** on the 625 indices (verified: transitive, stabiliser of order 1). For a
regular action, orbits on ordered pairs correspond to group elements, and symmetrising λ_ij = λ_ji pairs g with g⁻¹;
since |G| = 5⁴ is odd, only the identity is self-inverse. Hence (625 − 1)/2 + 1 = 313, confirmed by direct computation:

| | |
|---|---|
| unordered index pairs | 195 625 |
| **Aut-orbits on them** | **313** |

    **313 independent symmetry-allowed couplings Σ λ_ij X_i² X_j² ; the model fixes one, λ = M₀/8**

**So "no free parameters" is a statement about a chosen point, not about the theory.** The symmetry that the
construction supplies — Heis(Z₅) × Z₅ by left multiplication, plus sign flips — leaves a 313-dimensional space of
quartic couplings invariant, and **nothing protects the particular point the model sits at.** One loop will move it:
the RG generates every invariant direction, so the mass ratios that look like parameter-free predictions are
predictions *conditional on* a choice that the symmetry does not force and the running does not preserve.

This does not make the spectrum wrong — given λ = M₀/8 the eigenvalues are exactly what round438 computed. It means the
right description is **"one calculable point in a 313-parameter family"**, and the honest claim is about *that point*,
not about the construction having no freedom.

> Combined with §§1–2: the symmetry group is 31× larger than recorded, the apparent d = 3 selection is generic φ⁴
> marginality, and the parameter count is 313 rather than 0. **Three recorded characterisations of the model, all
> corrected in the same direction within one round.**
