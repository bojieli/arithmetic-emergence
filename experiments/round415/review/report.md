# Audit of the Lorentz / dilaton / scalar-gravity chain, and four further claims

Round 415 review. Written by the round415 reviewer; saved by the coordinator because the agent's own write was blocked.
Pure theory plus small CPU checks on the Mac; no GPU was used and none was taken.
Status labels: **proved** (algebra in the model's own equations), **verified** (numerical, script named),
**refuted**, **conjecture**, **convention** (true but not an invariant), **vacuous** (true but empty).
Scripts in this directory; outputs are the matching `.txt` files. Everything here is classical.

Inputs read: round407/BRIEF.md; round413/structure; round416/floor; round404/geometry; round405/mass;
round406/{audit,lift,matter}+instability.md; round402/angular; round401/beams; round379/audit;
round396/dimension/{bound,review,protocol}.md; round398/boost/{gpu.py,ops.cu,refine.py,report.md,
protocol.md,results.txt}; round393/refine/audit.md; round395/local; round397/local; article 14,20,21,23,25,26,27,28.

---

# PART 1 — the chain

## 1.1 (i) The smooth limit is Lorentz invariant, the twist entering only through V — **proved, with two scope conditions**

Confirmed. `L = -⟨∂X·∂X⟩/2 - V(X)` with `η = diag(-1,1,1,1)` is a Poincaré-invariant multi-scalar
Lagrangian provided three things, all of which R404 establishes:

1. **One common speed for all 625 components.** `G_h = -Δ + O(h⁴)` on every component with the same
   coefficient, time derivative canonical, so the kinetic form is `-½ η^{μν} δ_{AB} ∂_μX^A ∂_νX^B` with
   `δ_AB` the positive-definite cell average.
2. **Isotropy.** The twist singles out the `w` axis microscopically (R413 1.6), but `M_h` contributes no
   spatial derivative until high order, so the limiting principal part is the isotropic `□`. Verified in
   exact integer arithmetic (`symbols.py`): `Σ_j C_j d_j^m/5⁷ = 0` for `m = 2,4,6`, `= -3 725 568` at `m = 8`.
   **Correction to R404.** "M_h on smooth envelopes gives M₀+O(h⁷)" understates it: the first non-vanishing
   spatial correction is `O(h⁸∂⁸)`, and `[M_h,x]` — what the boost diagnostics use — is `O(h⁸∂⁷)`. R401 and
   R413 2.4 already use the eighth power; R404's "Limiting equations" should be brought into line.
3. **V has no derivatives.** `V = ⟨X²M₀X²⟩/8` is algebraic; the twist enters only through which cell
   components `M₀` connects. Correct as stated.

Two scope conditions the chain must carry:
- The limit is also classically scale invariant (V homogeneous of degree 4 at D=4), hence classically
  conformal with the improved stress tensor. Not a bonus: see 2.4 and 1.5.
- R404's convergence argument is **conditional** — bounded derivatives through order seven, fixed periodic
  box, finite time, no uniform-in-time estimate, nothing near a singularity. "The continuum theory is exactly
  Lorentz invariant" is a theorem about the limit object; "the lattice runs are described by it" is a
  hypothesis each experiment must certify. Steps (ii) and (iv) lean on the second reading and must say so.

## 1.2 (ii) Universal relativistic time is a theorem of the continuum theory — **proved in a corrected form; the stated version is wrong in two places**

**What is true, and is stronger than stated.** The boost of a solution is a solution. So for every localized
solution `X(t,x)` there is a solution `X(Λ⁻¹(t,x))`, whose entire internal history at the comoving point is
the original history reparametrised by `t → t/γ`. No periodicity is needed: *every* covariantly defined
internal timescale — a period, a quasi-period, a spectral peak, a first-passage time, a correlation time — is
dilated by exactly the same `γ = 1/√(1-v²)`, independent of mechanism, orientation, amplitude and
composition. Universality is the same one-line argument, because `γ` does not know which clock it acted on.

**Error 1 — the stated version is vacuous where applied.** "Any localized solution has a boosted counterpart
whose internal *period* is dilated" is empty for periods: R406/audit proves no exactly periodic localized
solution with a finite frequency list exists (continuum, and at every lattice spacing). State it for solution
*histories* or it has no instances.

**Error 2 — the dichotomy is incomplete and the parenthetical misuses R406/audit.** The complete list of why
a measured ratio can differ from `√(1-v²)`: (a) finite h; (b) finite dt; (c) finite box and periodic images;
(d) the prepared moving state is not the boost of the prepared rest state; (e) the measured quantity is not a
covariant internal timescale — R393–397 show this bites: phase read along the oscillation path vs the energy
path vs a local-core path moves the answer by 0.24–0.47 percentage points, i.e. by more than the effect;
(f) the configuration is outside R404's conditional hypotheses. Only (a) and (d) appear in the brief.
And R406/audit does **not** prove the hand-made packets are non-stationary: it excludes localized stationary
solutions with a *finite frequency list*. An infinite-harmonic periodic solution is not excluded, and
R406/lift exhibits *exact* rotating solutions once the counter rule is revised (stable at b = 1, 1.2;
linearly unstable in a y-dependent direction at b ≥ 1.6, rates 0.0155/0.0310/0.0418, confirmed nonlinearly).

**The decisive quantitative point the chain does not make.** The clock discrepancies of R393–397
(0.150–0.481 percentage points) were measured at `h = 1` and `h = 540/700 = 0.771`. At those spacings the
*evolution operator's own* boost-closure defect is 7.97% and, by the fitted `a h⁴` law of 1.3, about 2.8%.
The lattice's Lorentz-violation budget at the spacings used is therefore **6 to 40 times larger than the
discrepancy being discussed**. Nothing about the continuum theory can be read off those runs either way.
That comparison is worth more than all the measurement-convention arguments in article section 25.

## 1.3 (iii) The nested boost residual — **identified; the box-12 sequence fully accounted for; the published amplitude is convention dependent**

### 1.3a Which identity it is — **proved**

In `round398/boost/gpu.py` the three statistics are, in the notation of `refine.py`
(`Kg = grad(x)`, `Lg = grad(w)`, `Hg = grad(1)`):

| statistic | expression | identity |
|---|---|---|
| `abs((KH-P)/P0)` | `∫ p A − P_x` | `{K_x, H} = P_x` |
| `abs((KL-J)/J0)` | `∫ p (wA − xB) − J` | `{K_x, K_w} = J_{xw}` |
| `abs((C+K)/K0)` | `{{K_x,K_w},K_x} + K_w` | `{{K_x,K_w},K_x} = −K_w` |

with `K_x = Σ x_i e_i`, `δK_x/δq = x f + A`, `δK_x/δp = x p`, `2A = (1+q)[M_h,x]F + [G_h,x]q`
(`B` the `w` counterpart). Verified numerically in `brackets.py`:

- `{K_x,K_w} = ∫p(wA − xB)` is an **exact identity of the bracket**, not an approximation; the rotation
  statistic therefore measures only the error of `A, B` against `−∂_xq, −∂_wq` plus the spectral `J`.
- In the continuum `A → −∂_xq` because `[G_h,x] → −2∂_x` is finite while `[M_h,x] = O(h⁸∂⁷)` by the
  vanishing moments. Hence both `{K_x,H} = P_x` and `{K_x,K_w} = J` converge at the `O(h⁴)` rate of the
  fourth-order `G` stencil — exactly the measured 4.00.
- `{K_x,P_x} = +E` and `{K_x,P_w} = 0` hold on the lattice to **7.3e-14** and **4.4e-17** when the field does
  not touch the periodic cut (`brackets.py` A). These are the auxiliary identities that make the nested
  relation covariant; they are also an excellent seam monitor (1.3c).

**Continuum limit exactly zero for this configuration?** Yes, unconditionally: the identity is the Lorentz
algebra of the limit theory, which 1.1 establishes for any smooth field, and it does not require the
configuration to be a solution — all three are instantaneous phase-space identities. Any nonzero residual is
a lattice or convention effect by construction.

**Why the nested one can misbehave while the other two do not.** Two structural differences, *not* the one in
the coordinator's note:
1. It carries **two** powers of position (`X f · rot` with `rot = wA − xB`, and `dA ∝ δq = x p`); rotation
   carries one, momentum none.
2. It is the derivative of the rotation **residual** along the boost flow, because the code differentiates the
   *expression* `∫p(wA−xB)`, not `J`. It inherits the rotation defect with an extra lever arm.

> **Error.** "The boost charge is the only one of the three diagnostics weighted by absolute position" is
> false: `∫p(wA−xB)` and `J = ∫(wT^{0x} − xT^{0w})` are both linearly position weighted. The right
> distinction is "two powers of position" and "differentiates a residual".

### 1.3b The box-12 sequence is `|a h⁴ − b h⁻³|` — **verified, `fit_boost.py`**

The coordinator's revised reading (box 18 clean, box 12 not converged) is **confirmed, and quantified**.
Box 18 is a clean power law: exponent 3.9973 over h = 1/16, 1/20, 1/24 and 3.979 over h = 1/2 … 1/24, with
`a = 0.11738`. The *same* `a` then accounts for every box-12 point once one `h⁻³` contaminant is added:

| h | `a h⁴` | box-18 meas | box-12 meas | `b = (r₁₂ + a h⁴)h³` |
|---|---:|---:|---:|---:|
| 1/16 | 1.7911e-6 | 1.790e-6 | 7.997e-7 | 6.325e-10 |
| 1/20 | 7.3364e-7 | 7.3375e-7 | 4.617e-6 | 6.688e-10 |
| 1/24 | 3.5380e-7 | 3.5396e-7 | 8.560e-6 | 6.448e-10 |
| 1/32 | 1.1194e-7 | — | 2.125e-5 | 6.519e-10 |

`b = 6.495e-10`, constant to **±2.8%** across a 64× range in `h⁻³`. The two-term model reproduces all seven
box-12 spacings (h = 1/2 … 1/32) to between 0.4% and 8.7%. Independently, the same `b` predicts the
box-12 minus box-18 *gap* at coarse spacings where no fitting was done: 3.33e-7 predicted vs 3.12e-7 measured
at h = 1/8, and 4.16e-8 vs 4.69e-8 at h = 1/4. The sharp minimum at h = 1/16 is the crossing of two terms
whose leading errors have opposite sign — confirmed by the sign of the box gap (box 12 < box 18 at h = 1/8).

### 1.3c What the contaminant is — **verified, `seam.py`**

The lattice position array `x_i = (i − N/2)h` is a **sawtooth**: single valued, but discontinuous across the
periodic cut. Both `refine.py` (np.roll against a non-periodic `x` array) and `ops.cu`
(`wrap(r+sign*D,n)-r`) evaluate `[M_h,x]` and `[G_h,x]` with a displacement of `−(L − d_j h)` on bonds that
cross the cut. `[G_h,x]` carries `1/h²`, so `A` and `B` acquire a spike `≈ 0.027 L|q|/h²` on a strip of
stencil width ≤ 16h at the cut; `C` is quadratic in that spike and carries two further powers of position.
Counting strip sites gives a contribution to the normalized residual scaling as `(L³/R²)(q_cut²/⟨e⟩)h⁻³` —
**the observed power**.

Controlled experiment (`seam.py`, R = 8, CPU, t = 0): zeroing the field on a 20-site strip at the cut, where
it is ~1e-8 of its peak, isolates the cut contribution. With the cut moved closer (box = 8R) the sequence
becomes **non-monotonic in exactly the observed way** — 2.11e-2, 1.58e-3, 6.23e-4, 4.81e-3 at
h = 1/2, 1/4, 1/8, 1/16 — and the isolated cut part grows as `h^-3.26` over the three finest spacings,
dominating the raw residual (3.435e-2 of 3.446e-2) at h = 1/16. At box = 12R the cut part is ~1e-11. Moving
the cut *through* the field (`brackets.py` C, an exact lattice symmetry by a roll of 5 sites) raises the
nested residual to 4.0e2 and breaks all three diagnostics.

Field amplitude at the cut, R390 profile: **7.1e-8** at box 12R, **5.6e-17** at box 18R, **5.4e-30** at
box 24R. The effect goes as the square, so box 18 is suppressed by ~1e-21 relative to box 12 — which is why
box 18 is clean, and which predicts that box 24 must agree with box 18 to the same five digits the momentum
residual does.

> **Open discrepancy, flagged.** The reported box-24 control at h = 1/16, t = 32 (1.045e-6 against box 18's
> 4.288e-7) contradicts both this account *and* the coordinator's. At box 24, h = 1/16 the grid is n = 12290,
> so `n²·5 = 7.6e8` and `6N = 4.5e9 > 2³¹` — **exactly the reduction overflow R416 had to patch**. Check that
> the box-24 run uses `gpu416.py`'s row-by-row reduction before that number is used for anything.

> **Error in R416.** Its table is labelled box 12 throughout, but the h = 1/8 entry 2.851e-5 is R398's
> *box-18* value; R398's box-12 t = 64 value is 2.8199e-5. The ratios are quoted to four digits, so this
> matters. (Separately the h = 1/16 entry 7.997e-7 is the t = 64 value while R398 reports the peak 8.1407e-7;
> R416's header says t = 64, so that one is consistent, but the mixture should be stated.)

> **Error in R416's exclusion list.** "Boundary" was excluded using the edge power fraction
> `Σ_edge(q²+p²)/Σ(q²+p²)` = 4e-9 in both boxes. That diagnostic cannot see this effect, because the cut term
> carries a factor `L/h²` per commutator the power fraction does not. The sensitive monitor is
> `|{K_x,P_x}/E − 1|`: 7e-14 when the cut is clean, 1.2e-6 when the tail just begins to reach it, 5.3 when the
> field sits on it (`brackets.py`). Add it to the diagnostic set.

### 1.3d Origin dependence, normalization, and what may be compared — **proved + verified, `origin.py`**

**Form covariance.** Under `x → x + a`: `K_x → K_x + a_xE`, `K_w → K_w + a_wE`, `J → J + a_wP_x − a_xP_w`.
Using `{K_x,H} = P_x`, `{K_x,P_x} = E`, `{K_x,P_w} = 0`, `{J,H} = 0`:

    {K'_x, K'_w} = J'              (exactly)
    {{K'_x,K'_w},K'_x} = -K'_w     (exactly)

so in the continuum the identity is **exactly origin independent**, and the worry that the shift "does not
leave the bracket identity form invariant" is unfounded as stated — `{K,E} = P` is precisely what makes it
work. (It is not form invariant under a shift applied to `K` alone, which is what the note describes.)

**At finite h the residual is not origin independent.** Because `grad(t)` and `hess(t,·)` are linear in `t`,
the exact lattice decomposition is

    eps(a) = eps(0) + a[ {R,H} + ({Px~ - Pw~, Kx} + E) ] + a^2 {Px~ - Pw~, H},  R={Kx,Kw}, Px~=int p A

i.e. the origin dependence is the shift distance times *other* symmetry defects: the non-conservation of
angular momentum and the defect of `{P,K} = E`. `origin.py` verifies this to **7.3e-15**: measured slope
3.78631e-2 against `{R,H} = −7.652e-5` plus `{P̃−P̃,K}+E = 3.79396e-2`.

**Consequences, not cosmetic.**
- Normalizing by `K0 = |Σ w e| = E·(energy centroid in w)` normalizes by an **origin-dependent** quantity:
  `K0 → K0 + a_wE`. Put the origin at the field's own centre of energy and `K0 = 0` and the statistic
  diverges; put it far away and `eps/K_w → |c|/E`, a constant of the order of the *momentum* residual. The
  normalized nested residual interpolates, as a function of a free convention, between the published figure
  and roughly the momentum residual.
- Quantitatively, at the R398 box-12 geometry the measured slope is about 2.6 E times the momentum residual;
  with the momentum residual 8.7e-6 at h = 1/16 and a `w` centroid of order 0.3R, a shift of one box
  half-width changes the normalized residual by order **1e-4 to 1e-5**, i.e. 25 to 400 times the quoted
  8.0e-7 (box 12) or 1.79e-6 (box 18). The coefficient 2.6 was measured at one coarse configuration, so this
  is an estimate; the exact number is one cheap re-run of `gpu.py` with `x → x+a` (experiment X4).
- The three residuals are divided by three different quantities (`E·lever arm`, `J`, `P`). Their relative
  sizes carry **no** information about which identity the lattice satisfies better. In particular the nested
  residual being the smallest of the three in box 12 at h = 1/16 is a statement about `|K_w(0)|` being the
  largest denominator, not about third-order Lorentz closure.

**The defensible claim.** Comparing the residual *across spacings at fixed geometry and fixed origin* is
legitimate, and the exponent it returns is convention independent — every origin gives an `h⁴` sequence, only
the amplitude moves. Comparing *magnitudes across boxes* is not a comparison of symmetry breaking, and quoting
the absolute value (0.000179%) as a measure of how much Lorentz invariance is violated is **convention**, not
measurement. The box must be converged before the spacing: certify by box-independence of the residual itself
(as is already done for rotation and momentum, five digits) and by `|{K_x,P_x}/E − 1| < 1e-12`.

**Convergence evidence, stated correctly:** four spacings (h = 1/16, 1/20, 1/24, 1/32) for rotation and
momentum, exponent 4.00; **three** spacings (h = 1/16, 1/20, 1/24) for the nested boost in the converged box
18, consecutive ratios 2.440 and 2.073 against 2.4414 and 2.0736, compounded 5.057 against 5.0625; plus four
coarser box-18 points falling by about 16 per halving. Caveat to be carried: the boost diagnostic has a
periodic-cut contribution growing as `h⁻³`, so its box must be certified converged before its spacing, and
its absolute magnitude is origin dependent.

**An origin-free boost diagnostic** (requested): experiment X4. (a) the conserved boost charge as uniform
motion of the energy centroid, `ζ(t) = |X̄(t) − X̄(0) − (P/E)t|/R` with `X̄ = K/E`, origin independent because
it is a difference of centroids; (b) the Wigner rotation read off the **second central moments** of the energy
density after two small boost flows applied in both orders, compared with `ξ_xξ_w`. Both are dimensionless,
box independent, and are the physical content of `{{K_x,K_w},K_x} = −K_w` without lever arm or normalizer.

## 1.4 (iv) The correct claim about universal relativistic time

> In the model's smooth limit (R404) the field theory is an exactly Poincaré-invariant theory of 625 scalars
> with a quartic potential. In that theory, time dilation by the universal factor `1/√(1-v²)` is a theorem,
> not an experimental question: the Lorentz transform of a solution is a solution, so every localized solution
> has a boosted counterpart whose entire internal history is the Lorentz transform of the original, and
> therefore every covariantly defined internal timescale of every mechanism — not only a period — is dilated
> by the same factor. Universality across clock species, orientation, amplitude and composition follows from
> the same line.
>
> Three things remain open, and they are what rounds 393–397 and 398/416 actually probe. First, the
> convergence of the lattice to that limit is conditional (bounded high derivatives, finite time, no
> uniform-in-time bound), so each experiment must certify that it lies inside those hypotheses. Second, at
> finite spacing the lattice is not Lorentz invariant: its boost-closure defect falls as `h⁴`, measured over
> three to four spacings, but is 7.97% at `h = 1` and about 2.8% at `h = 0.77` — the spacings at which the
> clock experiments were run, where it exceeds the 0.15–0.48 percentage-point discrepancies by a factor of 6
> to 40. Those discrepancies are therefore consistent with discretization and carry no information about the
> limit. Third, and independently, a numerically prepared moving packet is not the boost of the prepared rest
> packet, and in the original rule there is no exactly periodic localized state with a finite frequency list
> to boost at all (R406/audit). Settling the question requires boosting an exact stationary state — which the
> revised counter rule of R406/lift supplies, at charges where it is stable — and measuring the rate ratio as
> a function of spacing.

That is the honest replacement: *proved in the continuum, not yet measured on the lattice, and the existing
measurements are below the lattice's own symmetry-violation floor.*

## 1.5 (v) Conformal coupling and the h⁸ falloff — **the premise's reasoning is wrong, the conclusion right; the β formula has an error**

**The stated reasoning is not the right one.** "Null geodesics are conformally invariant, so a *conformally
coupled* massless wave cannot be deflected" conflates two things. Ray bending depends only on the principal
symbol. In `g = ρ²η` the inverse metric is `ρ⁻²η^{μν}`, whose null cones coincide with `η`'s at every point,
so *any* wave whose characteristics are those of `g` travels on straight lines in the flat coordinates —
conformally coupled or not. Conformal coupling (`ξ = 1/6`) concerns subleading amplitude-level terms and is
**neither necessary nor sufficient** for the geodesic statement. R413 3.1 states the correct version ("the
principal part of any wave equation on any background is `G_AB η^{μν}∂_μ∂_ν`"), and it is stronger, because
it does not need the conformal-metric rewriting at all.

**Is the massless sector conformally coupled? Yes — and it is the gravitational field, not light.**
The unique massless mode is `ρ` (R413 2.1: one zero mode, next eigenvalue `m₁²`). R413 4.5(a) is exactly the
statement of conformal coupling: `R[ρ²η] = -6ρ⁻³□ρ`, so the radial action `-½(∂ρ)²` equals `-√(-g)R(g)/12`,
the `ξ = 1/6` conformal structure written in terms of the Weyl compensator — with the **opposite sign** to
Einstein–Hilbert, which is why completing it by Weyl covariance gives negative `G` and ghosts. So: genuinely
conformally coupled, and that is exactly the no-go, not a loophole.

**The scope point the chain omits.** Because the massless sector *is* `ρ`, the "light-like waves" of R401 and
the "beams" of article section 20 are long-wavelength dilaton waves — the scalar graviton itself. They are not
a matter light sector. "Light does not bend" overstates what was measured: what was measured is that the
gravitational scalar does not refract itself. The model has **no massless matter sector at all**, so it has
nothing to lens. That is a sharper statement of the obstruction than the no-go, and the article should make
it, because an extension must add a massless matter field as well as a helicity-2 one.

**R401's h⁸ against R413's β — consistent, but the formula as written is wrong** (`symbols.py`).
Reconstructing the symbols from `refine.py` reproduces R413 2.4's static response exactly (1.009042,
1.000658, 1.000043 at k = 0.2, 0.1, 0.05 against R413's 1.0090, 1.00066, 1.000043), so the operators match.
Then:
- `G_h(k) = Gsym(kh)/h² → k²` — the `1/h²` is in `G`.
- `M_h(k) = Msym(kh) → 23.1(kh)⁸` — **no** `1/h²`. The exact coefficient per axis is
  `2Σ_j C_j d_j⁸/(5⁷·8!·8) = 7 451 136/322 560 = 231/10 = 23.1` exactly; R413's numerical 23.06 is a finite-k
  estimate, 0.17% low (the symbol ratio reads 18.80, 21.94, 22.81, 23.03 at κ = 0.2, 0.1, 0.05, 0.025).
- Hence `β = M_h/G_h = 23.1 k⁶h⁸ = 23.1(kh)⁶·h²`.

> **Error in R413 2.4 and article section 26.** `β(k) = 23.06(kh)⁶` is missing a factor `h²` and is correct
> only at `h = 1`. Both statements it combines are right at their own fixed variable: at fixed physical `k`,
> `β ∝ h⁸` (R401's measured halving exponents 7.77, 7.94, 7.98 — confirmed here analytically); at fixed
> spacing, `β ∝ k⁶`, which is R401's own footnote. The correct single formula is `β = 23.1 k⁶h⁸`.

So R401's h⁸ falloff is fully consistent with R413, with the clean interpretation given in 2.1: it is the
lattice's violation of the exact flat direction.

---

# PART 2 — four further claims

## 2.1 One identity covers R405's `M_grav = E − dD/dt` and R401's near-zero sourcing — **proved, with a necessary correction to the wording**

**The identity.** The source of the long-range mode is the trace of the matter stress tensor in the emergent
metric. From R404, `□ρ = ρK + 4ρ³V(n)` and `T = -K/ρ² - 4V(n)`, so `□ρ = -ρ³T`; reading the static tail
`ρ = 1 - Q/(4πr)` gives

    Q = - ∫ rho^3 T_matter d^3x        (time averaged)

the Nordström source. Both limits follow:

**(a) Bound periodic object → rest energy.** The tensor virial theorem gives
`∫T^{ij}d³x = ½ d²/dt² ∫T^{00}x^ix^j d³x`, whose time average vanishes for any bounded (periodic or merely
non-dispersing) object. Writing `-T^μ_μ = ρ_E - 3p`, the pressure integral drops out and `Q = ∫ρ_E = M_rest`,
including binding. This is exactly R405's `E_total = Q + dD_R/dt` with the time-averaged `dD_R/dt → 0`; the
two are the same statement, since R405's `d∫x·j/dt = ∫trΠ − ∮RΠ_rr` *is* the virial theorem and
`D_R = tE −` (Noether dilatation charge) per R413 2.2. The reconciliation of the two bookkeepings is that the
dilaton's own trace contribution appears in R405 as the surface term `∮⟨X ∂_rX⟩`, the Goldstone flux — on the
left-hand side in the Nordström split, not in the source.

**(b) Null wave → nothing.** For a massless field `T^μ_μ = ρ_E - 3p = 0`, so `Q = 0` exactly. In this model
the massless branch is `ρ` itself and it is even simpler: along the exact flat direction (all `X_i` equal)
`V ≡ 0` and `grad V ≡ 0`, so `□s = 0` is free and a wave packet of `s` leaves no static tail at all. R401's
measured residue is then precisely the **lattice's violation of the flat direction**: at spacing `h` the
branch is `ω² = k² + 23.1(kh)⁸`, so the massless mode acquires an effective self-coupling of relative size
`23.1 k⁶h⁸` and sources at that order. Same number as 1.5; explains R401's `h^7.77, h^7.94, h^7.98` and why
the massive signals stayed at 0.995–0.996.

> **Correction, not pedantic.** "Active gravitational charge equals the time-averaged trace of the stress
> tensor" must say *which* trace. The model is classically scale invariant, so the **improved** stress tensor
> is identically traceless: `Θ^μ_μ = T^μ_μ + ½□⟨X²⟩ = 0`, using Euler's identity `⟨X·grad V⟩ = 4V` (R413 2.1
> verified this to 0.0). Read with the improved trace the claim says `M = 0`. Read with the full canonical
> trace it says `M = -∫(|X_t|² - |∇X|² - 4V)`, right but including the dilaton's own contribution. The claim
> is correct only for the **matter (angular-sector) trace in the `g = ρ²η` frame**, which is what sources `ρ`.
> Fix the wording in R413 2.2 and in the article.

Scope: both limits are time-averaged and conditional on non-dispersal. R405 measured 0.9588 and 0.9685 of
`E₀`, closing only after subtracting 4.19% and 3.20% scalar radiation, with a worst `Q` vs `M_R` difference
of 1.107% over half-windows — neither an instantaneous equality nor pure scalar emission is supported, and
the identity is a statement about averages with radiation accounted.

## 2.2 Deflection law from `q(v) = q(0)√(1-v²)` — **proved, verified three ways (`deflect.py`)**

Matter is minimally coupled to `g = ρ²η`, so a probe of `g`-frame rest mass `m` has
`S = -m∫ρ ds = -m∫ρ(r)√(1-v²)dt`, giving

    dp/dt = -(m/gamma) grad rho,   p = m gamma v

— the probe's **passive** charge is `m/γ`, the same `1/γ` R413 3.2 proves for the active charge. With a static
source `ρ = 1 - A/r`, `A = G q_source`, `G = 1/(4πρ₀²)`, the orbit equation in `u = 1/r` is exactly Keplerian,
`(du/dφ)² = E_eff + Bu - Cu²` with `E_eff = (ε²-m²)/ℓ²`, `B = 2m²A/ℓ²`, `C = 1 + m²A²/ℓ²`, `ε = mγ`,
`ℓ = mγbv`. The deflection is `α = 2arccos(-1/e)/√C - π`, `e² = 1 + 4CE_eff/B²`, and to first order in `A/b`:

    alpha = (2 G M / b)(1/v^2 - 1) = 2 G M (1-v^2)/(b v^2)

Verified by closed-form orbit, direct ODE integration of the force law, and the impulse approximation,
agreeing to six digits at `A/b = 1e-6` (`deflect.txt`).

| | deflection | v → 1 | v → 0 |
|---|---|---|---|
| Newton (point mass) | `(2GM/b)(1/v²)` | `2GM/b` | `2GM/(bv²)` |
| General relativity | `(2GM/b)(1/v² + 1)` | `4GM/b` | `2GM/(bv²)` |
| **This model** | `(2GM/b)(1/v² − 1)` | **0** | `2GM/(bv²)` |

The PPN form is `(2GM/b)(1/v² + γ_PPN)`, so the model has `γ_PPN = -1` exactly — independent confirmation of
R413 4.5 / Deruelle. Ratio to GR is `(1-v²)/(1+v²)`: 0.9998 at v = 0.01, 0.600 at v = 0.5, 0.105 at v = 0.9,
0 at v = 1. The model is **always weaker than Newton** and never stronger.

**Stated exactly, including a moving source.** With `q(v) = q(0)√(1-v²)` and `q(0) = M_rest`, a source whose
*total energy* is `M` moving at speed `V` has `q = M_rest/γ_V = M/γ_V²`. So

    alpha = ( M_rest / (2 pi rho0^2 b) ) (1 - v^2)/(v^2 gamma_V)

with `v` the probe speed, `V` the source speed, `ρ₀` the vacuum dilaton. No free parameter:
`G = 1/(4πρ₀²) = 1/(4π)` at `ρ₀ = 1` (R413 2.3). Second order in `A/b` gives the apsidal factor `1/√C < 1`,
i.e. a **retrograde** perihelion shift, consistent with Nordström's `-1/6` of GR.

## 2.3 Equivalence-principle failure at relativistic speeds — **proved; the stated size is off by one power of γ**

> **Error in the claim as given.** "Active charge falls as `1/γ` while passive mass rises as `γ`" mixes two
> notions. The *passive gravitational charge* also falls as `1/γ` — it equals the active charge, so the
> equality of active and passive gravitational charge **survives**. What rises as `γ` is the **inertia**. The
> violated statement is the proportionality of gravitational charge to inertia, and the ratio is `1/γ²`.

**Predicted size.** From `dp/dt = -(m/γ)∇ρ` with `p = mγv`:

    a_perp     = -(1-v^2)    grad_perp rho      (transverse fall)
    a_parallel = -(1-v^2)^2  grad_par  rho      (longitudinal fall, inertia m gamma^3)

so the fractional deficit against the Newtonian acceleration is `v²` transverse and `2v²` longitudinal, and
the deflection deficit against Newton is also `v²`. Numbers: `v = 1e-4` (Earth's orbital speed) → 1e-8;
`v = 1e-3` (binary pulsar) → 1e-6; `v = 0.1` → 1%; `v = 1` → total.

**What measurement detects it.**
1. **Light deflection and Shapiro delay** (`v = 1`): effect is 100%, model predicts zero. Cassini gives
   `γ_PPN - 1 = (2.1 ± 2.3)e-5` against the model's `-2`. Refuted by ~10⁵σ; needs no new experiment.
2. **Perihelion precession:** `-1/6` of GR, wrong sign; Mercury measures `+1`.
3. **Nordtvedt / LLR and Eötvös tests of internal energy:** composition dependence at the binding-fraction
   level, ~1e-3, against an LLR bound of ~1e-13.
4. In the model's own simulations: experiment X2 — the far-field charge of a packet launched at speed `v`
   must fall as `√(1-v²)`, an 8.4% effect at `v = 0.4`, far above the numerical floor.

**Does kinetic energy gravitate? Does radiation? — No.** The active charge density is `ρ_E - 3p`, so:
- **Free radiation:** `p = ρ_E/3` exactly, charge density zero. Unbound radiation **does not gravitate at all**.
- **A hot gas:** charge `= Σ_i m_i/γ_i < Σ_i m_i < E`. A hot system gravitates **less than its rest-mass sum**
  and much less than its energy; heating a box at fixed particle content *decreases* its active charge even
  though its energy rises. Ultrarelativistically the charge goes to zero.
- **A bound object** is the exception that makes the model look normal at low speed: `∫p dV = 0` by the virial
  theorem, so `Q = M_rest` including binding (2.1). The equivalence principle is recovered exactly in the
  static, bound, slow limit and fails everywhere else.

With 2.2 this is the complete statement of why the model is not gravity as observed: the attraction R405 and
article section 26 measure is, in R413 4.0's classification (`d = 1 + γ_PPN`, `d = 0` here), the component
that must be nearly absent in our world — Cassini requires `α² ≲ 1e-5`, and this model is `α² = ∞`.

## 2.4 What D = 4 scale invariance buys — **partly real, partly empty; the link to R396 is empty**

**What it buys (real).**
1. **The single emergent metric.** A conformal metric `Ω²η` absorbing the whole angular action with no
   explicit radial couplings needs `Ω^{D-2} = ρ²` and `Ω^D = ρ⁴`, hence `Ω = ρ` and `D = 4` (R404). Without
   marginality there is no one metric and no `R = 6T`. This is the load-bearing use.
2. **Tracelessness, hence the source rule.** Marginality makes the improved stress tensor traceless, which
   makes the source of `ρ` the matter trace, which is claim 2.1 — both the null-wave null result and the
   virial equality. Change the degree and both go.
3. **No free constant.** `G = 1/(4πρ₀²)` with `24πG = 6` at `ρ₀ = 1` and `G m_r² = m_r²/4π = 0.0137, 0.0103`
   (R413 2.3). Scale invariance forbids an independent dimensionful coupling, so there is no hierarchy to
   tune and no way to make gravity weak — genuine and falsifiable, and a problem, since gravity in our world
   *is* weak.

**What it does not buy (empty).**
1. **Masslessness.** The long-range mode is massless because uniform `X = S` is an exact zero-energy
   equilibrium for every `S` — a flat direction of `V`, which exists in **any** dimension and **survives the
   lattice**, where scale invariance is broken: R413 2.4 verifies one exact zero eigenvalue at every spacing,
   energy < 3e-12 and force < 3e-15. The Goldstone-of-dilatations reading is decoration; the protection is
   the flat direction. The article must not present the dilaton's masslessness as a consequence of
   marginality.
2. **Dimension selection.** `D = 4` is a consistency condition between the potential's homogeneity degree and
   the dimension: degree `b` needs `D = 2b/(b-2)`, e.g. `b = 6` at `D = 3`. The degree 4 is put in by hand via
   `F(Q) = Q + Q²/2`. R404 already says this; the chain must not re-import it as a prediction.
3. **Quantum protection.** Trace anomaly and Coleman–Weinberg (R413 2.5). All classical.
4. **Lensing.** Scale invariance actively *obstructs* it: R413 4.1 proves a gauged counter symmetry cannot
   have a `ρ`-dependent `Z(φ)F²` because scale invariance forbids it, so `d = 0`, `γ_PPN = -1` again.
   Marginality is a liability for the project's central claim, not an asset.

**Does it connect to R396's binding criterion? — No; the claim is empty, and worse than empty.**
R396/bound.md uses exactly three inputs: the gap `m`, the cubic coupling `m⟨ρ,S⟩`, and
`c|k|² ≤ L(k) ≤ C|k|²` for the neutral operator — i.e. *masslessness of the mediator*, which is the flat
direction and is dimension independent. The homogeneity degree of `V` never appears. The dimensional
criterion is pure infrared power counting on `B = ∫|ρ̂(k)|²/L(k)d^dk`: divergent for `d ≤ 2`, beaten by the
kinetic term for `d ≥ 4` (`B ≤ K_dNA`, `d = 4` included, no logarithmic loss), negative trials at arbitrarily
small action only at `d = 3`. So the **critical dimension of the binding functional is `d = 4` space, i.e.
`D = 5` spacetime** — one higher than quartic marginality at `D = 4`. The two "marginal at four" statements
are therefore not the same statement and cannot be: one is relativistic marginality of a quartic
self-coupling in 3+1, the other is Choquard/Schrödinger–Newton criticality in 4 spatial dimensions. The single
physical input they share is the masslessness of the mediator, which neither needs `D = 4` nor loses it on the
lattice.

Verdict: **state (1)–(3) as what marginality buys, and drop any suggestion that it explains either the
masslessness or the dimension criterion.**

---

# PART 3 — next round, ranked

Round 418 is already implementing R413 4.6's helicity-2 probe test; none of these duplicates it. Each entry
fixes its prediction before measurement.

## X1 (rank 1). Boost an exact stationary clock

- **Question.** With an exactly stationary localized object available to boost, does the moving-to-rest rate
  ratio equal `√(1-v²)`, and does the residual fall as `h⁴`?
- **Why first.** The only experiment that can settle the headline claim. Every previous clock run (R393–397)
  prepared a packet by hand — provably not the boost of the rest state — and ran at `h = 1` and `0.771` where
  the lattice's own boost defect is 7.97% and ~2.8%, i.e. 6 to 40 times the measured 0.150–0.481 percentage
  points. The confound is removable: R406/lift's revised counter rule has exact rotating solutions, stable at
  `b = 1, 1.2`.
- **Measured quantity.** `Δ(t) = φ_moving(t) − φ_rest(τ(t))`, `τ = ∫√(1-v²)`, and its growth rate relative to
  the resting rate; plus the energy centroid speed and the phase speed, which must agree.
- **Prediction fixed in advance.** Rate ratio `= √(1-v²)` with residual `= c h⁴`, `c` common to both species
  and all three velocities. At `v = 0.31`, ratio 0.950737; at `v = 0.22`, 0.975500.
- **Controls.** (i) rest run at matched amplitude at each `h`; (ii) the *original* counter rule with the same
  hand-made packet, which must fail to converge — the control that separates preparation from discretization;
  (iii) `b = 1.6`, linearly unstable (rates 0.0155/0.0310/0.0418), must be seen to grow, validating the solver
  against R406/lift; (iv) free-wave control.
- **Convergence checks.** `h ∈ {1, 1/2, 1/4}` at fixed physical size, two `dt`, two box widths, nine phase
  estimators as in R397, plus `|{K_x,P_x}/E − 1| < 1e-12`.
- **GPU.** Boost-transformed 3D initial data from `mesh.py`'s stationary profile, evolved with the existing
  R397 core; three spacings × three speeds × two species × two `dt` — a natural 8-hour queue.
- **Closes.** "Universal relativistic time." **Refutation route:** if the residual does not fall as `h⁴` for a
  state that *is* an exact boost of an exact stationary solution, R404's continuum limit does not describe the
  lattice dynamics and the whole chain from 1.1 onward breaks.

## X2 (rank 2). Does the active charge of a moving packet fall as 1/γ?

- **Question.** Does a packet launched at speed `v` source a static tail of amplitude `M_rest/γ` (model) or
  `γM_rest` (GR-like)?
- **Measured quantity.** The `1/r` tail coefficient `Q` of `ρ = 1 - Q/(4πr)` around a moving packet, read at
  three detector radii, with R405's radiation correction `dM_R/dt = -4πR²ρ_t²` subtracted; and `E(v)`
  independently.
- **Prediction fixed in advance.** `Q(v)/Q(0) = √(1-v²)` exactly: 1, 0.97980, 0.91652, 0.80000 at
  `v = 0, 0.2, 0.4, 0.6`, while `E(v)/E(0) = γ` = 1, 1.02062, 1.09109, 1.25. Both species must agree.
- **Controls.** `v = 0` reference; nonlinear coupling disabled (tail must vanish); reversed launch sign; a
  free-wave launch (tail must be `O((kh)⁸)` by 1.5).
- **Convergence checks.** Three spacings, two `dt`, two box sizes, three radii; energy budget closed to the
  1e-6 level R405 achieved.
- **GPU.** 3D (or 2D+counter) evolution of a launched packet with far-field monitors; reuse R373/R405 code.
- **Closes.** The quantitative content of R413 3.2, measured rather than proved. **Refutation route:** a
  measured `Q(v) ∝ γ` refutes the scalar identification of R404/R413 outright; a measured `Q(v) ∝ 1/γ`
  definitively establishes the model's gravity as Nordström-type and excluded by observation, which the
  article must then say.

## X3 (rank 3). Does kinetic energy gravitate? The hot-box test

- **Question.** At fixed total energy, does the active charge track `E` or `∫(ρ_E - 3p)`?
- **Measured quantity.** Far-field `Q` for two equal-energy configurations: a cold bound packet, and the same
  packet plus confined counter-propagating neutral wave trains carrying a known energy fraction `f`.
- **Prediction fixed in advance.** `ΔQ/ΔE = 0` in the continuum against 1 for GR; the measured value must be
  the lattice figure `23.1 k⁶h⁸/k² ×`(geometry), computed in advance with `symbols.py` for the chosen `k, h` —
  a number, not a bound.
- **Controls.** Pure-radiation run with no packet (`Q = 0` to the same order); double `k` at fixed `h` (signal
  must rise by 64 by the `k⁶` law); halve `h` at fixed `k` (signal must fall by 256 by the `h⁸` law). The
  double power law in two independent directions is the whole content of the control.
- **Convergence checks.** Two `dt`, two box sizes, two detector radii; energy closure.
- **GPU.** None needed — the invariant radial sector of R405's 1D solver suffices; CPU filler, GPU time goes
  to X1.
- **Closes.** "Does a hot system gravitate less than its energy" — the model's most testable and most obviously
  wrong prediction, and the cleanest contact with Nordtvedt/LLR. **Refutation route:** if `ΔQ/ΔE` is of order
  1 rather than the predicted `(kh)⁸` figure, 2.1's single identity is wrong and R405's `M_grav = E` has been
  over-generalized.

## X4 (rank 4). An origin-free boost diagnostic, and the origin dependence of the published one

- **Question.** Replace `|(C+K_w)/K_w(0)|` with a diagnostic having no origin, cut or normalizer freedom, and
  measure how much of the published 1.79e-6 is convention.
- **Measured quantities.** (a) `ζ(t) = |X̄(t) − X̄(0) − (P/E)t|/R` with `X̄ = K/E`, origin independent because
  it is a difference of centroids; (b) the Wigner rotation — apply two small finite boost flows `ξ_x, ξ_w` in
  both orders and read the rotation angle of the **second central moment tensor**
  `∫(x-X̄)_i(x-X̄)_j e` of the energy density, against the predicted `ξ_xξ_w`; (c) for calibration, the
  existing statistic recomputed with `x → x+a` for `a = 0, L/8, L/4, L/2`.
- **Prediction fixed in advance.** `ζ` and the Wigner-angle error fall as `h⁴` with the same exponent as the
  momentum residual, box independent to five digits; and, from 1.3d, (c) varies with `a` with slope
  `{R,H} + ({P̃_x−P̃_w,K_x}+E)`, reaching of order the momentum residual at `a ~ L/2`.
- **Controls.** Two origins differing by `L/4` (origin-free quantities must not move); two seeds; the seam
  monitor `|{K_x,P_x}/E − 1|`; the already-patched row-wise reduction (see 1.3c on the box-24 overflow).
- **Convergence checks.** `h ∈ {1/8, 1/12, 1/16, 1/20, 1/24}`, two `dt`, boxes 18 and 24.
- **GPU.** `ops.cu` plus three extra reductions (`x²e`, `xw e`, `w²e`) and one extra flow; hours, not days.
- **Closes.** Whether the article may quote an absolute symmetry-violation figure at all. Cheapest item here
  and it repairs a published number.

## X5 (rank 5). Does a bath of massive modes lift the flat direction?

- **Question.** R413 2.5's open conjecture: does a bath at fixed action give `ρ` a mass, or only make it
  drift? Everything in 1.5, 2.1 and 2.4 rests on the flat direction being exact in the presence of matter.
- **Measured quantity.** The static long-wave response `k²/(G_h + M_h + Σ_bath)` at
  `k = 0.2, 0.1, 0.05, 0.025` with and without a bath of massive counter modes, and the evolution of `⟨ρ⟩`.
- **Prediction fixed in advance.** If exact: no screening mass, response → 1 as `k → 0` with the same
  1.009042 / 1.000658 / 1.000043 pattern from `symbols.py`, and `⟨ρ⟩` drifting linearly with the bath trace at
  a rate `∝ 1/volume`. If lifted: the response saturates and a screening length appears.
- **Controls.** Zero bath; bath in the neutral sector only; bath energy varied 4×.
- **Convergence checks.** Box doubled (drift rate must halve per volume doubling), two `h`, two `dt`.
- **GPU.** Long periodic-box runs — ideal background queue.
- **Closes.** R413 2.5, currently the gating conjecture under the whole dilaton reading.

---

# Errors found, collected

1. **R413 2.4 / article s26:** `β(k) = 23.06(kh)⁶` is missing a factor `h²`; correct is `β = 23.1 k⁶h⁸`. The
   exact coefficient is `231/10 = 23.1`, not 23.06. R401's `h⁸` and the `k⁶` power are the two sections
   through the same formula and are both right. (`symbols.py`)
2. **R404 "Limiting equations":** `M_h = M₀ + O(h⁷)` should be `O(h⁸)`; moments 1–6 vanish exactly in integer
   arithmetic. (`symbols.py`)
3. **R413 2.2 and the Part-2(1) wording:** "trace of the stress tensor" is ambiguous and, read with the
   improved tensor, says `M = 0`. It must say the matter trace in the `g = ρ²η` frame.
4. **Part 1 (ii):** "internal period" is vacuous (no finite-spectrum periodic localized solution exists);
   "lattice artifacts or preparation effects" is an incomplete dichotomy (missing `dt`, box/images,
   measurement convention, and the conditionality of R404); and R406/audit is misapplied — it excludes
   finite-spectrum stationary states, and R406/lift exhibits exact rotating ones in the revised rule.
5. **Part 1 (v):** the no-deflection conclusion does not follow from conformal *coupling*; it follows from the
   principal symbol being conformal to `η`. Also the model's massless sector is the dilaton — the gravitational
   field itself — so the model has no matter light to bend, a stronger obstruction than the no-go and stated
   nowhere.
6. **Part 2 (3):** "active charge falls as `1/γ` while passive mass rises as `γ`" — the passive *charge* also
   falls as `1/γ`; what rises is inertia, and the violated ratio is `1/γ²`. The deflection and transverse fall
   both carry `γ⁻²`.
7. **Part 2 (4):** the link to R396's binding criterion is empty; the binding functional's critical dimension
   is `d = 4` space (`D = 5`), one above quartic marginality, so they cannot be the same statement. Also the
   dilaton's masslessness must not be attributed to marginality — it is a flat direction, survives the lattice,
   and exists in any dimension.
8. **Coordinator's note on (iii):** "the boost charge is the only one of the three diagnostics weighted by
   absolute position" is false (the rotation diagnostic is too); and the identity *is* exactly form covariant
   under an origin shift, because `{K,E} = P` is precisely what makes it close. (`origin.py`)
9. **R416:** the `h = 1/8` entry of its box-12 table (2.851e-5) is R398's box-18 value; box-12's is 2.8199e-5.
   Its exclusion of "boundary" uses the edge power fraction, which cannot see an effect carrying `L/h²`.
10. **Box-24 control:** at box 24, `h = 1/16` the grid has `n²·5 = 7.6e8`, so `6N > 2³¹` — the very overflow
    R416 patched. Confirm the control used the patched reduction before using its number.
11. **Article s25:** the quoted 0.000179% is not an invariant measure of symmetry breaking; shifting the
    spatial origin by of order the box changes it by one to two orders of magnitude more than its own value.
    Quote the exponent, not the amplitude.

# Scope limits of this review

Everything is classical and, except where marked verified, analytic. The seam identification of 1.3c is
established as the *mechanism* and the `h⁻³` *power law* (verified in a controlled experiment and consistent
with three independent box comparisons); its absolute prefactor is not predicted to better than about three
decades, and the apparent close numerical agreement in `fit_boost.py` section 5 is a coincidence of crude
order-of-magnitude factors and should not be quoted. The origin-dependence estimate of 1.3d at the R398
geometry extrapolates one coefficient measured at a single coarse configuration; experiment X4(c) is the cheap
way to pin it. No lattice evolution was run here; all residual numbers come from R398 and R416, all bracket
algebra was reverified at `t = 0` on a small CPU lattice. Nothing here bears on the force-loss result or on
1.7's primality verdict, which were established independently.

# Replay

    python3 symbols.py      # lattice symbols, stencil moments, beta, exact 23.1
    python3 fit_boost.py    # a h^4 - b h^-3 decomposition of the box-12 sequence
    python3 brackets.py 8 0.5 12    # the three identities, origin shift, cut test
    python3 seam.py         # isolates the periodic-cut term and its spacing law
    python3 origin.py       # d(residual)/d(origin) = {R,H} + ({P-P,K}+E), to 7e-15
    python3 deflect.py      # deflection law, three independent routes

Needs numpy and scipy only. A venv was used on the Mac; no cloud box was touched. Outputs are the matching
`.txt` files in this directory.
