# Round 428 — Is lattice momentum conserved, and does it matter?

Pure algebra and classical field theory, derived by hand from the product law. No computation.

The question: round418 established that an **inserted** helicity-2 field couples to the lattice exactly as general
relativity requires (coupling 2, light bending 4A/b, both species falling, clocks redshifting). It named the obstacle to
*generating* one as: lattice momentum is not conserved, so a non-conserved source cannot consistently source a
helicity-2 field, the linearised Bianchi identity failing. Its position was that **the size of the violation, not its
existence, decides**. This round examines that premise.

The conjecture put to the review: the twist step (x,y,z) → (x, y+1, z+x) is exactly **right multiplication by (0,1,0)**
in the Heisenberg group over Z₅, so left multiplications commute with the Hamiltonian and the system should carry an
exact symmetry group of order 125 — meaning the recorded obstacle may concern the wrong operator.

## 1. The symmetry is exact, and G does not spoil it (theorem)

On the extended group Γ = {(x,y,w;c)}, every hop is a right multiplication, and **the fifth steps are central**, because
5x ≡ 5y ≡ 0 in the counter. Hence V = U⁵ and f(V) are central, and **M and G both commute with every left
multiplication**; the pointwise F commutes with any site permutation. **All of left-Γ is an exact symmetry of H.**

This was the suspected failure point and it does not fail: **G is built only from central elements**, so it is invariant
under left *and* right multiplications, plain shifts included. On the finite cell G is identically zero.

The exact symmetries are the plain y-shift, the plain w-shift, the counter shift, and the **twisted x-shift**
(x+1, y, c+y). The **plain x-shift is not** a symmetry: it turns the north hop into the north hop times a counter shift.
The plain x-shift by **five** is exact. Also exact, and not previously recorded: xy-inversion, x-reflection combined
with c → −c, and a sign flip X → −X on any whole 5-step sublattice (M sees only X², and G never leaves a sublattice).

*Convention warning:* round419 puts the twist on the x step, so left and right swap there. The invariant statement is
that **the plain shift along the axis whose hop carries the twist is exact, and the plain shift along the axis the twist
reads from is not.** Round419 already identified the commuting copy as the magnetic translation group.

## 2. But there are no Noether charges from it (theorem)

**Γ is discrete.** Noether's theorem needs a one-parameter group, so a discrete symmetry yields no conserved phase-space
function. **Energy is the only Noether charge of the nonlinear lattice H.** What the discrete symmetry does give:
invariant submanifolds (fixed-point sets of subgroups, e.g. the counter-uniform sector); charges of the **linearised**
system only (J_A = PᵀAQ is exactly conserved when F is replaced by Q, but with the true F, dJ_A/dt is cubic plus quartic
with no small parameter beyond amplitude and smoothness); and, in a quantised version, conserved **unitaries** rather
than additive charges.

**So the conjecture's algebra is right and its conclusion is wrong.** The symmetry is exact; the charges do not exist.

## 3. The non-abelian structure is not a new obstruction (theorem)

Λ = 5ℤ × 5ℤ × ℤ is central in Γ, and **Γ/Λ = Heis(ℤ₅) × ℤ₅ has order 625 — exactly the multiplet index.** So Γ embeds
in (continuum translations) × (finite internal group): a twisted one-step shift is a translation by **one fifth of a
cell** composed with an internal symmetry. The non-abelian part is finite and internal, carries **no current**, and
commutes with translations. **The Bianchi identity only ever sees four commuting translation currents.**

## 4. The naive-versus-twisted difference is order one — and that is the framing error

Exactly: plain x-shift = twisted x-shift composed with the relabelling c → c − y. In the **neutral sector the difference
is exactly zero**. In charge sector r the commutator with M is the north-hop term times (1 − ω^r), of size
**2 sin(πr/5) = 1.18** for r = ±1 and 1.90 for r = ±2 — **order one, not suppressed by lattice spacing**, and suppressed
only as 2πr/n for counter period n ≫ r, which 5 is not. On 5-step shifts it is exactly zero in every sector.

**This is the framing confusion.** Adjacent sites are *different components of the multiplet*, so "shift x by one" is an
internal map, not a small translation. **A one-site lattice momentum is the wrong operator in any charged sector** — the
conjecture's suspicion was correct, for a reason it had not identified.

## 5. The real obstruction is umklapp, and it is a lattice artefact

**Continuum (theorem, given the stated Lagrangian):** no explicit position dependence, so the canonical T_μν is
**exactly conserved and symmetric**, and the source side of the linearised Bianchi identity holds.

**Lattice (exact identity, by Poisson summation):** with each of the 625 components carrying a band-limited envelope on
its own sublattice of spacing a = 5 sites,

    dP_env/dt = −(1/a³) Σ_α Σ_{G≠0} iG e^{iG·o_α} û_α(G)

with G over reciprocal vectors of magnitude a multiple of 2π/a. **Corollary: P_env is exactly conserved while
4·k_max < 2π/a**, the 4 because the potential is degree 4. **The violation is pure umklapp** — exponentially small in
R/a for analytic packets of width R (a Peierls–Nabarro barrier), power-law for finite smoothness, with the power set by
the profile rather than by the model.

A separate effect, power-law but **conserving**: the fifth-step term gives ω² = p²(1 − (5p)²/12), so energy flux and
momentum density differ by (ka)²/6 for a neutral long wave. **This breaks the symmetry of T, not its conservation.**

*Unresolved:* the h⁴ residual in round422 uses a spectral momentum on a different code line, and nothing here predicts
the exponent 4; whether that residual *is* the recorded obstacle could not be determined.

## 6. Two corrections to the project's framing, and they matter more than the answer

1. **"The size of the violation decides whether an emergent tensor is possible" conflates two questions.** A small
   violation makes *coupling* to a tensor consistent. **It does not produce one.** The linearised continuum theory here
   has only scalar modes — trivially, since the multiplet is scalar. Round418's result is about the coupling and says
   nothing about generation; this round does not change that.
2. **Exact conservation may close the door rather than open it.** With exact Lorentz invariance and a covariant
   conserved T, **Weinberg–Witten forbids a composite massless helicity-2 state.** That is a quantum theorem; its
   classical analogue here is the review's expectation, not a derivation. **So the project may have been seeking
   precisely the condition that would forbid the outcome it wants.**

## 7. What the obstruction must be smaller than

- The established results are **untouched**: with an external, non-dynamical helicity-2 field there is no Bianchi
  constraint at all.
- With a **dynamical** tensor, matter-only T is not conserved even in general relativity — its divergence equals the
  gravitational force density. So the criterion is **umklapp force density ≪ ρ|∇Φ|**; integrated, the umklapp impulse
  must be far below p·4A/b.
- The Lorentz asymmetry **(ka)²/6 must sit below the precision at which the coupling 2 is claimed.**
- **Not derivable:** whether bound packets stay band-limited under the nonlinear flow, so that û(G) stays small over a
  run. That is a dynamical question.

## Status

The conjecture was **half right**: the left-multiplication symmetry is exact, G included, and the one-site lattice
momentum is indeed the wrong operator. But discreteness means no Noether charges follow, the non-abelian structure
poses no new obstruction, and the real violation is umklapp — **a lattice artefact, absent in the continuum, exactly
zero below a band-limit threshold.** The obstruction to *coupling* is therefore benign. The obstruction to
**generation** is untouched and was never about conservation at all.
