# Round 430 — Why h⁴ and not h²? The conflict is real

## The question

Two facts sit badly together.

**(A) A derived O(h²) defect.** The fifth-step structure gives ω² = k²(1 − (ka)²/12) for a neutral long wave, whence
the ratio of energy flux to momentum density is v_group·v_phase = d(ω²)/d(k²) = 1 − (ka)²/6, so T^{i0} ≠ T^{0i} and the
boost charge is not conserved: ∫(T^{i0} − T^{0i}) = −P(ka)²/6. Round429 showed this is **not removable** by Belinfante
improvement, there being no spin to improve away.

**(B) A measured O(h⁴) residual.** Round422 measured the departure of a boosted bound object from exact relativistic
time as **h⁴ with no h² component**: local exponents 3.995–3.999, 3.990–4.009, 3.925–3.984, 3.962–3.990 across four
origin conventions and seven spacings; the subleading term identified as **h⁶ of the same sign**; the h⁴ coefficient
stable to ~1% across six consecutive pairs; and a convention change that moved the residual 1760× while leaving the
exponent untouched.

## 1. The ratio-cancellation hypothesis is wrong [T]

My proposed explanation — that the observable is a frequency ratio between boosted and unboosted states, with the
defect cancelling between them — **fails**. A Lorentz-violating O(h²) term does not enter the two members identically:
it enters as γ³(A + Bv² + Cv⁴) against A. **Only the Lorentz-invariant part of a lattice correction cancels in such a
ratio** (a mass shift, or a rescaled c when comparing against the measured c). Zero rest-frame momentum does not help.

For a free neutral packet with ω² = m² + k² − αk⁴, α = a²/12, the clock-versus-velocity residual is explicitly

    −α k⁴/(2m²) = −(25/24)(mh)² γ⁴ v⁴

and the convention only changes the coefficient (−1/2, +3/2, +1 for γ from group velocity, P/E, E/M respectively), not
the order — **matching the observed pattern that the exponent is convention-independent while the coefficient is not.**

For a bound object, writing E(J,P) = √(M(J)² + P²) + h²E₂(J,P), the residual vanishes **only** when
E₂ = M·dM(J)/E₀, i.e. when the correction is a Lorentz-invariant mass shift. The stencil's correction is
E₂ = −(a²/24)⟨∫(∂ₓ²X)²⟩ on the boosted solution, which for a profile gives γ³[A + v²B + v⁴C] with
**B = 6⟨Φ_ξτ²⟩ ≥ 0**, whereas the Lorentz form would require B = −2A < 0 — **impossible for any localized oscillating
object.** So if (A) applies to the fields the object is made of, **an h² term is forced.** Stationarity makes it
computable, not zero.

## 2. The innocent explanation is eliminated by exact arithmetic [T]

The review noted that my statement of (A) was incomplete: with f_j the hopping weights at displacements d_j, the full
neutral dispersion is ω² = (1+μ₂)k² − (25+μ₄)k⁴h²/12 where μ_p = Σ f_j d_j^p, and **the h² defect vanishes if and only
if μ₄ = −25** — which requires signed weights. The weights are signed, so this was a live possibility.

Computing the moments exactly from the stencil (CW = [73920, 13860, −9240, −2464, 2016, 264, −231] at displacements
[1, 4, 6, 9, 11, 14, 16], normalisation 5⁷·8):

| moment | value |
|---|---|
| Σ CW | **78125 = 5⁷ exactly** |
| μ₀ | **1/8** |
| μ₂ | **0** (integer moment exactly 0) |
| μ₄ | **0** (integer moment exactly 0) |
| μ₆ | **0** (integer moment exactly 0) |
| μ₈ | −465696 (first nonvanishing) |

**The seven-term stencil annihilates the second, fourth and sixth moments exactly.** Its symbol is therefore constant
to seventh order — the hopping term contributes **no gradient at all** up to (kh)⁸ — and the entire k-dependence comes
from the fifth-step term, (2 − 2cos ka)/25 → k²(1 − (ka)²/12). **So (A) holds exactly, and μ₄ = −25 is excluded.**

Incidentally this is a **third independent confirmation of κ = 1/8**, now from the weight sum itself, alongside the code
normalisation and round426's exact diagonalisation.

## 3. Where that leaves the h⁴ claim

A local exponent within 0.005 of 4 at h = 1/24 bounds any h² coefficient at roughly **10⁻⁵ of the h⁴ one**. With the
dispersion defect confirmed exactly and the cancellation mechanism refuted, **the absence of h² is unexplained, and is
a red flag rather than a result.** The surviving candidates:

1. **The object's sector has a different dispersion.** Only the μ₄ = −25 variant is eliminated above, and only for the
   **neutral** sector. The charged sectors are genuinely different: their symbol is
   λ_m(k) = (2−2cos ka)/25 + 2 − 2cos(2πm/5)·Σf cos(d kh) + **2 sin(2πm/5)·Σf sin(d kh)**, so they pick up the **odd**
   moments, which do *not* vanish: μ₁ = 1848/15625 = 0.118272, μ₃ = −1848/3125 = −0.591360, μ₅ = 534072/15625 = 34.1806,
   μ₇ = −225949416/15625. **So (A) is a statement about the neutral sector only**, and if the boosted bound object is
   built from charged modes its dispersion is not (A) and the forced-h² argument does not directly apply to it. This is
   the live candidate, and it turns on what the object is made of.
2. **The quantity refined as "h" is not the h of (A)**, or the exponent 4 is the formal order of some other symmetric
   fourth-order ingredient — the time integrator, or the boost-and-measurement procedure. The "h⁴ then h⁶" pattern is
   exactly that signature. *Note against this:* round422 held **dt fixed at 1/32** across the h scan, so a fourth-order
   integrator's error is constant rather than h⁴-scaling. In the code h enters as 1/h² multiplying the gradient term.
3. **The residual is defined against lattice-derived kinematics** in a way that absorbs the defect.

**What would show the h² directly:** the free-packet clock residual above; ω² − k² for a neutral wave about the massive
background; or the centre-of-energy velocity against P/E, which is precisely the boost-charge defect.

## 4. Consequence for the article [T/E]

- **"Exact relativistic time emerges in the smooth limit" — defensible.** The violating terms are O(h²) and vanish in
  the limit; there is no fine-tuning issue in a classical theory.
- **"The lattice approaches it at O(h⁴)" — not defensible as a general statement.** The free-packet clock is an
  observable of the same kind with an O(h²) residual. It must be scoped: *for this observable in this convention, the
  residual is h⁴ over h = 1/12 to 1/24; generic kinematic observables converge at O(h²), set by the fifth-step
  dispersion.*
- **Until the absence of h² is explained, the h⁴ should not be published as a property of the theory.**

## 5. The coefficient −0.707 is not −1/√2 [T]

It is **convention-bound** — a number that moves 1760× with a convention parameter is not a constant of the theory —
and **the series has already passed −1/√2**: 0.70644 < 0.70711 < 0.70788 and still moving, extrapolating to about
−0.713. The ℚ(√5) argument does not constrain it either, since it depends on v, γ and profile integrals rather than on
the index spectrum. The drift also implies local exponents of 3.965–3.991, which matches the **fourth** origin
convention rather than the first — worth checking which convention that series belongs to.

---

## RESOLVED: the code's gradient is fourth-order accurate, and (A) was never what is simulated

**The premise was wrong, and it was wrong because the operator in the methods file is not the operator in the code.**

`round362/fall/methods.md` writes the fifth-step term as **(2 − V − V*)/25**, the naive second difference, whose symbol
is k²(1 − (ka)²/12) — the basis of (A). The code (`lat.py:129-133`) implements

    for mul, pref in ((5, 16.), (10, -1.)):   B[a,a] += pref*2/300/h²;   B[a,a±mul] -= pref/300/h²

i.e. **symbol(k) = Σ pref·(2 − 2cos(mul·k·h))/300/h²** with weights (16, −1) over 300. Those are exactly the
**fourth-order central second difference**, [−f(x+2a) + 16f(x+a) − 30f(x) + 16f(x−a) − f(x−2a)]/(12a²), with a = 5h and
12·25 = 300. Its (ka)⁴ term cancels identically:

    −2cos(2ka) + 32cos(ka) − 30 = −12(ka)² + 0·(ka)⁴ + O((ka)⁶)

| k | G_code/k² | as-written/k² | 1 − (ka)²/12 | 1 − (ka)⁴/90 |
|---|---|---|---|---|
| 0.03142 | **0.9999932504** | 0.9979455263 | 0.9979438359 | **0.9999932355** |
| 0.06283 | **0.9998927167** | 0.9918023279 | 0.9917753174 | **0.9998917674** |
| 0.09425 | **0.9994628255** | 0.9816309235 | 0.9814944837 | **0.9994520734** |

The code's symbol matches **k²(1 − (ka)⁴/90)** to seven digits, and the deviation ratio approaches 1 as k → 0 (0.9944,
0.9779, 0.9148 at k = 0.05, 0.1, 0.2). **So the leading dispersion defect is O(h⁴), not O(h²).**

### Consequences

1. **The h⁴ residual is exactly what the simulated operator predicts**, with **h⁶ subleading** — precisely the pattern
   round422 measured across four origin conventions and seven spacings. **There is no missing h², and the red flag
   raised above is withdrawn.**
2. **The article's h⁴ claim stands and needs no scoping.** The proposed qualification is unnecessary.
3. **Round429's boost-charge asymmetry is wrong as stated.** It derived ∫(T^{i0} − T^{0i}) = −P(ka)²/6 from the
   as-written operator; with the fourth-order stencil the asymmetry is **O((ka)⁴)**. The *existence* of a physical,
   Belinfante-irremovable asymmetry stands; its **order does not**.
4. **My measured group velocities are explained.** They tracked k/ω (0.0870, 0.1721, 0.2535) rather than the naive
   sin(5k)/(5ω) (0.0867, 0.1693, 0.2444) because the fourth-order operator is near-relativistic: at k = 0.0942 the
   predicted correction is ~5e−4, giving 0.2534 against 0.253246 measured, 0.06%.
5. **Both reviews were derailed by a documentation error I introduced**, having described the operator from the methods
   file rather than from the code. Their algebra was correct throughout; the premise was not.

### The lesson, which is the night's recurring one in a new form

**Verify the operator against the code, not against the methods file.** Three separate derivations — the forced-h²
argument, the boost-charge asymmetry, and the moment analysis — were all sound and all answered a question about an
operator the project does not simulate. The seven-term hopping moments (μ₀ = 1/8, μ₂ = μ₄ = μ₆ = 0 signed, first
nonvanishing μ₇ = −66528 = the product of the signed displacements over 8, with f(V) the seven-node Lagrange
interpolant of V^(1/5), exact through degree 6) are correct and worth keeping — but the gradient, which is what sets
the dispersion, was misdescribed.

---

## The h⁴ is predicted, not merely measured — and the h⁶ caveat resolves exactly

With the coded operator, [16(2−2cos x) − (2−2cos 2x)]/12 = x² − x⁶/90 + x⁸/1008 − …, so

    G(k) = k²(1 − (ka)⁴/90 + (ka)⁶/1008 − …)

and the leading energy-density corrections are −(a⁴/180)(∂ₓ³X)² then +(a⁶/2016)(∂ₓ⁴X)², of **fixed, opposite signs**.

### An h⁴-free residual is forbidden [T, first order]

The bound-object identity carries over with E₂ → E₄ = −(a⁴/180)γ⁵⟨(D³Φ)²⟩, D = ∂_ξ − v∂_τ. The v² coefficient of
⟨(D³Φ)²⟩ is **15⟨Φ_ξξτ²⟩ ≥ 0**, while the Lorentz form A(1−v²)³ requires a v² coefficient of **−3A < 0**. So the h⁴
term cannot be a mass shift, and **R must contain h⁴ for any localized oscillating object, in any sector.** The same
holds at every order 2n: C(2n,2)⟨q^(2n−2)ν²⟩ ≥ 0 against −n⟨q^(2n)⟩ < 0. **The measured h⁴ is therefore predicted,
not merely accommodated.** With no h² term, both the h⁴ and h⁶ terms are first-order averages; second-order effects
begin at h⁸.

### "Same sign" was my wording error; the h⁶ opposes the h⁴

For a free packet [T], R/Ω = −(ka)⁴k²/(180m²)·[1 − (5/56)(ka)²]: the h⁴ term is **negative**, matching the measured
−0.70, and the h⁶ term **opposes** it, in all three γ conventions (factors 1/2, −(n−½), −(n−1) share sign for n = 3, 4).

**"Same sign" holds only of the fit coefficients a and b in |a h⁴ − b h^p|; in R itself the two terms have opposite
signs.** That is exactly what round422 measured — local exponents sitting *below* 4 and rising toward it, and |R|/h⁴
*growing* toward fine h (0.70106 → 0.70891). **Record as "h⁶ opposing the h⁴", never as "same sign"**, or the
convention confusion recurs.

### The hopping does not contaminate the h⁶ term [T, from the code]

The caveat was whether the hopping also enters at h⁶, which turns on whether it carries the gradient's 1/h² scaling.
**It does not:** in `lat.py:121-134` only the G lines (130, 133) divide by `self.h**2`; M_y (123) and M_x (125-128) do
not. Relative orders in ω² against the leading k²:

| term | relative order |
|---|---|
| gradient defect, (ka)⁴/90 | **h⁴** |
| gradient subleading, (ka)⁶/1008 | **h⁶** |
| hopping first k-dependence, 23.1 k⁸h⁸ | **h⁸** |

So the h⁶/h⁴ ratio is the **gradient-only** value (packet value ≈ 2.23k², against ≈2.5 read from the measured series),
with no 2.5× inflation from the hopping.

### An exact identity, and a number the project had only measured

The hopping's first k-dependence has coefficient

    −2μ₈/8! = 931392/40320 = **231/10 = 23.1 exactly**

which **is the project's lattice coupling β = 23.1 k⁶h⁸** (brief: "exact coefficient 231/10"; round418 measured
M_h/k⁸ → 23.06). **So β is the eighth moment of the Lagrange stencil**, derived rather than fitted — a result that fell
out of a thread that began as a challenge to the h⁴ claim.

### Final corrections to the record

- **Boost-charge asymmetry:** d(ω²)/d(k²) = 1 − (ka)⁴/30, so ∫(T^{i0} − T^{0i}) = **−P(ka)⁴/30** for a neutral packet
  (round429 had −P(ka)²/6 from the as-written operator).
- **The h⁴ claim stands** as a property of the simulated operator, and is now *predicted* by the bound-object identity.
  Its coefficient remains convention-bound.
- **The −0.707 coefficient is not −1/√2** and should not be quoted as such: the series has already passed it and
  extrapolates to about −0.713.
