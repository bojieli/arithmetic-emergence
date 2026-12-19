# One-loop fate of the flat direction

Round425, 2026-12-15. Pure quantum field theory, derived by hand, no numerics. Conventions: mostly-plus metric,
t = ln μ, MS-bar. M₀ taken as a connected-graph Laplacian; where an explicit form helps, M₀ = κ(d·1 − A) for a simple
d-regular Cayley graph with adjacency A.

## Summary

The flat direction **is lifted at one loop**, with a fixed sign, and the amplitude acquires a trustworthy nonzero
minimum by the Gildener–Weinberg mechanism. Large N is not what makes it trustworthy. The radial mode becomes massive,
with **G·m_ρ² a pure number fixed by the couplings**, so the long-range force becomes a Yukawa force whose range is a
fixed multiple of the Planck length. The theory is not asymptotically free and is an effective theory only.

## Corrections to the premises

1. **The flat direction is not renormalisation-group invariant.** The symmetries (X_i → −X_i for each i, plus the
   group translations of the Cayley graph) allow every quartic ⟨X²MX²⟩/8 with M any translation-invariant symmetric
   matrix, and the one-loop counterterm has M·1 ≠ 0. So "M₀ annihilates constants" can hold at **one scale only**,
   called μ_GW here; the classical Lagrangian must be read as the theory with couplings defined at that scale.
2. **There are no Goldstone modes.** The symmetry broken by a ray is the discrete Z₂^N; V has no continuous internal
   symmetry. The 2^N vacua give **domain walls**, not Goldstone bosons. The only pseudo-Goldstone is the radial dilaton.
3. **Ray count.** With ρ ≥ 0 there are 2^N rays, or 2^(N−1) lines through the origin.
4. **"No mass term" is a renormalisation condition, not a symmetry consequence.** m²⟨X²⟩ is allowed by every exact
   symmetry; with a cutoff Λ it is generated as (Λ²/32π²)(c/2 + δ)⟨X²⟩, c the row sum and δ the diagonal entry of M. It
   is absent only in a mass-independent scheme or by tuning. **This is an assumption throughout** — and it is the
   hierarchy problem for this model.
5. **Sign.** With the mostly-plus signature implied by L and T = −ε + 3p, the identity reads □ρ = −T/ρ.

## (a) The one-loop effective potential

Hessian: ∂V/∂X_a = ½X_a(MX²)_a and ∂²V/∂X_a∂X_b = ½δ_ab(MX²)_a + X_a M_ab X_b. On a ray X = ρs/√N with s_a = ±1 and
M₀X² = 0, H = (ρ²/N)SM₀S with S = diag(s), orthogonally similar to (ρ²/N)M₀, confirming m_k² = λ_kρ²/N. The zero mode
is S·1 ∝ X itself, the radial mode; all rays are equivalent under Z₂^N.

Beta function, from μ dV/dμ = Tr[(V″)²]/32π², with D_M = diag(M) and ∘ the entrywise product:

    Tr(V″)² = ⟨X² [ M²/4 + (D_M M + M D_M)/2 + M∘M ] X²⟩
    dM/dt   = (1/4π²) [ M²/4 + (D_M M + M D_M)/2 + M∘M ]

Check: one component, M = λ/3, gives dλ/dt = 3λ²/16π², the standard result.

Translation invariance keeps 1 an eigenvector at every scale (M·1 = c·1, M_ii = δ) — the one place the group structure
matters. Along the ray V_tree = cρ⁴/(8N) and dc/dt = (1/4π²)[c²/4 + δc + q] with q = (M²)_ii = Tr M²/N; at c = 0,
**dc/dt = Tr M₀²/(4π²N) > 0**.

Renormalisation condition: MS-bar, m² = 0, c(μ_GW) = 0. This defines μ_GW and trades the dimensionless coupling for a
scale. Summing the N−1 massive modes:

    V_eff(ρ) = (ρ⁴/64π²N²) Σ_k λ_k² [ ln(λ_kρ²/Nμ_GW²) − 3/2 ]
             = B ρ⁴ [ ln(ρ²/μ_GW²) + ln(Λ̄/N) − 3/2 ],    B = Σ₂/(64π²N²), Σ₂ = Tr M₀²

with ln Λ̄ = Σλ_k² ln λ_k / Σ₂. **The coefficient of ρ⁴ ln ρ is 2B = Tr M₀²/(32π²N²)**; for a simple d-regular graph
Tr M₀² = κ²N d(d+1) exactly, so 2B = κ²d(d+1)/(32π²N). Consistency: −μ∂_μV_eff = 2Bρ⁴ equals ρ⁴(dc/dt)/(8N), so tree
plus one loop is μ-independent.

Massless modes: the radial mode has zero tree mass on the ray and contributes m⁴ln m² → 0 at this order; its induced
mass² is O(B) and enters V only at two loops. No Goldstone modes exist to treat.

Which spectral features matter: Σ₂ = Tr M₀² fixes B and depends on degree and normalisation only, **not on the Harper
structure**; Λ̄ fixes the O(1) ratio ρ₀/μ_GW; the gap λ₁ decides whether the dilaton is the lightest state. Nothing else
enters at one loop.

## (b) The flat direction does not survive

In general B = (1/64π²ρ⁴)[Σ_scalars m⁴ + 3Σ_vectors m⁴ − 4Σ_Dirac m⁴]; with scalars only, **B > 0** for any nonzero
positive semidefinite M₀. The sign depends only on boson/fermion content, not on the spectrum.

    V′ = 0  ⟹  ρ₀² = e N μ_GW² / Λ̄
    V_eff   = B ρ⁴ [ ln(ρ²/ρ₀²) − ½ ],    V_eff(ρ₀) = −Bρ₀⁴/2 < 0

V is negative for 0 < ρ < e^(1/4)ρ₀ and grows as ρ⁴ln ρ beyond. The amplitude runs neither to zero nor to infinity: it
sits at ρ₀. **Dimensional transmutation.**

**Why the minimum is trustworthy.** In the single-field case the tree term λφ⁴ must cancel against λ²φ⁴ln, forcing
λ ln ~ 1 and leaving perturbation theory. Here the tree term vanishes along the ray by choice of scale, so the minimum
balances one loop against one loop; the logarithm at the minimum is exactly 1, and the remaining logs ln(λ_k/Λ̄) are
bounded by ln(λ_max/λ₁). Two-loop corrections are suppressed by ε ~ κd/16π².

**Large N is not the reason, and there is no useful large-N limit.** N is the volume of the index space, not a flavour
number: each component couples to d neighbours, V_eff is extensive in N, and the loop parameter κd/16π² is
N-independent. Holding the masses fixed as N grows would need κ ∝ N, which drives the loop parameter up. The controlled
regime is κd/16π² ≪ 1 at any N. N enters only through the hierarchy ρ₀²/m_k² = N/λ_k.

## (c) Consequences: G, the radial mass, the range

- Vacuum amplitude ρ₀ = μ_GW√(eN/Λ̄); equivalently the weighted mean mass m̄² = Λ̄ρ₀²/N equals e·μ_GW².
- **G = 1/(4πρ₀²) = Λ̄/(4π e N μ_GW²)** — predicted, not inherited.
- Massive modes in Planck units: G m_k² = λ_k/(4πN); with N = 625 they sit only a factor √(4πN/λ_k) below the Planck
  mass.
- **Radial mass: m_ρ² = Σ₂ρ₀²/(8π²N²) = Σ_k m_k⁴/(8π²ρ₀²)**; for the regular graph m_ρ² = κ²d(d+1)ρ₀²/(8π²N).

Is it light? m_ρ²/m_k² = Σ₂/(8π²Nλ_k) = κ²d(d+1)/(8π²λ_k). Against the typical mode, m_ρ²/m̄² ~ κd/8π² — a loop factor,
as a pseudo-Goldstone of scale symmetry should have, and N-independent. Against the lightest mode, with
λ₁ = (5−√5)𝒩/16, m_ρ²/m₁² = 2(M₀²)_ii/(π²(5−√5)𝒩), which is O(κ) with no further suppression: **the dilaton is the
lightest state only if κ is small**, and fixing that needs the project's d and normalisation.

**Range.** ℓ = 1/m_ρ = 2√2πN/(√Σ₂ ρ₀), equivalently ℓ = m̄⁻¹√(8π²NΛ̄/Σ₂) — longer than the heavy modes' Compton
wavelength by only an inverse square-root loop factor. And

    **G m_ρ² = Σ₂/(32π³N²) = κ²d(d+1)/(32π³N)**,  a pure number
    ℓ = ℓ_Planck · √(32π³N / κ²d(d+1))

The force between masses is −Gm₁m₂e^(−r/ℓ)/r. **Unless κ is extraordinarily small, ℓ is a modest multiple of the
Planck length and the model's long-range gravity is short-range.** A macroscopic ℓ requires
κ ~ √(32π³N/d(d+1))·ℓ_Planck/ℓ.

## (d) The trace anomaly

With the improved tensor, Θ^μ_μ = X·∂_X V − 4V on shell, vanishing classically by Euler's theorem. At one loop:

    ∂_μD^μ = Θ^μ_μ = (1/8)⟨X²(dM/dt)X²⟩ = (1/32π²)⟨X²[M²/4 + (D_M M + M D_M)/2 + M∘M]X²⟩

On the ray Θ^μ_μ = ρV_eff′ − 4V_eff = 2Bρ⁴ = (dc/dt)ρ⁴/(8N); in the vacuum 2Bρ₀⁴ = −4V_eff(ρ₀), as it must be.
(Assumption: the effective action is truncated to V_eff, neglecting wave-function renormalisation, higher order here.)

**First identity.** Euler's relation becomes ρV′ = 4V + 2Bρ⁴, so

    □ρ = T/ρ + 4Bρ³ ln(ρ²/ρ₀²),   4B = (dc/dt)/(2N)
    linearised:  (□ − m_ρ²)δρ = T/ρ₀

The correction is proportional to the beta function and its linear part is the dilaton mass. The couplings μ_k also
run, so each species couples as (1 + γ_k)m_k/ρ₀ with γ_k = d ln μ_k/d ln ρ = O(ε).

**Second identity.** Classically, for a time-averaged bound configuration X = ρ₀n + δX: Euler gives
ρ₀n·∂V = 4V − δX·□δX; integrating, the scalar charge q = ∫⟨n·∂V⟩ obeys ρ₀q = ∫⟨4V + (∂δX)²⟩; the virial theorem
(∫⟨T^ii⟩ = 0) gives E = ∫⟨(∂δX)² + 4V⟩; hence **ρ₀q = E exactly** and δρ = −E/(4πρ₀r). With the anomaly, step one gains
the vacuum-subtracted anomalous trace, whose linear part is the mass term, leaving

    **ρ₀ q = E + ∫⟨ΔΘ^μ_μ⟩_nonlinear d³x**

**Gravitational charge no longer equals energy.** The fractional correction is O(β/coupling) ~ κd/16π², and it depends
on composition through the γ_k.

**Observable in principle?** Yes, twice over: the Yukawa cutoff at ℓ, and a composition-dependent charge-to-energy
ratio — an Eötvös-type violation — of relative size ε.

## (e) Sign of the coupling, and the Landau pole

The couplings do not stay positive at all scales, and the theory is not asymptotically free.

**c changes sign.** Since q = Σ_j M_ij² ≥ δ², dc/dt = (1/4π²)[(c/2 + δ)² + (q − δ²)] > 0, so c is positive above μ_GW,
zero at it, negative below. The negative sign below μ_GW is the transmutation instability, not a real unboundedness:
the running stops at the mass thresholds and V_eff is bounded below with its minimum at ρ₀.

**The self-coupling diverges.** dδ/dt = (1/4π²)[2δ² + q/4] ≥ 9δ²/16π², which blows up at finite t. With δ(μ_GW) = κd
this gives a rigorous one-loop upper bound

    **Λ_L ≤ μ_GW exp(16π²/9κd) = ρ₀√(Λ̄/eN) exp(16π²/9κd)**

The true pole is lower, since q > δ². The pole lies above the Planck scale √(4π)ρ₀ only if
exp(16π²/9κd) > √(4πeN/Λ̄), roughly κd ≲ 32π²/(9 ln(4πeN/Λ̄)) — necessary, not sufficient.

**Fundamental or effective?** As a continuum theory it is **trivial**: removing the cutoff forces the couplings to zero,
B → 0 and the transmutation disappears. It is consistent as an effective theory with a cutoff below Λ_L, and for weak
coupling that cutoff is exponentially far above ρ₀, so (a)–(d) stand. In that effective theory **the absence of a mass
term is a tuning that no symmetry protects**, since scale invariance is anomalous.

## Assumptions

One-loop accuracy with κd/16π² ≪ 1; a mass-independent scheme with m² = 0; M₀ connected and translation invariant,
with the explicit d and κ forms assuming a simple regular graph; V_eff used without derivative corrections in (d); the
Landau-pole bound is one-loop; the numerical value of m_ρ/m₁ needs the project's d and 𝒩.

## Sanity checks performed

The single-component limit of dM/dt reproduces 3λ²/16π². −μ∂_μV_eff matches the running of c. The vacuum trace
satisfies Θ = −4V(ρ₀). The anomaly's linear term reproduces m_ρ² = 8Bρ₀². Dilaton exchange reproduces G = 1/(4πρ₀²).
