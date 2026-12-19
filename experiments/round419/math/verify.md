# Round 419: independent verification of six claims

Pure mathematics: algebra, spectral theory, classical field theory. Symbolic and matrix checks were run with sympy/numpy (full 625 x 625 M0, exact 5 x 5 characteristic polynomials over Q(sqrt 5), symbolic Ricci scalar).

Conventions. Signature (-,+,+,+) unless stated; units c = 1. Field Lagrangian L = -(1/2) d_mu X . d^mu X - V(X), with "." the sum over the 625 components, in 3+1 dimensions (the quartic V is scale invariant with canonical weights only there; this is an assumption about the "smooth limit"). I write c0 for the vacuum value, X.X -> c0^2 at infinity. If rho^2 is defined as the component *mean* of X^2, then X.X = 625 rho^2 and every G below carries the corresponding factor; nothing structural changes.

Verdicts at a glance:

| # | Claim | Verdict |
|---|---|---|
| 1 | Spectral identification | Proved; m2 closed form proved; m1 has a closed form (new); one caveat on degeneracy |
| 2 | Dilatation identity | Proved under stated extra assumptions, after correcting the statement (as literally stated it reads 0 = 0) |
| 3 | No-go for ray bending | Proved for the principal symbol / geometric-optics limit; weaker than "exactly straight" at finite frequency; the Z(phi)F^2 sub-claim is refuted (no step fails) |
| 4 | Charge of a moving source | Charge law and deflection formula proved; the "consequence" (internal speeds change free fall) is refuted for bound bodies |
| 5 | Classification | Proved under a stated normalization of the scalar kernel |
| 6 | Sign obstruction | Proved; the xi rho^2 R alternative gives d = 2, gamma = 1 with rho decoupled |

---

## 1. Spectral identification — PROVED (with one correction on degeneracy and a new closed form for m1)

**Group.** S_x S_y (x,y,z) = (x+1, y+1, z+y+1) and S_y S_x (x,y,z) = (x+1, y+1, z+y), so the two differ by one unit of z: the commutator is S_z^{+-1} (sign depends on the active/passive convention; with permutation matrices P[f(p),p] = 1 I get S_x S_y S_x^-1 S_y^-1 = S_z). S_z commutes with both. S_x^5: z -> z + 5y = z, so every generator has order 5. Every element is uniquely S_x^a S_y^b S_z^c, giving order 125; a breadth-first closure of the two generators as permutations of the 125 points confirms 125. This is the Heisenberg group Heis(Z/5), extraspecial of order 5^3 and exponent 5.

**Unitary equivalence.** Since (1-S)(1-S)^T = 2 - S - S^T, M0 = (1/8)[6 - (S_x + S_y + S_w + h.c.)]. S_z is central, so Fourier transform in z: on functions f(x,y,w) e^{2 pi i r z/5}, S_x acts as (x -> x+1) times the phase omega^{+-r y}, omega = e^{2 pi i/5}, and S_y as the plain y shift. The phase is periodic in y mod 5, so this is exactly Landau-gauge hopping on the 5 x 5 torus with flux r/5 per plaquette (the plaquette holonomy is the commutator, omega^{+-r}). Hence, at harmonic r and w-momentum k,

  M0(r,k) = (1/8) [ (2 - 2 cos k) + 4 - H_r ],  H_r = Harper operator on the 5 x 5 torus.

No approximation is involved; the equivalence is the z-Fourier transform itself.

**Degeneracy.** x-translation commutes with H_r in this gauge. At x-momentum 2 pi a/5, H_r reduces to h_r(a) = T + T^dagger + diag_y 2cos(2 pi (r y + a)/5). For r != 0 mod 5, r is invertible, and shifting y by a r^{-1} maps h_r(a) to h_r(0) =: h_r. So H_r is unitarily h_r tensor 1_5: every eigenvalue of the 5 x 5 matrix h_r appears exactly 5 times. Representation-theoretically: the 25-dimensional harmonic-r space is the central-character-r isotypic part of the regular representation of Heis(Z/5); by Stone-von Neumann (finite version) the unique irrep with that central character has dimension 5 and occurs 5 times. The commuting (right-regular) copy of the group is the magnetic translation group, acting irreducibly on the 5-dimensional multiplicity space. So "5-fold for r nonzero" is correct per r, i.e. 10 real modes for the pair +-r (h_{-r} is the complex conjugate of h_r, same spectrum).

**Exact characteristic polynomials** (sympy, exact over Q(sqrt 5)):

  r = +-1:  (E - (3 - s)/2) (E^2 - ((1+s)/2) E - 4) (E^2 + 2E - (3+s)/2)
  r = +-2:  (E - (3 + s)/2) (E^2 + ((s-1)/2) E - 4) (E^2 + 2E - (3-s)/2),  s = sqrt 5.

The r = 2 polynomial is the Galois conjugate (s -> -s) of the r = 1 polynomial, as it must be (omega -> omega^2).

**m2: closed form proved.** Roots at r = 2: (3+s)/2 = 2.618, 1.7147, 0.1756, -2.1756, -2.3327. The top is E = (3 + sqrt 5)/2, so

  m2^2 = (4 - E)/8 = (5 - sqrt 5)/16 = 0.172745751...,  m2 = 0.415626937777...

The claim is exact.

**m1: it does have a closed form.** The top of the r = 1 spectrum is the larger root of E^2 - phi E - 4 = 0 with phi = (1 + sqrt 5)/2:

  E = (1 + sqrt 5)/4 + (1/2) sqrt((35 + sqrt 5)/2) = 2.96644799...

  **m1^2 = (15 - sqrt 5 - sqrt(70 + 2 sqrt 5)) / 32 = 0.129194001357...,  m1 = 0.359435670680...**

Minimal polynomial of m1^2 over Q: 256 t^4 - 480 t^3 + 300 t^2 - 70 t + 5. All ten eigenvalues are in fact expressible by nested square roots (every factor is linear or quadratic over Q(sqrt 5)); this reflects the extra order-4 symmetry of the Harper operator at these fluxes (the x <-> y duality, a discrete Fourier/Weil element), which splits the 5-dimensional irrep into pieces of dimension at most 2.

**Numerical confirmation** on the full 625 x 625 M0: lowest eigenvalues 0 (x1), 0.129194001 (x10), 0.172745751 (x16), 0.285660615 (x10), 0.301939753 (x20), ...

**Correction.** The level m2^2 is 16-fold, not 10-fold, in the full spectrum. The r = 0 sector is the ordinary Laplacian on the (x,y,w) 5-torus, whose first excited level is (2 - 2cos(2 pi/5))/8 = (5 - sqrt 5)/16, six-fold (three directions, two signs). This coincides *exactly* with m2^2, because (3 + sqrt 5)/2 = 2 + 2cos(2 pi/5). So the r = +-2 "rest frequency" is exactly degenerate with a one-quantum cell-momentum mode of the unfluxed (r = 0) branch. Any argument that identifies the m2 level by eigenvalue alone, or that relies on it being isolated, picks up these six extra modes; they are separated only by the S_z character.

**Normalization remark.** "Rest frequency = sqrt(eigenvalue of M0)" holds when the Hessian of V at the vacuum is M0: with X = c0 + delta, X^2 = c0^2 + 2 c0 delta, so the quadratic part of V = <X^2 M0 X^2>/8 is (c0^2/2) <delta M0 delta>. The frequencies are therefore c0 times the stated numbers (times whatever <.> normalizes); the quoted values are in units where that prefactor is 1. Frequencies scaling with c0 is exactly the scale invariance used below.

---

## 2. Dilatation identity — PROVED UNDER STATED EXTRA ASSUMPTIONS, after correction

**Preliminaries (all true).** V is homogeneous of degree 4. M0 annihilates constants and is symmetric, so with q = X^2 (componentwise), dV/dX_i is proportional to X_i (M0 q)_i, which vanishes when q is constant; V = 0 there too. M0 is positive semidefinite with one-dimensional kernel (the graph is connected), so V >= 0 with zero set exactly {X_i = +-rho}: 2^625 rays, each a flat direction. The theory is classically scale invariant under X(x) -> lambda X(lambda x), a vacuum with rho != 0 breaks it, and rho is the dilaton. Correct.

**Ward identity.** Canonical tensor T_{mu nu} = d_mu X . d_nu X + eta_{mu nu} L, with T^{00} the energy density. Its trace is T = (dX)^2 + 4L = -(dX)^2 - 4V. On shell (box X = grad V) and using Euler's theorem X . grad V = 4V:

  T = -(dX)^2 - X . box X = -d_mu (X . d^mu X) = -(1/2) box (X.X).   (2.1)

The Noether dilatation current is D^mu = x^nu T^mu_nu + X . d^mu X, and (2.1) is exactly d_mu D^mu = 0. The canonical trace is *not* zero; it is a total divergence. The improved (Callan-Coleman-Jackiw) tensor Theta_{mu nu} = T_{mu nu} - (1/6)(d_mu d_nu - eta_{mu nu} box)(X.X) has trace T + (1/2) box(X.X) = 0 identically on shell, and D^mu = x^nu Theta^mu_nu up to an identically conserved term.

**The identity, stated correctly.** For *any* conserved tensor, define the virial G = integral x^i T^{0i} d^3x. Then dG/dt = -integral x^i d_j T^{ji} = integral T^{ii} minus a surface term, and T^{ii} = T^{00} + T^mu_mu, so

  E - dG/dt = - integral T^mu_mu d^3x  (+ surface term)   (2.2)

(with signature (+,-,-,-) the right side has the opposite sign, matching the claim's wording). This is the identity the claim needs. But G is "tE minus the Noether dilatation charge" only for the improved tensor: the full Noether charge gives D = G_can - integral X . dX/dt = G_improved, and then

  dD/dt = E - (1/2) surface-integral of grad(X.X) . dS,   integral Theta^mu_mu = 0.   (2.3)

So **as literally stated the claim is degenerate**: with the true Noether charge and no flux at infinity both sides vanish identically (E - dD/dt = 0 = integral of the improved trace). With the canonical tensor the right side is nonzero but then D is the canonical virial, which is not the Noether charge. The two readings differ by the virial term integral X . dX/dt and by a surface term, and the physics is entirely in that surface term.

**Limit (a): periodic, localized solution.** Take the canonical form of (2.2). G is bounded and periodic, so <dG/dt> = 0 and E = -<integral T>. By (2.1), integral T = (1/2) d^2/dt^2 integral (X.X - c0^2) - (1/2) surface-integral grad(X.X).dS; the first term averages to zero, so

  E = (1/2) < surface-integral at infinity of grad(X.X) . dS >.   (2.4)

So the virial theorem does give the total energy, as claimed, and it does follow from the single identity. But (2.4) says more than the claim: **if X.X - c0^2 falls faster than 1/r, then E = 0**, and since E >= 0 the solution is the vacuum. A nonzero-energy periodic lump must carry a time-averaged dilaton tail

  X.X -> c0^2 - E/(2 pi r),  i.e.  rho -> c0 - E/(4 pi c0 r),   (2.5)

(using X.X = rho^2). The dilaton monopole charge of any such object is exactly E/c0, independent of its internal structure. This is the precise content of "rho couples to the trace", and it is the input for sections 4-6. Equivalently, in (2.3) the dilatation charge is *not* conserved for such an object: there is a steady dilatation-current flux X . grad X ~ 1/r^2 through infinity equal to E.

A side consequence: the improved energy differs from the canonical one by the same surface term, E_improved = E - (1/6) surface-integral grad(X.X).dS = (2/3) E for an object with tail (2.5). I checked this against the improved virial theorem including its nonvanishing surface term (-surface-integral x^i Theta^{ji} dS_j = 4 pi a/3 for X.X = c0^2 + a/r, giving E_improved = -4 pi a/3 = (2/3)(-2 pi a)). "The energy" must therefore be specified by tensor whenever dilaton hair is present.

**Limit (b): null wave.** For a plane wave X = X(t - n.x) to solve the nonlinear equation, grad V must vanish along it, so X = rho(t - n.x) times a fixed sign pattern. Then (dX)^2 = 0 and V = 0 pointwise, so the canonical trace vanishes identically; the improved trace vanishes for every solution. For a non-plane massless packet the canonical trace is not pointwise zero; only its integral is, up to (1/2) d^2/dt^2 integral(X.X - c0^2). Limit (b) is a pointwise statement obtained by direct evaluation, and is *consistent with* (2.2) (which then gives dG/dt = E, an escaping packet) rather than *derived from* it.

**Extra assumptions needed.**
1. 3+1 dimensions.
2. Existence of exactly periodic, spatially localized finite-energy solutions. This is not established: static ones are excluded by Derrick's theorem (1964), which is (2.2) with G = 0: integral T^{ii} = -(1/2) integral |grad X|^2 - 3 integral V = 0 forces the vacuum. Time-periodic lumps evade Derrick but generically radiate (Segur-Kruskal 1987), so (2.4) holds exactly only for an idealized breather, and approximately (up to radiation loss over the averaging window) otherwise.
3. Convergence: integral (X.X - c0^2) diverges for the tail (2.5); only its time derivative is used, which is finite when the tail is static.

**Answer to "do both follow from the single identity":** the periodic limit does (from (2.2) with the canonical tensor); the null limit is a separate pointwise fact. The single identity that genuinely unifies them is (2.3)-(2.4): energy = dilatation flux at infinity = c0 times the dilaton charge, which is E for a bound lump and 0 for null radiation.

---

## 3. No-go for ray bending — PROVED for the principal symbol; weaker than stated at finite frequency; Z(phi)F^2 sub-claim REFUTED

**Proof.** L = -(1/2) G_AB(phi) d phi^A . d phi^B - W(phi). Field equations:

  G_AB box phi^B + Gamma_{A,BC} d_mu phi^B d^mu phi^C - W_{,A} = 0,  Gamma_{A,BC} = (1/2)(G_AB,C + G_AC,B - G_BC,A).

Put phi = phi0(x) + chi with phi0 any exact solution, and keep terms linear in chi:

  (P chi)_A = G_AB(phi0) box chi^B + 2 Gamma_{A,BC}(phi0) d^mu phi0^B d_mu chi^C + [G_AB,C box phi0^B + Gamma_{A,BD,C} d phi0^B . d phi0^D - W_{,AC}] chi^C.

This is exact in phi0 (no expansion in background amplitude). Second derivatives of chi appear only in the first term, so the principal symbol is

  sigma_2(P)(x,k) = -G_AB(phi0(x)) eta^{mu nu} k_mu k_nu.

The structural reason: with scalars only, no derivatives in the coefficient functions, and Lorentz invariance, the only symmetric two-index tensor available to contract d chi d chi is eta^{mu nu}. If G is nondegenerate at the background, G^{-1}P has scalar principal part box, the characteristic set is {eta^{mu nu} k_mu k_nu = 0} with multiplicity n, and the Hamiltonian flow of H = eta^{mu nu} k_mu k_nu is dx^mu/ds = 2 eta^{mu nu} k_nu, dk/ds = 0: straight null lines. Standard results: Hormander's propagation of singularities theorem (Duistermaat-Hormander 1972) for operators of real principal type; it applies to systems with scalar principal part (more generally Dencker 1982, systems of real principal type). In WKB form: chi = a e^{iS/eps} gives at leading order G_AB a^B (dS)^2 = 0, hence (dS)^2 = 0, for any background and any polarization.

**How it is weaker than stated.**
- It is a statement about characteristics: wavefronts, singularities and the infinite-frequency limit. The first-order term 2 Gamma d phi0 . d chi enters the transport equation and only parallel-transports the polarization a^A along the straight ray (with the Levi-Civita connection of G pulled back along phi0) and rescales the amplitude. The zeroth-order term is a position-dependent mass matrix mu^2(x); at finite frequency the ray Hamiltonian is k^2 + mu^2(x), and a packet of frequency omega is deflected by approximately (1/(2 omega^2)) integral grad_perp mu^2 dl. So finite-frequency packets of a branch that is massless at infinity do bend inside a background unless a symmetry (e.g. a shift symmetry) keeps mu^2(x) = 0 there. The bending is chromatic, proportional to omega^-2, and vanishes in the geometric-optics limit. "Exactly straight to all orders in background amplitude" is true of the eikonal; "exactly straight" for wave packets is not.
- It needs det G(phi0(x)) != 0 along the ray.
- Staticity of the background is not needed.

**Higher derivatives.** The step that fails is "the coefficient of d chi d chi is G_AB eta^{mu nu}". With, e.g., P(phi, (d phi)^2) or Galileon/DBI terms, Lorentz invariance admits the additional tensor d^mu phi0 d^nu phi0 (and d^mu d^nu phi0), so the symbol becomes a background-dependent effective metric, e.g. P_X eta^{mu nu} + 2 P_XX d^mu phi0 d^nu phi0, and rays bend in a background with gradients. Note the hypothesis must be "at most two derivatives in the Lagrangian with one per field", not "second-order equations": (d phi)^4 gives second-order equations and still evades the theorem.

**Z(phi) F^2: no step fails.** The Maxwell equation is d_mu(Z(phi0) F^{mu nu}) = 0, whose principal part is Z(phi0) d_mu F^{mu nu}; the term (d_mu Z) F^{mu nu} is first order. The gauge-field principal symbol is Z(phi0(x)) (k^2 eta^{mu nu} - k^mu k^nu): the flat light cone, degenerate only in the gauge direction. Physically Z is a medium with epsilon = Z, mu = 1/Z, refractive index sqrt(epsilon mu) = 1; it changes impedance (reflection, amplitude), not the ray. On a background with F0 != 0 the scalar-photon mixing Z'(phi0) chi F0 . f is again first order. Likewise an axion coupling theta(phi) F F~ contributes d theta . F~ (first order, by the Bianchi identity): polarization rotation, no leading-order bending. So the no-go *extends* to Z(phi)F^2; admitting it does not rescue ray bending. To bend photon rays one needs a genuinely higher-derivative operator (disformal d_mu phi d_nu phi F^{mu a} F^nu_a, or F^4 on a field background) or a metric.

---

## 4. Charge of a moving source — charge law and deflection PROVED; the stated consequence for internal speeds REFUTED

**Charge law.** Linearize about the vacuum; a massless direction chi obeys box chi = -J with J = dL_int/d chi a Lorentz scalar density (there is nothing else for a scalar to couple to without derivatives). For a point source with field-dependent mass, S = -integral m(phi) d tau = -integral m(phi) sqrt(1 - v^2) dt, so J = m'(phi) sqrt(1 - v^2) delta^3. For an extended source in rigid motion the same factor arises from Lorentz contraction of the volume. Hence q(v) = q0 sqrt(1 - v^2) = q0/gamma, and the zero-frequency exchange is U = -sum_A q1^A q2^A/(4 pi r) over massless directions (G-orthonormalized).

Two precisions:
- In terms of *rest* charges the two-body factor is sqrt((1 - v1^2)(1 - v2^2)). The claimed factor (1 - v1^2)(1 - v2^2) is correct only when the interaction is written per unit *energy*: for the dilaton, q0 = m/c0 and E = gamma m, so q = E(1 - v^2)/c0, equivalently J = -T^mu_mu/c0 with T^mu_mu = -m sqrt(1-v^2) delta^3 = -E(1 - v^2) delta^3. Then U = -G E1 E2 (1 - v1^2)(1 - v2^2)/r with G = 1/(4 pi c0^2). It vanishes if either source is null. The claim is right in that normalization and should say so.
- "Static" exchange for a moving source means time-integrated (zero-frequency). The instantaneous field of a uniformly moving source is the boosted Coulomb field q0/(4 pi sqrt(gamma^2 (x_par - vt)^2 + x_perp^2)), which is *not* reduced at closest approach; it is shortened in duration by 1/gamma. The 1/gamma appears in impulses and in time averages over bound motion.

**Probe equation of motion (exact).** A body whose mass is M(rho) = M rho/c0 moves on geodesics of g = e^{2 Phi} eta, Phi = ln(rho/c0): d(gamma M(rho) V)/dt = -grad M(rho)/gamma. Writing g_N = -grad Phi and projecting on V gives V.a = (V.g_N)/gamma^2, and then

  a = (1 - v^2) g_N,   (4.1)

isotropically (parallel and transverse alike), exact in v for static Phi.

**Deflection.** Outside the source box rho = 0 exactly (rho along the flat direction is an exact solution), and by (2.5) rho/c0 = 1 - GM/r, G = 1/(4 pi c0^2). Impulse approximation: Delta p_perp = (m/gamma)(1/v) integral GM b (x^2 + b^2)^{-3/2} dx = 2GMm/(gamma b v), p = gamma m v, so

  **model:   theta = (2GM/(b v^2)) (1 - v^2)**
  Newton:  theta = 2GM/(b v^2)
  GR:    theta = (2GM/(b v^2)) (1 + v^2)

(leading order in GM/b). General form: (2GM/(b v^2))(1 + gamma_PPN v^2) with gamma_PPN = -1 here. The model's deflection vanishes as v -> 1, consistent with section 3 (null geodesics of a conformally flat metric are straight). The exterior e^{2Phi} = (1 - GM/r)^2 gives gamma_PPN = -1, beta_PPN = 1/2: Nordstrom's second theory.

**The consequence: refuted for bound bodies.** The argument "charge falls as 1/gamma, inertia grows as gamma, so bodies of equal energy and different internal speeds fall differently" counts only the constituents and omits the stresses that bind them.

- *Active charge.* By (2.4)-(2.5), any stationary (time-periodic, localized) body has dilaton charge exactly E/c0, whatever its internal speeds. Each constituent contributes E_i(1 - v_i^2), and the binding field contributes the rest: -<integral T^mu_mu> = E is the virial theorem (Laue's theorem, 1911: <integral T^{ii}> = 0 for a closed stationary system). This is the classical resolution for Nordstrom's theory (Einstein's hot-gas-in-a-box objection, Laue/Nordstrom 1913).
- *Passive response.* Scale covariance maps a solution about vacuum c0 to a solution about vacuum lambda c0 with all frequencies and the energy multiplied by lambda, and leaves the action, hence all adiabatic invariants, unchanged. So a body that is small compared with the scale of variation of rho and follows adiabatically has M(rho) = M rho/c0 exactly, internal kinetic and binding energy included. Its centre of mass obeys (4.1) with v the centre-of-mass speed only: a = -grad Phi at rest, universally.
- *Illustration.* Light in a perfectly reflecting box: the photons neither source nor feel rho, yet the box's total energy includes E_light proportional to 1/L, and every length of the box scales as 1/rho, so E_light is proportional to rho like everything else. The walls' stress carries the charge and the weight.

Therefore: **two stationary bound bodies of equal total energy and different internal speeds fall identically and source identically. The fractional effect is zero**, not of order v^2, in the exactly scale-invariant theory. (Nordstrom's second theory is known to satisfy even the strong equivalence principle; see Deruelle 2011.)

**Where the effect is real.** For centre-of-mass motion, or for unbound free-streaming matter, (4.1) holds:

  a(v)/a(0) = 1 - v^2 = 1/gamma^2,  fractional deficit exactly v^2,

and the active charge per unit energy is likewise (1 - v^2).

**Does kinetic energy / radiation gravitate?**
- Kinetic energy inside a stationary bound system: yes, fully, via the binding stresses.
- Kinetic energy of unbound matter: partially; weight and charge are E(1 - v^2).
- Unbound null radiation: not at all. It has zero trace, sources no rho, and propagates straight. A body that radiates loses active charge equal to the energy radiated, and the escaped radiation carries none.

---

## 5. Classification — PROVED under a stated normalization

One-particle exchange between conserved sources: massless helicity-2 gives K_2 = T1^{mu nu} T2_{mu nu} - (1/2) T1 T2 (four dimensions); a scalar coupled to the trace gives a multiple of T1 T2. For two static masses T1.T2 = M1 M2 and T1 T2 = M1 M2, so K_2 = (1/2) M1 M2. **Normalize the scalar kernel to the same static value**, K_0 = (1/2) T1 T2. Then

  K_2 + alpha^2 K_0 = T1.T2 - (1/2)(1 - alpha^2) T1 T2,  static value (1/2)(1 + alpha^2) M1 M2.

Dividing by the static value (i.e. absorbing it in the measured G = G*(1 + alpha^2)):

  K-hat = [2/(1 + alpha^2)] T1.T2 + [(alpha^2 - 1)/(1 + alpha^2)] T1 T2 = d T1.T2 + (1 - d) T1 T2,  d = 2/(1 + alpha^2). QED.

The weaker point: with the unnormalized scalar kernel T1 T2 one gets d = 2/(1 + 2 alpha^2). The stated d holds precisely when alpha is the Einstein-frame coupling in the Damour-Esposito-Farese convention (matter coupled to A(phi)^2 g*, alpha = d ln A/d phi, with the scalar normalized so that G_eff = G*(1 + alpha^2)).

**PPN gamma.** In that convention (Damour and Esposito-Farese 1992) gamma_PPN - 1 = -2 alpha^2/(1 + alpha^2), so 1 + gamma_PPN = 2/(1 + alpha^2) = d. Cross-check without the citation: for a static source and a probe of speed v, T1.T2 = M E and T1 T2 = M E (1 - v^2), so K-hat = M E [1 - (1 - d) v^2] = M E [1 + (d - 1) v^2], reproducing the (1 + gamma v^2) of section 4 with gamma = d - 1; for a null probe K-hat = d M E, i.e. light deflection (1 + gamma)/2 of the GR value. In Brans-Dicke language alpha^2 = 1/(2 omega + 3), gamma = (1 + omega)/(2 + omega).

**Pure scalar.** alpha^2 -> infinity: d = 0, gamma_PPN = -1, K-hat = T1 T2. This is Nordstrom's second theory in Einstein-Fokker form (R = 24 pi G T, Weyl tensor = 0), with beta_PPN = 1/2: no light deflection, perihelion advance -1/6 of GR. It is the omega -> -3/2 endpoint of the Brans-Dicke family and is not reached at any finite alpha: massless scalar-tensor theories with a healthy graviton fill d in (0, 2], gamma in (-1, 1], and the field theory under review sits at the excluded endpoint d = 0.

---

## 6. Sign obstruction — PROVED

**Curvature formula.** For g = Omega^2 g-hat in n dimensions, R = Omega^-2 [R-hat - 2(n-1) box ln Omega - (n-2)(n-1) (d ln Omega)^2]. With n = 4, g-hat = eta, and box Omega/Omega = box ln Omega + (d ln Omega)^2:

  R[rho^2 eta] = -6 rho^-3 box rho,  box = eta^{mu nu} d_mu d_nu.

Verified symbolically (Christoffels to Ricci scalar, sympy) for an arbitrary rho(t,x,y,z) in both signatures; the form is signature independent provided box is built with the same eta (flipping the signature flips both R and box). Convention: R^a_{bcd} = d_c Gamma^a_{db} - ..., R_{bd} = R^a_{bad}, spheres have R > 0.

**Relative sign.** sqrt(-g) = rho^4, so

  (1/(16 pi G)) integral sqrt(-g) R = -(6/(16 pi G)) integral rho box rho = +(3/(8 pi G)) integral (d rho)^2,

while the field theory gives the dilaton the healthy action -(1/2) integral (d rho)^2 (positive energy, section 2). The signs are opposite. This is the conformal-factor problem of the Einstein-Hilbert action (Gibbons-Hawking-Perry 1978) read backwards: in GR the conformal mode has the "wrong" sign but is non-propagating because of the constraints; here it is the only gravitational degree of freedom, it propagates, and it has the "right" sign.

**Implication for a metric completion.** Matching -(1/2)(d rho)^2 to an Einstein-Hilbert form requires

  S = -(1/12) integral sqrt(-g) R[g],  i.e.  1/(16 pi G_EH) = -1/12 < 0.

Restricted to g = rho^2 eta (Weyl = 0 imposed as a constraint) this is the Einstein-Fokker action: attractive, positive-energy scalar gravity with gamma = -1. If the constraint is lifted and g is made fully dynamical with the sign fixed by rho, the result is general relativity with negative Newton constant relative to matter: the helicity-2 exchange is repulsive, and the transverse-traceless modes have kinetic term opposite to matter, so gravitational waves carry negative energy (a ghost: no lower bound on the energy, classical runaway when coupled to positive-energy matter). Flipping the overall sign cures the tensor sector but makes rho a ghost. So rho cannot be promoted to the conformal factor of a healthy dynamical metric; this is an obstruction, not a convention. The same fact in section-5 language: the healthy family has d in (0, 2], and d = 0 is reached only as the graviton decouples.

**Alternative: independent metric with xi rho^2 R/2.** S = integral sqrt(-g) [ (xi/2) rho^2 R - (1/2)(d rho)^2 ] + S_m.

- *Scale invariance survives* (globally): rho^2 R has weight 4, so rho -> lambda rho, g -> lambda^-2 g is a symmetry provided there is no bare Einstein-Hilbert term or mass and S_m is itself scale invariant. The Planck mass is induced, M_P^2 = xi rho^2, G = 1/(8 pi xi c0^2). This is Brans-Dicke with phi_BD = 8 pi xi rho^2, omega = 1/(4 xi).
- *rho becomes unsourced* when all matter masses come from rho. The rho equation is box rho + xi rho R + dL_m/d rho = 0; the trace of the metric equation is -xi rho^2 R = T_m - (d rho)^2 - 3 xi box rho^2. Eliminating R:

    (1/2)(1 + 6 xi) box(rho^2) = T_m - rho dL_m/d rho.

  For scale-invariant matter rho dL_m/d rho = T_m (e.g. L_m = -y rho sqrt(1 - v^2) delta^3 gives both sides equal to -m delta^3/gamma), so box(rho^2) = 0: rho^2 is a free field with no matter source. Equivalently, in the Einstein frame g~ = (xi rho^2/M^2) g all masses are the constants y M/sqrt(xi), and the dilaton sigma ~ ln rho is a minimally coupled massless field with a shift symmetry. (Garcia-Bellido, Rubio, Shaposhnikov, Zenhausern 2011; Ferreira, Hill, Ross 2017, "no fifth force".)
- *Result:* gravity is pure helicity-2: alpha = 0, **d = 2, gamma_PPN = 1**, light deflection 4GM/b. The price is that rho no longer mediates anything: the E = c0 Q coupling of section 2 is cancelled exactly by the curvature coupling (the xi term supplies the improvement term that removes the trace source), and the scalar-gravity mechanism of sections 2-4 is replaced by, not completed into, the tensor one. A metric with its own dynamics has been added by hand.
- If instead matter masses are rho-independent (scale invariance explicitly broken), rho is sourced, box rho^2 = 2 T_m/(1 + 6 xi), and gamma_PPN = (1 + omega)/(2 + omega) = (1 + 4 xi)/(1 + 8 xi), d = (2 + 12 xi)/(1 + 8 xi), so 1/2 < gamma < 1 and 3/2 < d < 2 for xi > 0.
- Consistency with the obstruction: xi = -1/6 is the conformally coupled case, where -(1/12) rho^2 R - (1/2)(d rho)^2 = -(1/12) sqrt(-g~) R[rho^2 g]: precisely the negative-G completion above, with rho pure Weyl gauge. Healthy gravity needs xi > 0.

---

## Summary

1. Proved. Group, equivalence, 5-fold multiplicity and m2^2 = (5 - sqrt 5)/16 are exact. New: m1^2 = (15 - sqrt 5 - sqrt(70 + 2 sqrt 5))/32. Correction: the m2 level is 16-fold in the full spectrum because it coincides exactly with the first cell-momentum level of the r = 0 branch.
2. Proved under extra assumptions, after correction. As stated the identity is 0 = 0 for the true Noether charge; the useful form is the virial identity for the canonical tensor plus a surface term, which yields E = c0 x (dilaton charge) for any periodic lump. The existence of such lumps is assumed, not shown.
3. Proved for the principal symbol; not exact at finite frequency (chromatic omega^-2 bending from the effective mass term). Higher derivatives break it via the tensor d phi0 d phi0; Z(phi)F^2 does not break it.
4. Charge law and deflection theta = 2GM(1 - v^2)/(b v^2) proved. The equivalence-principle "consequence" is refuted for bound bodies (effect zero); it is exactly v^2 only for centre-of-mass or unbound motion; null radiation does not gravitate.
5. Proved with the scalar kernel normalized to the same Newtonian limit; pure scalar = Nordstrom (gamma = -1, beta = 1/2), the unattained endpoint d = 0.
6. Proved. R = -6 rho^-3 box rho; signs opposite; metric completion needs G < 0 with negative-energy gravitons; the xi rho^2 R route keeps scale invariance and gives d = 2, gamma = 1, but with rho decoupled.
