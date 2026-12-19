# The bath self-energy coefficients: one mechanism, but the measurement is not measuring it

Round427, 2026-12-15. Classical field theory, derived by hand, no numerics. Coefficients in units of 1/ρ₀². Per bath
mode ω² = k² + μ²ρ², χ = μ²ρ²/ω², v² = 1 − χ; energy density e = (1/Ω)Σ Jω; time-averaged field square ⟨φ²⟩ = J/ω. The
force on the amplitude is S = U′(ρ) = (1/Ω)Σ J μ²ρ/ω = eχ/ρ, which is round421's verified drift law.

## (a) What is held fixed — and the two "naive" numbers are different calculations

| Held fixed | m²ρ²/e | at rest (χ=1) | χ = 0.418 | sign change |
|---|---|---|---|---|
| J_k at fixed k (= fixed number = fixed entropy) | χ(1−χ) | **0** | +0.243 | none |
| energy e at fixed k (= fixed T) | χ(1−2χ) | **−1** | +0.069 | χ = 1/2 |
| local n and particle energy ω | +χ | +1 | +0.418 | none |
| distribution F(ω): true static equilibrium | χ(1−2χ)/(1−χ) per shell | **−∞** | +0.118 | χ = 1/2 |

At fixed J, U = Jμρ/Ω is **linear in ρ**, so a bath at rest gives exactly zero, not −1. The +0.24 expectation was fixed
J; the −1 expectation was fixed energy or fixed temperature. In a static slowly varying ρ(x) each quantum conserves its
energy rather than its wavenumber, so the collisionless equilibrium is f(x,k) = F(ω(x,k)); for a Maxwellian the second
term is the Jeans term, −(dm/dρ)²n/T_kin.

Fixed J is the right choice for the uniform mode (q → 0 first, then slow in time); fixed F(ω) is right for the static
response (zero frequency first, then q → 0, provided quanta have streamed across a probe wavelength, t ≫ 1/qv). **These
limits do not commute**, as in any collisionless medium. **No pair of choices differs by a factor of two at rest** — the
available values are 0, −1, +1 and −∞ — so the ensemble ambiguity does not explain −2.11.

## (b) Can the sign be negative

- **Uniform mode: no.** U″ is a sum of non-negative terms, so 0 ≤ m² ≤ e/(4ρ₀²), and it is exactly zero at rest.
- **Finite q: yes.** A universally attractive scalar force polarises the bath with the opposite sign to Debye
  screening. That is the Jeans term, so "self-gravity" is the right name for it.
- **A cold bath has no static value at all.** With no pressure support the Jeans term diverges; a finite window sees
  the growth of the collapse, not a mass.

Linearising Vlasov with the force −(μ²ρ/ω)∇ρ for an isotropic bath:

    m²(t) ρ₀²/e = χ(1−χ) − χ³(qt)²/2 + O((qt)⁴)

At χ = 1 this is exactly −(qt)²/2: quanta at rest fall toward the probe, with δn/n = −q²t²δρ/(2ρ₀). **This looks like a
k-independent shift linear in e if and only if the fit window is a fixed number of probe periods** — an assumption about
the protocol that this review could not check. If it holds, −2.11 is a window-averaged (qt)²/2 and not a constant of
the theory.

Of the four candidates offered, bath self-gravity is the mechanism; the drift is an equal-order contaminant (see (e));
"screening mass versus shift of background" is the same statement as the drift point; and "external versus same-field
source" only changes the source normalisation through 1/ρ₀(t), which is again the drift.

## (c) The relativistic coefficient and the crossover

**The polarisation is not the drift's function of χ.** The drift goes as χ; the response goes as χ(1−χ) (dynamic) or
χ(1−2χ)/(1−χ) (static).

- **+1.10 is too large for any prescription.** The largest positive value available at χ = 0.418 is +0.418, and the
  uniform-mode bound is 0.25.
- **0.75 is not a crossover of the theory**, which puts the sign change at χ = 1/2 (static or fixed energy) or nowhere
  (fixed J). The transient formula with its window fixed by −2.11 gives 0.49 and predicts only +0.09 at χ = 0.418.

**An empirical fit, not a derivation.** All three numbers are reproduced by

    m²ρ₀²/e ≈ κ[χ(1−χ) − αχ],   κ ≈ 8.15, α ≈ 0.26

with two parameters fixed by the two coefficients and the crossover then predicted at 1 − α = 0.74 against 0.75
measured. With κ = 8 and α = 1/4 exactly it is 2χ(3 − 4χ), giving −2.00, +1.11 and 0.750. That reads as the fixed-J term
plus a quarter of the drift term, times an overall factor of about 8. **The theory gives κ = 1, and a factor of 8 is
suspicious given the 1/8 in V and in the normalisation of M₀** — a normalisation mismatch in e_bath or in the source is
the natural suspect, unconfirmed without the code.

## (d) One mechanism or two

One: the collisionless polarisation of the bath, with limits — uniform mode m² = (1/Ω)Σ J μ²k²/ω³ = ⟨χ(1−χ)⟩e/ρ₀²;
static m² = ∫d³k F (μ²/ω)(1 − μ²ρ₀²/k²); transient as in (b). **The measurements are inconsistent with this as a mass**:
−2.11 has no finite static counterpart, +1.10 exceeds every bound, and 0.75 matches no crossover.

On the premises: **1 and 4 are untouched**. **2 holds** — checked directly, ρ□ρ = 4V + ⟨∂X·∂X⟩ − (∂ρ)², noting that
ρ = √⟨X²⟩ is the full radius and already contains the bath's ⟨δX²⟩/2ρ₀. **Premise 3 is wrong as stated**: U″ at fixed J
is the uniform-mode curvature, not the static screening mass — the two differ by the Jeans term — and since U has no
stationary point at nonzero ρ₀, U″ is a curvature along a rolling trajectory rather than a mass about an equilibrium.

## (e) Is the k = 0 response even defined

**No.** With a uniform source the amplitude obeys ρ₀″ = −eχ/ρ₀ and rolls toward the origin; there is no static
solution. Perturbations obey δρ″ = −U″(ρ₀(t))δρ, whose secular solution is δρ ∝ dρ₀/dt, so the response is unbounded
and U″ is the tidal curvature of the drift.

At finite q the drift still enters at leading order. The response is (1 − cos wt)/w² with w² = q² + m², which is
t²/2 − w²t⁴/24, so m² enters only once qt is of order one, at relative size m²t² ~ et²/ρ₀². Over the same window the
drift changes ρ₀, and with it 1/ρ₀, χ and the masses, by eχt²/2ρ₀². **These are the same order and both linear in e, so
lowering the bath energy never separates them**, and the drift adds an O(1), χ-proportional, window-dependent piece.

A windowed fit of a k-independent shift therefore measures the fixed-J curvature plus drift and Jeans-growth terms, not
a screening mass. **Reproducibility across wavenumber, energy, box, spacing and seed is exactly what a deterministic
artefact of this kind would show, and does not discriminate.**

## Sanity check

The table entries were re-derived and every quoted number recomputed: 0.243, 0.069, 0.118, the transient predictions
0.49 and +0.09, and the fit parameters with their 0.74 crossover.

---

## Second pass: the exact transient, with the pinning and window corrections

Two facts were supplied after the first pass: every response run sets `pin=True`, implemented as `a = a - a.mean()`, so
the uniform component of the force is projected out at each step and **the amplitude does not drift**; and the run
length is `T = 4*per` with `per` the free period of the probe mode itself, so **the window is exactly four probe
periods** for each of the four wavenumbers n = 4, 8, 16, 32 at L = 1000.

**The pinning correction is accepted.** It removes the drift, so part (e)'s equal-order drift contaminant and the
reading of the fitted −χ/4 term as drift do not apply to these runs.

**The window correction makes the transient explanation testable, and it fails quantitatively.** Solving the linearised
Vlasov problem in closed form, without the small-qt expansion, and passing it through a one-parameter driven-oscillator
fit over four periods (Θ = 8π, θ = qt, v² = 1 − χ, ε = e_bath/ρ₀²):

    δS(t) = ε[ χ(1−χ) a(t) − χ³(q/v) ∫₀ᵗ sin(qv(t−t')) a(t') dt' ]

using j₀″ = −j₀ + 2j₁/x to collapse the angle average. The bath is a single oscillator of frequency qv coupled to the
probe. Checks: the static limit gives χ(1−2χ)/(1−χ), and small t reproduces −χ³(qt)²/2.

| χ | vΘ | predicted fit | measured |
|---|---|---|---|
| 1 | 0 | **−8.1** | −2.11 |
| 0.97 | 4.35 | −1.13 | |
| 0.96 | 5.03 | −0.28 | |
| 0.95 | 5.62 | +0.21 | |
| 0.90 | 7.95 | +0.52 | |
| 0.75 | 4π | +0.71 | ≈ 0 (crossover) |
| 0.418 | 19.17 | **+0.44** | +1.10 |

**Verdict: neither outcome.** Not −2, not −300. The transient explains the **sign, the k-independence and the
energy-linearity** — all three by construction, since the fit result depends only on Θ and χ — but not the magnitudes.
Measured over predicted is 0.26 at χ = 1 and 2.5 at χ = 0.418, so **no common factor reconciles them** and a pure
normalisation error of 8 fails too (dividing the measurements by 8 gives −0.26 and +0.14 against −8.1 and +0.44).

Three refinements of the first pass:

- **The 1/4 ceiling is retracted.** The coupled modes obey (λ² + q² + εχ(1−χ))(λ² + q²v²) = εχ³q², and near the probe
  root the frequency shift is exactly **m² = χε** — neither χ(1−χ) nor the static value. The ceiling for a fit is
  therefore χ, not 1/4. At χ = 0.418 that is still below the measured +1.10.
- **The crossover is fixed in streaming phase, not in χ.** Fixing the window in periods fixes vΘ ≈ 5.3, i.e.
  **χ ≈ 0.955**. Quanta crossing more than about one probe wavelength in the window look like a positive mass of about
  χ; slower ones look Jeans-negative. At χ = 0.75 the prediction is firmly positive.
- **At χ = 1 the exact response is not an oscillation about a shifted mean.** It is a(t) = s(cosh γt − cos Ωt)/(Ω² + γ²)
  with Ω² ≈ q² + ε and γ² ≈ ε: a vacuum oscillation with a small *positive* shift riding on a Jeans-growing offset whose
  rate √ε is **independent of q**. That is precisely the "long-wave instability that a dense bath develops" named in the
  configuration's own comment. The fit is linear in e only while ε(8π)²/q² ≪ 1.

**One coincidence, flagged as not to be built on.** The same formula with a one-period window gives −2.15 at χ = 1,
which matches the measurement — but it does not carry over: at one period χ = 0.418 gives +0.14 and the crossover sits
near 0.52. **Worth confirming that the fit uses all four periods** rather than a sub-window.

## What remains, and it is empirical rather than theoretical

Two live suspects, neither resolvable by derivation:

1. **What the fit actually does** — its weighting, whether it has extra free parameters, and whether the bath-free run
   is subtracted. The one-period coincidence above makes the window the first thing to check.
2. **What the bath actually is.** `COLD` is "all five bands of the |charge|=1 sector at Bloch momentum 0", which is a
   **coherent zero-momentum field rather than incoherent particles**. For a coherent bath the cold kernel t becomes
   sin(w_q t)/w_q with w_q = q²/2m, which cuts off the Jeans growth and pulls the fit from −8.1 toward +1. It would
   produce −2 at some ratio q/m — but then the result depends on q, contradicting the observed k-independence unless
   q ≪ m/12 for every probe. With ω_bath = 0.359436 (diag.py) and q = 2πn/1000 = 0.025, 0.050, 0.101, 0.201 for
   n = 4, 8, 16, 32, the ratio q/m runs from 0.07 to 0.56, so that condition **fails for n ≥ 8**. Either the
   k-independence is tighter than the coherent kernel allows — which excludes this explanation — or it was established
   over too narrow a range. That is a question for the data, not for more algebra.

**Status: the anomaly is unexplained.** Two candidate mechanisms are now excluded quantitatively rather than
dismissed, the measurement is known not to be measuring a screening mass, and the next step is to re-run it with the
fit window, the subtraction and the bath's coherence varied deliberately.

---

## Resolution of the cold case: the wrong window was quoted

Checking the stored results against the derivation settles it. `run.py` fits the driven response over windows of **one,
two and four free periods** and stores all three in `m2_windows`, with `m2_fit` (four periods) as the declared primary
estimator. For the cold bath at e_bath = 1e-5, probe index 8 on 1000 sites:

| field | value | /e_bath | theory |
|---|---|---|---|
| `m2_fit` (4 periods, primary) | −8.902e-05 | **−8.90** | **−8.1** |
| `m2_fit_half` (2 periods) | −6.175e-05 | −6.17 | — |
| `m2_windows["1"]` (1 period) | −2.163e-05 | **−2.16** | **−2.15** |
| `m2_implied` (raw, unfitted) | −7.703e-04 | −77 | Jeans-dominated |

**Both theory numbers are right.** The four-period fit agrees with the exact Vlasov prediction to 10%, and the
one-period fit agrees with the "coincidence worth one check" to 2%. **The −2.11 reported by round421 is the one-period
value at probe index 16**, quoted in place of the primary estimator.

**The linearity condition explains the spread, and the data confirm it.** The fit is linear in e only while
ε(2πw)²/q² ≪ 1; with ε = 1e-5 and q = 2πn/1000 that quantity is about 10 at n = 4, 2.5 at n = 8 and 0.16 at n = 32.
Accordingly the four-period fits scatter — **−31.9, −8.90, −6.65, −3.19** for n = 4, 8, 16, 32 — while the one-period
fits, with the same quantity sixteen times smaller, are tight: **−2.24, −2.16, −2.11, −1.97** across a factor of eight
in wavenumber. So the k-independence round421 reported is real, but it belongs to the one-period window; the
four-period column is contaminated by the Jeans growth exactly as the closed form predicts.

Two further checks came out clean. Every bath-free control returns **exactly zero** at all three windows, so the vacuum
response is genuinely subtracted (the code differences against a measured P_vac). And the two runs at the same physical
wavenumber in different boxes — n = 4 at L = 1000 and n = 8 at L = 2000 — agree **to all printed digits**
(−3.190e-04 both), a real convergence check that was already in the data.

## What is still open: the relativistic bath

Measured at one period, the hot bath at χ = 0.4183 gives **+1.135, +1.095, +0.881, +0.585** for n = 4, 8, 16, 32 —
about +1.1 where the fit is best conditioned — against a one-period prediction of **+0.14**. The radiation bath at the
same energy gives +0.04 to +0.19, consistent with χ(1−χ) → 0. The measured sign change sits near **χ = 0.75** against a
one-period estimate of 0.52.

Three candidate causes, in order of plausibility:

1. **Phase sensitivity.** At χ = 0.4183 the streaming phase over one period is v·2π ≈ 4.79, in the oscillatory region
   where W depends on cos(vΘ) and sin(vΘ). A bath with the lattice's actual band structure rather than a single shell
   would phase-mix.
2. **The hot bath is coherent, not isotropic.** `HOT1 = ('chg', [100])` is a **single charged band at Bloch momentum
   π/5** — one coherent mode, not an isotropic shell, so the angle average in the derivation may not apply and the
   one-dimensional coherent kernel should be used instead.
3. **The factor of eight, for the third time tonight.** The ratio between prediction and measurement is again about 8,
   and the index-space operator carries an explicit 1/8 in both the twist term and the step weights (lat.py), the same
   1/8 that round426 fixed independently from the spectrum. A route by which the quartic normalisation enters the
   coherent-bath result but not the cold one would explain why the cold case needs no such factor and the hot case
   needs exactly it.

**Status: the cold coefficient is explained to 2%, the measurement is sound, and the reporting was wrong. The
relativistic coefficient remains open.**

---

## Third pass: both artefact candidates die, and the bath turns out not to move

Two new measurements settle the remaining candidates. Both were run against round421's own `lat.py`, `run.py`,
`cfg.py` and `fit_P`, so nothing is reimplemented.

### The discarded projection channel is empty (candidate 3: dead)

`lat.evolve` records four projections of the response — field and momentum against both cos(qx) and sin(qx) — and
`run.py` keeps only column 0. Re-running with both channels saved:

| run | sin/cos (max) | m² from cos | m² from amplitude | stored value |
|---|---|---|---|---|
| cold, n=8 | 8.5e-08 | −2.162897447527401 | −2.162897447527401 | −2.162897447527401 |
| hot, n=4 | 4.3e-12 | +1.1352852878610247 | +1.1352852878610247 | +1.135 |
| hot, n=8 | 1.1e-12 | +1.095441306920783 | +1.095441306920783 | +1.095 |
| hot, n=16 | 2.2e-13 | +0.8806781396532639 | +0.8806781396532639 | +0.881 |
| hot, n=32 | 7.3e-14 | +0.5846141880601341 | +0.5846141880601341 | +0.585 |

The sine channel holds nothing — **less for the hot bath than for the cold one** — the amplitude fit equals the cosine
fit to every printed digit, and the sine-channel fit returns residuals of 1e11–9e12, i.e. pure noise. The projection
discards nothing, and every coefficient reproduces bitwise. **The measurement is sound and reproducible.**

### The normalisation is verified independently (candidate 2: dead)

The test the derivation itself proposed: the unpinned drift of this same single-band bath is **−4.1695e−07** against
χ·e_bath = **−4.183e−07**, a ratio of **0.99677** — inside the 0.3% named as the threshold. ε and χ are both correct
for this bath, so no factor of two can live in them.

### The hot bath has exactly zero group velocity

Finite-differencing the lattice's own `charge_mode` at qb = π/5, Richardson-extrapolated at three step sizes:

| quantity | measured | assumed in the derivation |
|---|---|---|
| u = dω/dk | **−7.4e−15, +1.9e−15, 0.0** (zero to machine precision) | 0.7254 |
| ω·d²ω/dk² | **−2.4808** (stable to six digits, **negative**) | +0.2829 |
| ω(π/5) | 0.60557 | — |
| ω(0) | 0.35944 | — |

**The assumed dispersion ω² = M² + 2 − 2cos k does not hold anywhere.** With M² fixed from ω(π/5), the true-to-naive
ratio runs from 1.32 to 0.21 across the zone, the band is non-monotonic (ω = 0.363, 0.540, 0.549, 0.365, 0.473, 0.597,
0.403, 0.410, 0.601 at k = 0.05 … 3.09), and the implied M² is **negative** (−0.0153).

The cause is structural: **the twist has period 5 in x, so the zone folds at multiples of π/5, and π/5 is a folded-zone
boundary** — a band extremum where the group velocity vanishes by symmetry. The neighbours bracket it (0.5402 at
k = 0.43, 0.5488 at k = 0.81, against 0.6056 at π/5), so it is a maximum. Measured along the band,
χ = 1.0000 at k → 0, 0.5824 at π/10, 0.4183 at π/5 (matching the configuration), and 1.0 again at 2π/5.

**So `HOT1` is not a relativistic bath. It is a standing bath at a band maximum with negative curvature.** With u = 0
the streaming phase vanishes and the kernel goes to the same limit as the cold bath; the only thing distinguishing the
hot case is that χ²κ = 0.1750 × (−2.4808) = **−0.4341** where the cold case has +1. Since the cold fit is
−2.15 = 1 + W/G with W/G = −3.15, scaling the remainder by −0.4341 and adding the secular χ gives
0.4183 + 1.367 ≈ **+1.79** against the measured **+1.10** — the right sign and the right scale, where the assumed band
gave +0.51, and where u = 0 combined with the assumed positive curvature would have predicted about **−0.13**.
**The negative curvature is what makes the hot coefficient positive, and the sign is the test.**

---

## Close: the hot coefficient becomes a parameter-free prediction

The prediction at a band extremum is λ_loc + χ²κ·F, where λ_loc = (ρ²/ω)·d²ω/dρ²|_k is a fourth band number that the
drift test does not constrain. The Bloch block splits exactly into a background-carrying part and a gradient part
(`lat.py:123-128` and `129-133`; the split reproduces `bloch_charge_block` to 1.1e-16), so λ_loc is measurable two
independent ways.

| method | λ_loc | check |
|---|---|---|
| rescale background, second-difference ω at fixed k (ε = 2e−2, 1e−2, 5e−3) | 0.2433289, 0.2433206, 0.2433185 | first difference returns χ = 0.41825 (required 0.418255) |
| interband perturbation sum over the other four bands | 0.2433178 | ⟨0&#124;B_M&#124;0⟩ = 0.1533796 (required χE₀ = 0.153376) |

**λ_loc = 0.243318 = χ(1−χ) exactly**, because every interband element ⟨b|B_M|0⟩ is **zero to machine precision**
(1e−32). That is structural: if B_M|0⟩ ∝ |0⟩ then the background and gradient parts of the Bloch block are
**simultaneously diagonal at the folded-zone edge**. The derivation had expected λ_loc < χ(1−χ) with the data implying
≈0.20; there is no interband correction at all.

**The long-wave hot coefficient is therefore predicted with no free parameter: +1.175 against +1.135 measured, 3.5%.**

### Final accounting for round421's bath coefficients

| observable | measured | predicted | status |
|---|---|---|---|
| cold, one-period window | −2.16 | −2.15 | **0.5%** |
| cold, four-period window (primary estimator) | −8.90 | −8.1 | **consistent, not precision** |
| crossover in χ | 0.75 | ≈0.8 | **unverified** (see below) |
| hot, long wavelength (n = 4) | +1.135 | **+1.175** | **3.5%, parameter-free** |
| hot, k-dependence (n = 16, 32) | +0.881, +0.585 | — | **explained in regime only** |

Both "anomalous factors" dissolved as artefacts of the wrong kernel, though they were two different errors: the
hot factor of **8** (+1.1 against +0.14) came from the **isotropic-shell kernel**, and the factor of **2.2** that
replaced it came from modelling a non-streaming band-edge state as a **beam**. The separate cold discrepancy
(−8.1 against the reported −2.11) came from the **window mismatch**. **No normalisation error and no new physics was involved in any of it.** The k-dependence is
explained in regime rather than in magnitude: the single-band adiabatic treatment holds where the probe frequency is
well below the interband gap (ω_probe/gap = 0.16 and 0.32 at n = 4, 8, where it agrees to 3.5% and 7%) and provably
fails where the probe reaches it (0.64 and 1.27 at n = 16, 32), since there the probe drives real interband transitions.

### Three qualifications on the accounting above

1. **The crossover agreement is not verified.** Both the 0.79 and the 0.8 were computed with the beam kernel, which is
   now known not to apply to a bath at a band edge with u = 0. Under the band-edge form λ_loc + χ²κF the sign change
   depends on κ for whichever bath sits near χ = 0.75, and that number has not been measured. **Record as "not
   re-derived with the measured band"** unless the baths near the crossover are shown to stream.
2. **The cold four-period comparison is consistent, not precise.** It is taken at n = 8, where the linearity parameter
   ε(8π)²/q² ≈ 2.5, so 10% is about as well as a first-order formula can do there.
3. **The residual 3.5% at n = 4 is plausibly the onset of the interband correction but is not derived.** The elements
   that matter for the probe connect π/5 to π/5 ± q; they vanish at q = 0 and grow with q, which is consistent with the
   resonance reading, but the attribution has not been computed.

---

## The crossover entry, restored: those baths do stream

The qualification above was that the crossover agreement rested on the beam kernel, which does not apply at a band
edge. Measuring the band at the momenta that actually bracket the crossover settles it: **only π/5 and 2π/5 are band
edges; the intermediate baths stream.**

| j | qb | ω | χ | u = dω/dk | κ = ω·d²ω/dk² | |
|---|---|---|---|---|---|---|
| 25 | 0.15708 | 0.392141 | 0.840187 | **+0.396200** | +0.791688 | streams |
| 50 | 0.31416 | 0.472734 | 0.582360 | **+0.585972** | +0.168927 | streams |
| 75 | 0.47124 | 0.561633 | 0.443857 | **+0.492062** | −0.973570 | streams |
| 100 | 0.62832 | 0.605568 | 0.418255 | **0.000000** | −2.480798 | band edge |
| 200 | 1.25664 | 0.359436 | 1.000000 | **3.1e−14** | +1.000000 | band edge |

**χ = 0.75 falls near j ≈ 33** (χ = 0.7857 at j = 30, 0.7306 at j = 35), where u ≈ 0.48 and the curvature is still
positive. So the structural assumptions behind the crossover derivation — a streaming bath with positive curvature —
**do hold where the crossover actually sits**, and the entry returns to "consistent", pending only a re-derivation with
the measured u and κ rather than the assumed ones.

### A load-bearing assumption, verified for the first time

The treatment throughout identified χ with 1 − v². Scanning the band at small k confirms it to five digits:

| j | χ | u measured | √(1−χ) |
|---|---|---|---|
| 5 | 0.992419 | 0.087070 | 0.087071 |
| 10 | 0.970352 | 0.172142 | 0.172187 |
| 15 | 0.935701 | 0.253246 | 0.253572 |
| 20 | 0.891246 | 0.328499 | 0.329779 |
| 25 | 0.840187 | 0.396200 | 0.399767 |
| 40 | 0.677310 | 0.541920 | 0.568058 |

**u = √(1−χ) holds to 5 digits as k → 0** and degrades to 4% by j = 40. The identification of χ as a velocity is
therefore exact in the long-wave limit and approximate through the crossover region — which is also the regime where
the response measurements live. Nobody had checked this.

---

## A parameter-free prediction, tested against new data

The band-edge/streaming analysis predicts the response coefficient from the measured band numbers alone, with nothing
fitted. Round421 had sampled only three baths (χ = 1, χ = 0.418 at the band edge, and radiation), so the prediction was
made at four momenta where **no measurement existed**, and then measured with the lane's own machinery.

| j | χ | **measured** | predicted | error | ω_probe/gap |
|---|---|---|---|---|---|
| 25 | 0.8402 | **−0.3018** | −0.290 | 4% | 0.101 |
| 50 | 0.5824 | **+0.5285** | +0.510 | 4% | 0.114 |
| 75 | 0.4439 | **+0.5039** | +0.530 | 5% | 0.136 |
| 100 | 0.4183 | **+1.1353** | +1.175 | 3.5% | 0.160 |

**All four within 5%, with no free parameter.** Three features were predicted in advance and all three appear:

1. **The sign change.** Negative at j = 25, positive at j = 50 — the crossover, now bracketed directly rather than
   inferred. Interpolating linearly in χ puts it at **χ ≈ 0.747**, against round421's reported "about 0.75" and the
   derivation's 0.79 ± 0.02. The lane's original figure is vindicated; the derivation sits about 0.04 high.
2. **The plateau.** +0.5285 and +0.5039 at j = 50 and 75, predicted +0.51 and +0.53.
3. **The decisive one: the coefficient is not a function of χ alone.** At j = 75, χ = 0.4439 gives **+0.5039**; at
   j = 100, χ = 0.4183 gives **+1.1353**. **Nearly equal χ, a factor of 2.25 apart** — the entire difference being that
   one bath streams (u = 0.492) and the other sits at a band edge (u = 0). Any description of screening as a function of
   the gravitating fraction alone is therefore wrong, and the lane's three-bath sampling could not have detected it.

The single-band condition the derivation flagged as unchecked is satisfied at every point: ω_probe/gap runs 0.10 to 0.16
at the long-wave probe, all far below the resonance that spoils the n = 16 and 32 measurements.

**This converts the round from an explanation of existing numbers into a tested prediction of new ones.**
