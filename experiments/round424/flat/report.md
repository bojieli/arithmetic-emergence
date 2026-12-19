# The uniform amplitude under a source: derivation

Round424, 2026-12-15. Pure field theory, derived by hand from the Lagrangian, no numerics. Each of the two central
identities was derived twice, in Cartesian and in polar field variables, and the two agree.

## Verdicts

- **Equation of motion.** Exactly □ρ = 𝒯_m/ρ, where 𝒯_m = ε − 3p is the trace of everything except ρ itself. The
  source acts on the uniform mode as a **tadpole**, because every mass in the model is proportional to ρ: the non-flat
  modes have m_k = μ_k ρ with μ_k² = λ_k/N for the eigenvalues λ_k of M₀, so their energy depends on ρ and that
  dependence is the force. The flat direction supplies no restoring force, the Hessian annihilating δX ∝ X.
  Equivalently, the improved tensor Θ_μν = T_μν − (1/6)(∂_μ∂_ν − η_μν□)ρ² is exactly traceless on shell.
  The Newtonian limit ∇²δρ = 𝒯/ρ₀ gives δρ = −M/(4πρ₀r) and Φ = −GM/r with **G = 1/(4πρ₀²) confirmed**.
- **The collapse law, corrected.** For cold matter the deceleration is constant and the t² law is right, but the
  constant is 𝒯̄/ρ₀, **not ρ₀²**. The collapse time is ρ₀√(2Ω/M) = **1/√(2πGε̄)**, the free-fall time; this is the
  Nordström dust universe in conformal time with ρ as the scale factor. The claimed √(2/ρ₀) holds only if the mean
  trace density equals ρ₀³ in units of a hidden length; dimensionally ρ̈ has mass dimension 3 and ρ₀² has dimension 2,
  so the claim is really ρ̈ = −ρ₀²/ℓ. **At fixed source the dependence on ρ₀ is +1/2 or +1, not −1/2.**
- **Isolated matter does not roll the background at all.** Linearising for a source switched on at t = 0 gives
  δρ = −Mθ(t−r)/(4πρ₀r). Averaged over a ball of radius R > t this does obey the same t² law, but that is the Coulomb
  field filling the light cone, not a collapse: locally ρ never falls below ρ₀ − M/(4πρ₀r), and after t = R the flux
  term cancels the source exactly by Gauss's law and the average stops moving. **A genuine roll needs a nonzero k = 0
  component of the source: a periodic box, or matter filling space.**
- **No scale-invariant term can stabilise ρ ≠ 0 — a theorem.** For any C² function W homogeneous of degree four,
  X·∇W = 4W and hence H·X = 3∇W. At a critical point X₀ ≠ 0: W(X₀) = 0; the whole ray λX₀ is critical with W = 0; and
  H·X₀ = 0, so the radial fluctuation is exactly massless. An isolated minimum would need W″ > 0, contradicting the
  third. On a ray W = ρ⁴w(n₀), giving only three cases: flat (w = 0), sole vacuum at ρ = 0 (w > 0), or unbounded below
  (w < 0). Scale-invariant derivative terms vanish on uniform static configurations, so the uniform-mode potential is
  always such a W.
- **"The same fact twice" is confirmed, in a precise sense.** The restoring force on the zero mode is U″(ρ₀), which is
  the mediator's mass squared. The static response obeys −(k² + m²)δρ_k = 𝒯_k/ρ₀, and at k = 0 this is solvable for
  nonzero source if and only if m ≠ 0. Scale invariance forces m = 0 and makes the tadpole the trace, which is
  non-negative for all matter whose mass comes from ρ and therefore cannot be neutralised. In the WKB regime
  U(ρ) = Σ_k J_k √(k² + μ_k²ρ²)/Ω is strictly increasing in |ρ| with its only minimum at zero; adding λρ⁴ with λ < 0
  gives a balance point at ρ³ = μn̄/4|λ| but with U″ < 0 — the Einstein-static analogue, unstable.
- **G does not run observably.** A quantum's field is δρ = −μ/(4πr), independent of ρ, so the pair potential is
  −μ₁μ₂/(4πr) and **Gm₁m₂ = μ₁μ₂/4π is fixed**. G_flat = 1/(4πρ²) grows only because flat-frame masses m = μρ shrink.
  Under a slow roll, which is locally a dilatation, lumps keep their dimensionless structure: flat-frame sizes grow as
  1/ρ, binding energies fall as ρ, proper sizes ρr stay constant. **Nothing unbinds from the coupling**; bound systems
  are crowded together as their flat-frame sizes approach their separations. Proper time to ρ = 0 is τ* = (2/3)t*,
  finite, with physical density μn̄/ρ³ diverging: a crunch on the free-fall timescale.

## The no-go, with hypotheses explicit

H1 exact dilatation invariance, broken only spontaneously by ρ₀. H2 ρ is a dynamical scalar with a physical zero mode.
H3 matter with mean trace ⟨𝒯_m/ρ⟩ ≠ 0 over the region, which holds for any massive excitations in the WKB regime where
𝒯_m = Σ m_k²⟨δ_k²⟩ > 0. H4 zero net flux of ∇ρ through the boundary: a torus, or homogeneous filling.

Under H1–H4 no time-independent state with ρ₀ ≠ 0 exists, since ρ̄̈ = −⟨𝒯_m/ρ⟩ < 0.

**"No stable vacuum in the presence of matter" is too strong a statement of this.** What must fail to have both a
massless mediator and a stable vacuum: H4 — isolated matter in infinite space has both, provided GM/R ≲ 1 so ρ stays
positive inside; H3 — traceless conformal matter exerts no force, but also does not gravitate; H2 — gauging the scale
symmetry removes the scalar, and a tensor mediator makes the zero mode a constraint, but neither is a theory of this
type; H1 — stability is bought with a dilaton mass, hence finite range. **The obstruction is not peculiar to this
theory: it is the same one that forbids a static matter-filled universe in Newtonian gravity and in general
relativity.**

## Corrections to the premises it was given

1. **A sign.** With mostly-plus signature and the standard curvature convention, R = 6η^{μν}T_μν = −6(ε − 3p). Stated
   as "R = 6T with T > 0" the background would grow; attraction requires T to be the mostly-plus trace, negative for
   matter. The value of G is unaffected.
2. **"Massless to all orders" is classical.** Scale symmetry is generically anomalous quantum mechanically, so this is
   an extra hypothesis rather than a consequence.
3. **Not a line of vacua but 2^(N−1) lines** (X_i = ±ρ/√N), all meeting at ρ = 0, where every mass vanishes.
4. **Derrick's theorem forbids static lumps** here (V ≥ 0, three space dimensions), so any lump is time dependent and
   𝒯_m is not pointwise sign definite; positivity holds for time averages in the quasi-particle regime.
5. **Rest energy versus total energy.** For a stationary bound system ∫𝒯 equals the total energy, by von Laue. The
   distinction only matters for moving bodies (M/γ) and for radiation (zero).

## One exact statement, for later use

On a torus, (1) gives d²/dt² ∫ρ²/2 = −∫𝒯_can. So any state stationary in time average satisfies
⟨Ẋ²⟩ = ⟨(∇X)²⟩ + 4⟨V⟩ — radiation-like, with zero trace.
