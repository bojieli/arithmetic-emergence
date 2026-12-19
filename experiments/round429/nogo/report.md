# Round 429 — Can this model produce a graviton? A negative verdict

Classical and quantum field theory, derived by hand. No computation. Labels: **[T]** derived here or a theorem,
**[S]** standard result recalled, **[E]** expectation.

## Verdict

**The model gives scalar gravity only.** Every Weinberg–Witten hypothesis holds in the continuum limit, general
relativity's escape is unavailable because the model has no gauge redundancy, and a more elementary obstruction comes
*before* Weinberg–Witten.

## 1. The elementary obstruction, which is the one that matters [T]

**Linearised about any Poincaré-invariant vacuum, 625 scalars give 625 helicity-0 modes.** A scalar plane wave is
invariant under rotation about its wavevector, so **there is no helicity-2 linear mode to find.** Weinberg–Witten only
adds that quantum binding cannot produce a massless one.

This is simpler and more robust than the theorem, and it is the statement to put in front of a referee. The project had
been treating "can the source be conserved?" as the live question; the spectrum closes the matter before conservation
is reached.

## 2. Weinberg–Witten does apply [T/S]

Its hypotheses: a unitary Poincaré action on a positive-norm Hilbert space; a massless one-particle state of helicity
j; a local T^μν that is conserved, transforms as a true Lorentz tensor, and has ∫T^{0ν} = P^ν acting non-trivially;
and continuity of ⟨p′|T|p⟩ as p′ → p. The conclusion is j ≤ 1, by boosting to the back-to-back frame where rotation
about the axis gives e^{2ijθ} while T carries only |m| ≤ 2.

**Hypothesis 3 holds exactly here [T]:** the canonical T is local, symmetric, conserved and a genuine tensor, and with
**no gauge symmetry nothing can render it non-covariant.** That is precisely the hypothesis that fails in general
relativity [S], where matter T is only *covariantly* conserved, the total δS/δg vanishes identically, and the
pseudotensor is conserved but not a tensor because Lorentz transformations of physical graviton states need
compensating gauge transformations.

**That escape is unavailable [T]:** g = ρ²η is a gauge-invariant composite on a fixed, physical background. Writing the
theory as R = 6T with vanishing Weyl tensor does not help — the conformal structure is then an **absolute object, not a
gauge redundancy.**

**Framing correction [T]:** Weinberg–Witten is a quantum S-matrix theorem and this model is classical, so the operative
no-go is §1, not this one.

## 3. The sign, and a hope eliminated [T]

In general relativity the trace of the field equation is R = −8πG·T. **This model gives R = +6T.** Extending −√(−g)R/12
to general metrics is therefore Einstein–Hilbert with **G = −3/(4πρ₀²), negative.**

More decisively: **ρ is a healthy propagating scalar, whereas general relativity's conformal mode has the opposite
kinetic sign and does not propagate.** So **the model is not general relativity's conformal sector awaiting its tensor
partner** — a natural hope, now eliminated structurally rather than by failing to find the partner.

## 4. The escape routes, each closed [T/E]

- **Holography** — unavailable [E]: needs a strongly coupled large-N CFT, with the graviton in a different spacetime.
- **Non-covariant T** — unavailable [T]: needs diffeomorphism redundancy, i.e. the metric among the fundamental
  variables.
- **Approximate Lorentz invariance** — a logical loophole, not a usable one. The proof does fail without boosts [T].
  But: **if the infrared limit is a Lorentz-invariant local theory in which the lattice T flows to a covariant conserved
  tensor, Weinberg–Witten applies exactly to the infrared theory, whatever happens at the cutoff** [T] — and (ka)² is an
  irrelevant operator, so it decouples. The loophole opens only if Lorentz violation is **O(1) in the graviton sector
  itself** [E], meaning a preferred frame, a graviton speed unrelated to the matter light speed, and no protection of
  masslessness. Observationally: (ka)² is ~10⁻⁵⁰ or smaller at any observable wavelength, so it opens nothing, while an
  O(1) violation meets the GW170817 speed bound of ~10⁻¹⁵ [S].
- **Massive spin-2 composite** — permitted by Weinberg–Witten, but a short-range Yukawa force, and a positive
  semi-definite quartic is repulsive, so binding is unlikely [E].
- **Spontaneous Lorentz violation** — an anisotropic gradient condensate locking internal to spatial rotations could
  give helicity-2 Goldstones [S/E], but that is a different ground state with O(1) Lorentz violation and no reason for
  universal coupling.

Related [S]: known lattice models with gapless helicity-2 modes obtain them from **emergent gauge constraints**, and
only at linearised level; Marolf's argument that a local lattice Hamiltonian cannot yield more than linearised gravity
points the same way. **This model has no constraints.**

## 5. The (ka)²/6 asymmetry is physical, and that is fine [T]

It is **not removable**: Belinfante improvement removes antisymmetry of *spin* origin and there is none here, while an
improvement term changes ∫(T^{i0} − T^{0i})d³x only by a total time derivative — and for a packet that integral is the
constant −P(ka)²/6, which is no such derivative.

**Its meaning: ∫(T^{i0} − T^{0i}) = dK^i/dt, the non-conservation of the boost charge.** **[CORRECTED by round430: the *order* quoted here is wrong.** This was derived from the operator as written in the methods file, (2−V−V*)/25, whose symbol is k²(1−(ka)²/12). The code implements the **fourth-order** stencil (16, −1)/300, whose symbol is k²(1−(ka)⁴/90) to seven digits. The asymmetry is therefore **O((ka)⁴)**, not O((ka)²). Its existence and irremovability stand; its size does not.] The relation
P = E·v_centre-of-energy fails by (ka)²/6.

My worry that this signalled a wrong continuum limit was unfounded [T]: a scalar's canonical T is symmetric only if the
theory is Lorentz invariant, and the lattice is not; the asymmetry vanishes as (ka)² like any dimension-6 artefact.
There is also a spatial antisymmetry for off-axis waves, T^{ij} − T^{ji} ∝ k_i k_j a²(k_j² − k_i²)/6 [T].

## 6. Round418's result is worth less than the project took it for [S]

**Light bending 4A/b, universal fall and correct redshift follow from minimal coupling for any Lorentz-invariant
matter.** Round418 therefore **tests the discretisation, not the model's capacity to generate a tensor.** That is a
substantial deflation of what was recorded as the round's headline, and it should be carried forward as such.

## 7. The flat direction versus the finite range: not a contradiction, but the framing is wrong

The review flagged an inconsistency: if V(X₀) = 0 at X₀ ≠ 0 then the ρ direction is exactly flat, on the lattice too, so
the dilaton is massless and **the range is infinite** — contradicting the 972 Planck lengths.

**Resolved: the two live at different orders.** Round424 is tree level, where H·X₀ = 0 makes the radial fluctuation
*exactly* massless (confirmed numerically in round421: the uniform shift gives 0.000e+00 energy and force). Round426's
m_ρ is the **one-loop** mass, G·m_ρ² = κ²d(d+1)/(32π³N), the 1/(32π³) being a loop factor; round426 §(d) states the
suppression explicitly as "a single loop factor of about 1/16". This is ordinary Coleman–Weinberg lifting of a
classically flat direction — the Gildener–Weinberg story round425 derived.

**But the observational point stands and is sharper than the one raised.** The two orders carry *different verdicts*:

- **Tree level:** massless dilaton, infinite range, Nordström, γ_PPN = −1 → **refuted by Cassini.**
- **One loop:** range 972 Planck lengths → **there is no macroscopic force at all**, so the Cassini argument is moot.

The project has asserted both as headlines. They cannot both be the verdict: **if the range is really 10³ Planck
lengths, the model does not give wrong gravity, it gives no gravity** — a contact interaction. That is a considerably
stronger negative than "wrong γ", and the article must pick one and say which order it is speaking at.

## 8. What the model can still support [T/S]

- **An exact, parameter-free flat-space realisation of Einstein–Fokker scalar gravity with universal coupling.**
- **A lattice matter sector that couples consistently to an external metric up to O((ka)²).**

A tensor would have to be **added as a fundamental variable**, its dynamics then induced by matter loops (Sakharov)
[S] — a different model, which would still have to confront the negative sign of §3.

## Referee-proof statement

> The model is a local theory of Lorentz scalars with no gauge redundancy and a conserved, covariant, gauge-invariant
> stress tensor. Its linear spectrum is purely helicity-0. Its only long-range channel is the dilaton coupled to the
> trace of T (Nordström, γ = −1). A massless helicity-2 composite is excluded by Weinberg–Witten in the continuum
> limit, and lattice Lorentz violation enters only at O((ka)²). Its covariant completion has negative G.

## Still needed

The background state and where the range comes from; the symmetry group of M₀; whether time is discretised.
