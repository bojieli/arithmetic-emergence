# What the canonical model is, in established terms

Written by the round413 reviewer; saved by the coordinator because the agent's own write was blocked.
Status labels: **proved** (argument in the model's equations), **verified** (numerical, script named), **refuted**,
**conjecture**, **literature** (citation checked this round unless marked "from memory").

Notation: X = 1+Q; cell = (x, y, w, counter z), all mod 5; M0 = cell Laplacian/8 of R404; V = ⟨X² M0 X²⟩/8;
ρ = √⟨X²⟩; counter harmonic r ∈ {0, ±1, ±2}. CPU work ran on cloudml2 in /tmp/r413_structure.

## H1. Arithmetic = flux

**1.1 (verified, h1_harper.py).** The 625×625 M0 built from the microscopic shifts has the same spectrum as an
independently coded Harper operator: a 5×5 magnetic torus with flux r/5 per plaquette for harmonic r (Landau gauge),
plus an untwisted w direction. Maximum difference 4.4e-15.

| harmonic | lowest eigenvalue | rest frequency | degeneracy |
|---|---|---|---|
| r = 0 | 0 | 0 (one zero mode in total) | 1 |
| r = ±1 | 0.129194001 | m₁ = 0.359435671 | 5 per sign |
| r = ±2 | 0.172745751 | m₂ = 0.415626938 | 5 per sign |

m₂² = (5 − √5)/16 in closed form, which is R406's 0.415627. 2m₁ − m₂ = 0.3032 > 0, as R406 states. The 5-fold
degeneracy is the irreducible representation of the magnetic translation group (Zak 1964), so each massive species is a
complex 5-plet. References: Harper 1955; Hofstadter 1976; Béguin–Valette–Żuk, J. Geom. Phys. 21, 337 (1997), abstract
only.

**1.2 (proved + verified).** The symmetries are the left translations S_x:(x,y,z)→(x+1,y,z+y), S_y, the counter shift
S_z, and S_w. They commute with M0 and with every step exactly. S_x S_y S_x⁻¹ S_y⁻¹ = S_z⁻¹, S_z is central, and S_x,
S_y generate a group of order 125 (enumerated): the Heisenberg group mod 5. Being permutations, they commute with the
elementwise square, so they are exact symmetries of the nonlinear V. M0 is the discrete sub-Laplacian: there is no
counter hop, and the counter moves only through the commutator.

**1.3 (proved + verified).** The loop a east, b north, a west, b south shifts the counter by ab for all a, b. On harmonic
r this is the phase exp(2πi·r·ab/5), the Aharonov–Bohm area law.

**1.4 (proved).** Addition and multiplication play different roles, matching article section 21. Addition mod 5 is Z₅
charge conservation: changing J = J₁ + 2J₂ needs 5 units of charge, hence fifth order in amplitude (measured 4.99). This
does not need the flux, which is why it survived removing the loop. Multiplication is the flux: it sets the masses m_r
and the degeneracy.

**1.5 (verified).** On the h = 1 lattice the charge-r block is Σ_a f(U_a) with U_y a magnetic translation; agreement
with the directly built lattice matrix is 1.3e-14. The lowest band is flat only for long waves: |M_h − M0|/M0 < 2.6e-6
for |k| ≤ 0.1. Across the whole zone m varies by 18.6% (r = 2) and 18.2% (r = 1). So "rest frequency = Landau level" is
a smooth-limit statement.

**1.6 Scope.** The flux is a fixed lattice-scale background, not dynamical. It singles out the w axis microscopically;
isotropy comes from G, not M.

**1.7 (refuted) Optimality of multiplication for prime n.** g(f) is defined as in round406 certify.py; the threshold is
set 1e-9 below the linear rule's own value.

| n | g_lin | result | best g found |
|---|---|---|---|
| 3 | 0.398112609 | linear unique, exhaustive | |
| 5 | 0.415626938 | linear unique, exhaustive | |
| 7 | 0.416687244 | linear unique, exhaustive | |
| 9 | 0.413754247 | linear unique, exhaustive | |
| 11 | 0.410130935 | linear unique, exhaustive | |
| 13 | 0.406862505 | linear unique, exhaustive | |
| 15 | 0.404148573 | counterexample (reproduces R406) | 0.404230161 |
| 17 (prime) | 0.401932327 | counterexample, exhaustive | 0.402213127 |
| 19 (prime) | 0.400112349 | counterexample, exhaustive | 0.401624369 |
| 21 | 0.398599353 | counterexample, exhaustive | 0.399676128 |
| 23 (prime) | 0.397324710 | counterexample by construction | ≥ 0.397676446 |
| 29 (prime) | 0.394482227 | counterexample by construction | ≥ 0.394884018 |
| 31 (prime) | 0.393764062 | counterexample by construction | ≥ 0.394146452 |

Each counterexample is certified in exact integer arithmetic: at an intermediate threshold the better rule passes with
rounding slack against it, and the linear rule fails with slack in its favour. For n = 17 the best rule is
f = (0,1,2,5,6,3,4,7,8,9,12,13,10,11,14,15,16), the linear rule with two adjacent pairs exchanged. For n = 23, 29, 31
the search was not exhaustive (linear rule with up to four block exchanges plus a greedy polish), so those are lower
bounds on the optimum, though the existence of a better rule is still rigorous.

**Verdict:** the claim holds for odd n ≤ 13 and fails for every odd n tested from 15 to 31. Primality is not the
relevant condition.

**1.8 (verified, h1_explain.py) Why it fails.** The binding harmonic of the linear rule is always k = (n−1)/2, whose
flux tends to 1/2. The bottom of the uniform-flux magnetic Laplacian is not largest at 1/2:

| flux | 1/2 | 2/5 | 5/12 | 3/7 | 8/17 |
|---|---|---|---|---|---|
| bottom | 1.172 | 1.382 | 1.405 | 1.389 | 1.292 |

n = 5 and n = 7 sit on the plateau (flux 0.400, 0.429); larger n leave it, and a non-uniform flux does better by
spending slack in other harmonics. Literature: Lieb (cond-mat/9410025) and Lieb–Loss (cond-mat/9209031) optimise the
half-filled many-fermion energy; for one particle, zero flux minimises the lowest level (diamagnetic inequality, Simon
1976). No theorem was found for which flux maximises the lowest level, so the small-n optimality is not an instance of a
known theorem.

## H2. Gravity = dilaton

**2.1 (proved + verified, h2_dilaton.py).** V is homogeneous of degree 4 and vanishes with zero gradient whenever all
X_i² are equal. ⟨X·gradV⟩ − 4V = 0.0 and V(2X)/V(X) = 16. The vacuum Hessian has exactly one zero mode; the next
eigenvalue is m₁². So the smooth limit is classically scale invariant with spontaneous breaking, and ρ is the dilaton.
"D = 4 from a quartic rule" is the textbook fact that φ⁴ is marginal in four dimensions.

**2.2 (proved + verified).** The on-shell identity d/dt[x·j − ⟨X X_t⟩] = e − ∂_j(x_i Π_ij + ⟨X ∂_j X⟩) holds for the
model's V (20 random jets, error 8.9e-16). D of R405 equals tE minus the Noether dilatation charge. "Field strength =
E − dD/dt" is the dilatation Ward identity, with the surface term the Goldstone flux. For periodic sources it is the
virial theorem.

**2.3 (proved).** G = 1/(4πρ₀²), equivalently R = 24πG·T with 24πG = 6 at ρ₀ = 1. This matches the article's E/(4π) =
2.33 against measured 2.27, 2.32, 2.27. There is no free parameter: G·m_r² = m_r²/(4π) = 0.0137 (r = 2) and 0.0103
(r = 1) per unit action. The same M0 sets masses, self-interaction and gravity, so the model has no hierarchy between
gravity and other forces.

**2.4 (refuted) "The lattice gives the dilaton a mass."** Classically it does not, at any spacing. Uniform Q = S is an
exact zero-energy equilibrium of the full h = 1 lattice for every S tested (energy < 3e-12, force < 3e-15): M_h acts on
F(Q), G_h on Q, and both annihilate constants. The Hessian on a 10³×5 lattice has exactly one zero eigenvalue. The
uniform-cell branch ω² = G_h(k) + c²M_h(k) matches the dense spectrum to 5e-15. At small k, G_h/k² → 1 and
M_h/k⁸ → 23.06. The static response k²/(G_h + M_h) is 1.0090, 1.00066, 1.000043 at k = 0.2, 0.1, 0.05: a pure 1/r far
field. The protection is the exact line of vacua, not scale invariance, which the lattice breaks. What the lattice
breaks is universality: long waves get the coupling β(k) = 23.06·(kh)⁶ of article section 26.

**2.5 (literature, limitation).** Quantum corrections generically break scale invariance (trace anomaly:
Collins–Duncan–Joglekar 1977; flat directions lifted: Coleman–Weinberg 1973). Everything above is classical.
**Conjecture, not computed:** a bath of massive modes at fixed action makes ρ drift rather than giving it a mass.

## H3. No-go for light bending with scalars

**3.1 (proved) Rays.** For any local Lorentz-invariant two-derivative action of finitely many scalars,
S = ∫[−G_AB(φ)∂φ^A·∂φ^B/2 − V(φ)], the principal part of any wave equation on any background is G_AB·η^μν∂_μ∂_ν. Rays
of a massless branch are therefore straight to all orders in a static scalar field. Second-order effects give deflection
∝ 1/k², which does not contribute to d.

**3.2 (proved) Exchange.** Static exchange is −Σ q_a(1)·q_a(2)/(4πr), with q the integral of a Lorentz-scalar density.
So q(v) = q(0)·√(1−v²). The kernel is positive-type and factorised, so the Cauchy–Schwarz condition of section 27 holds
identically. K/(E₁E₂) ∝ (1−v₁²)(1−v₂²), which vanishes for light. **d = 0 for the whole class.** No change of M,
counter size, potential degree or number of fields alters it.

**3.3 (proved).** Higher derivatives do not help at the order that defines d. A Lorentz-invariant scalar vertex depends
only on q²; energy-independent bending needs a vertex ∝ E², i.e. coupling to p^μ p^ν. Disformal couplings (Bekenstein,
gr-qc/9211017) fall faster than 1/b. Bekenstein–Sanders (astro-ph/9311062): scalar–tensor bending is always below GR.

**3.4 (literature) Weinberg–Witten** (Phys. Lett. B 96, 59, 1980). A theory with a Lorentz-covariant conserved T^μν has
no massless spin > 1 particles carrying that energy-momentum. It assumes a Poincaré-invariant quantum theory,
one-particle helicity states and a gauge-invariant T. A classical lattice model is not literally covered: no Hilbert
space, Lorentz invariance only in the limit, lattice momentum not conserved. The smooth limit does have such a T (R404),
so 3.1–3.2 are the classical elementary version. Converse: Weinberg 1964 (spin-2 exchange must couple universally); also
Marolf (1409.2509), Carlip (1207.2504). Nordström theory has γ = −1, β = 1/2, perihelion −1/6 of GR (Deruelle,
1104.4608; Giulini, gr-qc/0611100).

**3.5 What an extension must violate.** (A1) Scalar-only content: it must add a massless helicity-2 field. (A2) Fixed
flat background with covariant conserved T: it needs gauge redundancy and constraints, which is also how the section 27
positivity argument is evaded. (A3) Lorentz invariance of the limit: then bending is a non-universal medium effect.

## H4. Extensions

**4.0 (proved + verified, h34_checks.py).** (K_tensor + α²K_scalar)/(1+α²) = d·T·S + (1−d)·trT·trS with d = 2/(1+α²);
error 1e-15 over 1000 random stress pairs. The R379 family is massless scalar–tensor gravity, and d = 1 + γ_PPN
(Damour–Esposito-Farèse 1992). R379's radiation weight 1 − d/2 is the breathing-mode fraction α²/(1+α²). Bending and
Shapiro delay are both d/2 of GR at fixed total attraction. The present model is α² = ∞. Cassini gives
γ − 1 = (2.1 ± 2.3)e-5, so a world like ours needs α² ≲ 1e-5. In this classification, the attraction the article
measures is the force that must be nearly absent.

**4.1 (i) Gauge the counter symmetry.** This gives two-polarisation waves and Coulomb forces between counter charges.
Like charges repel; gauged Q-balls have a maximum size (Lee et al. 1989). For Z_N in 4D a Coulomb phase exists for
N ≥ 5 (Elitzur–Pearson–Shigemitsu 1979; rigorous only at large N), and the match with the model's 5 looks coincidental.
**Light still does not bend (proved):** any two-derivative coupling is Z(φ)F², whose cone is η; scale invariance forbids
ρ-dependence, and Maxwell theory is Weyl invariant (Wald App. D, from memory). d = 0, γ = −1. Nothing about gravity is
predicted.

**4.2 (ii) Kaluza–Klein.** The cell is a discrete nilmanifold ("twisted torus"; Scherk–Schwarz 1979; Kachru et al.,
hep-th/0211182). With 5D Einstein gravity put in by hand, the reduction is Brans–Dicke with ω = 0. Verified: linearised
D-dimensional gravity gives γ = 1/(D−3), so γ = 1/2 and bending is 3/4 of GR (d = 1.5), agreeing with Eingorn–Zhuk
(1003.5690). **The model's dilaton is not the KK scalar (proved):** the radion would multiply a counter-hop term, and
the model has none, so ρ is a second scalar. With both scalars, d = 2/(4/3 + α_ρ²) ≤ 1.5. The KK-photon force on the
charged species was not computed.

**4.3 (iii) Gauge translations.** Five-site translations commute, so the continuum translation algebra is abelian and
the Heisenberg part is a finite internal group. Gauging translations gives teleparallel gravity with three parameters
(Hayashi–Shirafuji 1979; 2106.13793). GR is the single ratio choice (1/4, 1/2, −1), selected by local Lorentz
invariance, and nothing in the model selects it. From memory, not checked: the Newtonian-limit family has γ = 1 − 2ε, a
dial again. Circular for d.

**4.4 (iv) Fracton gravity.** Formal resemblance only. Verified: the dipole rotation D_y and the plain translation T_x
each fail to commute with M0 (norm 0.125); only S_x = D_y·T_x is a symmetry. Gromov's algebra (1812.05104) needs both
conserved separately, while here charged envelopes move freely. The honest link is the lowest-Landau-level one
(Doshi–Gromov, 2005.03015), which would apply only with G switched off.

**4.5 (proved) Sign obstruction and the scale-invariant completion.**

(a) R[ρ²η] = −6ρ⁻³□ρ (verified numerically, 0.04912414 on both sides). The model's radial action is −√(−g)·R/12: the
conformal sector of Einstein–Hilbert with the opposite sign. Completing it by Weyl covariance gives negative G and ghost
gravitons. So ρ cannot be the conformal part of an attractive metric theory; it can only be an extra scalar.

(b) Adding ξρ²R(ĝ)/2 with ξ > 0 keeps scale invariance and adds no dimensionful constant. The equations give
(1+6ξ)□ρ² = 0, so ρ is unsourced and the pattern fields obey GR with 8πG = 1/(ξρ₀²). Then α = 0 exactly: d = 2, γ = 1
for any ξ, and the Nordström attraction is cancelled rather than added (cf. Ferreira–Hill–Ross, 1612.03157; Blas et al.,
1104.1392). Put in by hand: the metric and ξ. Predicted: d is not a dial, and the scalar tail of R405 vanishes. Open:
R406's scalar-bound objects would have to be re-derived, which was not done.

(c) Breaking scale invariance with a fixed G_t and keeping the dilaton gives d = 2G_t/(G_t + G_s), with
G_s = 1/(4πρ₀²).

**4.6 Recommended next model: canonical model plus static helicity-2 exchange, probe stage first.** On a probe the
exchange reduces to Φ·(e + s) = Φ·(2P² − 2v); the gradient energy drops out. With F = Q + Q²/2, steps σ_a^l (twisted for
y), and weights w_l = (73920, 13860, −9240, −2464, 2016, 264, −231) for l = (1, 4, 6, 9, 11, 14, 16):

    H = Σ_i (1 + 4Φ_i) P_i²/2
      + Σ_a Σ_i [16(Q_i − Q_{i+5a})² − (Q_i − Q_{i+10a})²]/(600h²)
      + Σ_a Σ_l (w_l/1250000) Σ_i (1 − Φ_i − Φ_{σ_a^l(i)}) (F_i − F_{σ_a^l(i)})²

    (G_h Φ)_i = −4πG_t ⟨e + s⟩_i of the source;  far field Φ = −A/r,  A = G_t·E_source

At Φ = 0 this is R372 exactly. Check: uniform Φ = −0.01 gives clock ratio 0.98955 (1+Φ = 0.99) and long-wave speed
0.97980 (1+2Φ = 0.98). Only two site multipliers are new, so the existing GPU code applies. The source's dilaton
background can be on (variant c) or off (probe limit of b).

Pre-registered tests, no refitting after step 0:

0. **Calibration.** Slow packets of both species fix A_tot = A + E/(4πρ₀²) (dilaton on) or A (off). The two species
   must agree.
1. **Bending.** Deflection at impact parameter b is 4A/b, i.e. d/2 = A/A_tot of the reference value. The predicted
   lattice artefact is a relative coupling 23.06·(kh)⁶.
2. **Redshift.** Fractional shift of both clock species is −A_tot/r.
3. **Shapiro.** One-way delay is 2A·ln(4x₁x₂/b²). Its ratio to the bending coefficient needs no calibration.

Controls: A = 0, and Φ applied to the M term only. What it can show: whether the lattice's actual clocks and waves obey
one set of metric multipliers universally at finite h. What it cannot show: it does not derive d, because G_t is put in.
Stage 2, with a dynamical source built from the lattice stress tensor, is where the non-conserved lattice momentum of
section 27 becomes the real obstacle.

## Scope and corrections

Everything is classical. 1.7 extends R406: the n = 15 counterexample is not due to compositeness. 2.4 adds that the
massless scalar is a lattice property, not only a limit property. 4.5–4.6 are analytic; no extended model was run. The
(c) ray quadrature checks only the tensor part; the scalar part cancels analytically.

## Replay

    python3 h1_harper.py; python3 h1_prime.py n; python3 h1_counter.py n 4
    python3 h1_explain.py; python3 h2_dilaton.py; python3 h34_checks.py

Outputs are the matching .txt files. Exhaustive n = 23 and non-exhaustive n = 37, 41, 43, 47 searches were left running
on cloudml2 in /tmp/r413_structure (prime_23.txt, counter_*.txt); they are not needed for any verdict above.

---

## Corrections from round419/math (independent verification, 2026-12-15)

See round419/math/verify.md. Claims 1.1–1.3, 4.0 and 4.5 survive; 2.2 and
3.1 survive in weakened or corrected form; one consequence drawn from 3.2 is refuted.

- **1.1 corrected.** m₂² = (5 − √5)/16 is exact, and m₁ also has a closed form, m₁² = (15 − √5 − √(70 + 2√5))/32,
  giving m₁ = 0.359435670680. The m₂ level is 16-fold in the full spectrum, not 10-fold, because it coincides exactly
  with the first cell-momentum level of the r = 0 branch.
- **2.2 corrected.** With the true Noether charge and the traceless improved tensor, the identity as written reduces to
  0 = 0. The content is the virial identity for the canonical tensor, whose trace is −½□(X·X) on shell, plus a surface
  term. The periodic limit follows and gives more than claimed: a periodic lump of energy E must carry a tail
  X·X → c₀² − E/(2πr). The null-wave case is a separate pointwise fact, not a limit of the same identity. Existence of
  exactly periodic localized solutions is assumed, not shown.
- **3.1 weakened.** The principal symbol is exactly G_AB(φ₀)η^{μν}k_μk_ν on any background, so characteristics are
  straight; but finite-frequency packets bend through the position-dependent mass term, chromatically and falling as
  ω⁻². "Exactly straight at all orders" holds in the geometric-optics limit only. Higher derivatives break the proof,
  because ∂φ₀∂φ₀ can enter the symbol. The Z(φ)F² sub-case is not an exception: Z acts as a medium of refractive index
  1 and the cone stays flat.
- **3.2 consequence refuted.** q(v) = q₀/γ and the factor (1 − v₁²)(1 − v₂²) per unit energy are correct, and the
  deflection is θ = 2GM(1 − v²)/(bv²). But the inferred failure of the equivalence principle at relativistic internal
  speeds is false for stationary bound bodies: the virial theorem and scale covariance make source charge and weight
  both proportional to total energy. Bound kinetic energy gravitates fully; only centre-of-mass or unbound motion shows
  the 1/γ deficit, and unbound null radiation does not gravitate.
- **4.0 qualified.** d = 2/(1 + α²) = 1 + γ_PPN holds when the scalar kernel is normalized to the same Newtonian limit
  as the tensor one; with a bare T₁T₂ kernel it is 2/(1 + 2α²). The pure scalar case is Nordström's second theory,
  γ = −1, β = ½.
- **4.5 confirmed.** R = −6ρ⁻³□ρ in both signatures, and a metric completion needs 1/(16πG) = −1/12, so negative G and
  negative-energy gravitons. With a separate metric and ξρ²R/2, scale invariance survives, □ρ² = 0 leaves ρ unsourced
  when all masses come from ρ, and d = 2 with γ = 1; in that route ρ no longer mediates gravity at all.

- **2.4 corrected (round415/review 1.5).** The lattice coupling is β = 23.1 k⁶h⁸, not 23.06(kh)⁶: the quoted form is
  missing a factor h² and is right only at h = 1. The exact coefficient is 231/10 = 23.1 (the numerical 23.06 is a
  finite-k estimate, 0.17% low). R401's measured h⁸ falloff and the k⁶ power are two sections through the same formula
  and are both correct. Relatedly, R404's "M_h = M₀ + O(h⁷)" should read O(h⁸); stencil moments 2, 4 and 6 vanish in
  exact integer arithmetic.
- **2.2 wording corrected (round415/review 2.1).** "Trace of the stress tensor" must specify *which* trace: the
  improved tensor is identically traceless because the theory is classically conformal, so read that way the claim
  says M = 0. The correct statement is the matter trace in the g = ρ²η frame, which is what sources ρ.
