# Round 431 — What binds the localized objects, and in what sense are they stable?

Classical field theory, derived by hand. No computation. **[T]** = theorem derived here, **[S]** = standard result
recalled, **[E]** = expectation.

## Verdict

- **Unbroken vacuum (X = 0): no localized object of any kind can persist**, static or oscillating. **[T]**
- **Broken vacuum (ρ ≠ 0):** static lumps still excluded; **oscillating** lumps allowed, bound by the **massless radial
  mode** acting as a universal 1/r attraction. They are **not Q-balls** and not ordinary oscillons.
- **Stability: metastable** — long-lived and radiating. **"Stable localized matter" needs qualification.**

## 1. Derrick is prohibitive, not degenerate [T]

With G = ½∫|∇X|² and U = ∫V, both ≥ 0 since M₀ is positive semi-definite, rescaling X(x) → X(λx) gives
E(λ) = G/λ + U/λ³, so stationarity forces **G + 3U = 0, hence G = U = 0**. This holds for X → 0 *and* for X → X₀ ≠ 0
(the 1/r tail of the massless radial mode does not spoil the surface terms). **No static finite-energy solutions exist
at all**, and homogeneity is not even needed.

**My degeneracy suspicion conflated two scalings.** The *action* is invariant under X(t,x) → λX(λt,λx), but the static
energy in 3 space dimensions is not: it scales as E → λE, again forcing E = 0. **A degenerate Derrick identity at
degree 4 would require 4 space dimensions, not 3.**

## 2. Around X = 0, nothing persists — a stronger result than Derrick [T]

Define W = ∫Ẋ·(x·∇X + X). From the equations of motion and degree-4 homogeneity, with K = ½∫|Ẋ|²:

    dW/dt = (G + 3U − 3K) + (2K − 2G − 4U) = −E

For a configuration inside radius R, Hardy's inequality gives |W| ≤ 3RE, hence **R(t) ≥ t/3 − const**: every
finite-energy solution around X = 0 **spreads at least linearly**. So there are **no oscillons, breathers or Q-balls**
there — and no blow-up either [S: defocusing cubic wave equation]. The reason is structural: **the Hessian vanishes at
X = 0, so all 625 components are massless and nothing confines.**

Around X₀ ≠ 0 the identity survives only as the time-averaged constraint **3⟨K⟩ = ⟨G⟩ + 3⟨U⟩**, which oscillating
objects can satisfy. **Everything therefore depends on the objects living in a nonzero background** — which the
project should confirm of its simulated objects.

## 3. They are not Q-balls [T]

- **A Z₅ symmetry has no Noether current**, so classically there is no additive conserved charge to minimise energy
  against. What Z₅ gives is a **selection rule**: quartic vertices such as X̂₁³X̂₂ are allowed, so charged-quanta number
  is *not* conserved — **a lump of N quanta can shed all but at most 4.**
- **"Conserved because the operators are diagonal in the counter Fourier basis" is a statement about the linearised
  theory only.**
- **Coleman's condition fails for a pure quartic:** 2U/φ² = λφ²/2 has infimum at φ = 0, equal to m² = 0, so the
  frequency window is **empty**.

**Nor is the scale zero mode a usable modulus** [T]: δX = (1 + x·∇ + t∂_t)X tends to X₀ at infinity, so it is
non-normalisable — it changes the *vacuum*, not the object.

## 4. What actually binds them [T for the coupling, E for the identification]

By homogeneity, V(X₀(1+s) + φ) = (1+s)⁴V(X₀ + φ/(1+s)), so **every mass scales exactly with the local ρ**:
m(x) = m(1 + σ/ρ) with σ the radial fluctuation. The W identity then gives a localized object of energy E a
radial-mode charge **E/ρ**, with tail **σ = −E/(4πρr)**. Hence all objects attract universally with

    potential = −E₁E₂/(4πρ²r),   i.e. **G_eff = 1/(4πρ²)**

**— which is exactly the project's own emergent Newton constant**, here derived from the lump structure rather than
from the Nordström reorganisation. The objects are therefore **oscillon-type lumps of the lightest massive mode,
self-bound by this well**, and their clock rates shift by 1 + σ/ρ, matching the observed internal-frequency behaviour.

**Why this differs from textbook oscillons [S].** Ordinary small-amplitude 3D oscillons reduce to the *focusing cubic*
Schrödinger equation, which is supercritical and unstable. Here the massless mediator gives a **Schrödinger–Newton
(Choquard)** reduction instead, whose ground state is **orbitally stable** [Lieb; Cazenave–Lions]. The dilute branch has
R ≈ 1/(εm) with ε = gE/(4πρ) and g² = m²/ρ² = μ/N.

## 5. The sense of stability, sharpened

| sense | verdict |
|---|---|
| absolutely stable (global min at fixed charge) | **no** — no charge to fix, energy can radiate to infinity |
| classically stable (local min, no growing mode) | **yes on the dilute branch** [T for the reduced equation, E for the full model] |
| actual status | **long-lived and radiating** |

Harmonics radiate and **the massless radial channel is always open at 2ω**; the rate is suppressed as **exp(−c/ε)**
[S: Segur–Kruskal; Fodor et al.], because the radiated wavenumber is ~2m while the object size is 1/(εm). Parametric
resonance into radial quanta is below threshold in the dilute regime, at order ε³ [E].

**Two warnings that bear directly on the project's measurements:**

1. **At simulation amplitudes the longevity is numerical, not parametric.** Resolving both 1/m and R forces
   **ε ≈ 0.1–0.3**, where exp(−c/ε) is not a large suppression.
2. **Lifetimes measured in a periodic box without absorbing boundaries overstate stability, because the radiation
   returns.**

Dense objects (ε ~ 1) deplete ρ inside, their contents become massless, and they leak [E].

## 6. The flat direction does both

**Helps:** it supplies the long-range attraction that makes a stable dilute branch exist at all.

**Hurts:** it is a **gapless radiation channel**; and the vacuum is not rigid — at finite matter density ε_m the
homogeneous mode obeys **ρ̈ ≈ −ε_m/ρ**, so ρ drifts toward 0 and every object swells as 1/ρ (a power law, not an
exponential).

**One-loop lifting changes this qualitatively [S: Gildener–Weinberg].** With scalars only the logarithm coefficient is
positive, so ρ is fixed, the radial mode gains mass m_σ, the drift stops, and the force becomes **Yukawa with range
1/m_σ** — so binding survives **only for objects smaller than 1/m_σ**, cutting ε off below at about m_σ/m.
**A classical simulation contains none of this, and its fluctuations push ρ the opposite way: the simulation and the
one-loop argument describe different theories.** (This is the same tree-versus-loop split round429 found for the force
range and the charge–energy identity.)

## 7. Consequences for the article

- **"Stable localized matter" is wrong as "absolutely stable, charge-protected"** and needs qualification.
- **Sharpest true statement:** *in the broken phase the classical model admits oscillating lumps bound by the massless
  radial mode, classically stable on the dilute branch, with radiative lifetime exponentially long in 1/ε; they are not
  protected by Z₅ or by topology, and they are absent entirely around X = 0.*
- **"At the predicted rate" also needs care:** the classical theory has no scale and the overall normalisation of M₀
  scales out, so **any rate is a pure number times a scale set by the initial data.**

## Inputs still needed

ρ in the simulation and whether it drifts; boundary conditions and box size; the value of N in ρ²/N; the cubic
couplings (which set which harmonics radiate); and the project's operational definition of the Z₅ charge of a
*classical* configuration. Note [confirmed against round426]: of the two quoted eigenvalues the **multiplicity-10** one
is the lighter (0.1292 against 0.1727).

---

## Experimental half: the objects dissolve by draining the background, exactly as §6 predicted

Setup: the **same** solved stationary object (`sol1.0.npz`) evolved to T = 4000, varying the box, the resolution, and
whether the uniform (k = 0) mode is free. F is the fraction of total mass in detected lumps, so F = 0 pairs with a lump
count of 0. Energy is conserved to 0.08% throughout, so all of this is redistribution, not loss.

| run | first loss of the lump |
|---|---|
| L = 256 | **1200** |
| L = 384 | **2100** |
| L = 512 | **3200** |
| L = 512, amplitude 1.2 | **3200** (identical) |
| L = 768 | none yet at t = 3200, F = 0.70 |
| L = 256, **dx = 1.0** | **1200** |
| L = 256, **dx = 4.0** | **1200** |
| **L = 256, uniform mode pinned** | **none through 4000** (F = 0.84) |
| **L = 512, uniform mode pinned** | **none through 4000** (F = 0.84) |

### The mechanism is ρ-drift, not radiation and not binding truncation

**A correction.** I first read the box dependence as the periodic box truncating the object's own 1/r binding tail. The
controls refute that and identify §6's prediction instead: *at finite matter density the homogeneous mode obeys
ρ̈ ≈ −ε_m/ρ, so ρ drifts toward 0 and every object swells as 1/ρ.* Since every mass is exactly proportional to ρ, a
draining background dissolves the object. With ε_m = E/L³ this predicts a dispersal time

    τ ~ ρ/√ε_m ∝ **L^1.5**

| L | measured | predicted ∝ L^1.5 | ratio |
|---|---|---|---|
| 256 | 1200 | 1200 (normalisation) | 1.000 |
| 384 | 2100 | 2205 | **0.953** |
| 512 | 3200 | 3394 | **0.943** |
| 768 | running | 6235 | consistent (no loss at 3200) |

Local exponents **1.380 and 1.464** (1.415 overall) against the predicted 1.5. **Three independent controls confirm it:**

1. **Resolution is exactly irrelevant** — 1200 at dx = 1.0, 2.0 and 4.0, a fourfold range giving *identical* loss times.
   A grid artefact cannot behave this way; a physical infrared effect must.
2. **Pinning the uniform mode abolishes the effect entirely**, at both box sizes, through the full run. The pin
   (`P -= P.mean()`) holds the k = 0 component of the momentum at zero — precisely forbidding ρ to drift. It adds no
   confinement of its own and does not touch the object.
3. **Amplitude barely matters** — both objects lose at 3200. τ ∝ 1/√ε_m ∝ 1/√E predicts the amplitude-1.2 object
   (E = 18.14 vs 15.77) disperses 0.93× sooner, i.e. near 3000, within one or two sampling intervals of the 3200 bin.

### What this means, and it reframes the whole round

**These runs never measured radiative decay.** The objects are not dying by the exp(−c/ε) mechanism; they are dying
because the flat direction lets the background drain under their own energy density. **The dispersal time is a property
of the simulation volume** — ε_m = E/L³ — **and not of the object at all.** Persistence times quoted from unpinned runs
in a finite box measure the flat direction, not matter stability.

**And the pinned runs are the physically meaningful ones.** Round432 shows that in the real (one-loop) theory ρ is
*fixed* by dimensional transmutation and does not drift — which is exactly what pinning the uniform mode imposes. In
those runs the objects survive the entire integration at F ≈ 0.84 with no sign of decay. So the honest summary is:

- *classically, with the flat direction free*: objects dissolve by background drainage, on a box-set timescale ∝ L^1.5;
- *in the theory that actually applies, with ρ fixed*: objects persist, and the radiative decay of §5 — slow, and
  exponentially suppressed in 1/ε — remains the only channel, now untested by these runs.

**§6's "hurts" is therefore the dominant classical effect, and §6's one-loop remedy is what rescues the objects.** The
two halves of this round meet: the flat direction that supplies the binding also drains the vacuum that supports it, and
only the quantum lifting stops it.


---

## The pinned measurement: with ρ fixed, the objects do not decay

If the dispersal above is background drainage, then holding the uniform mode fixed — which is what one loop does to ρ
anyway — should leave the objects intact, and whatever remains is the radiative channel of §5. Four long runs
(T = 30000, `--pin 1`) test this.

**Completed run, amplitude 1.0, L = 256** (301 samples, the box whose unpinned object died at t = 1200):

| | |
|---|---|
| F at t = 0 | 0.8333 |
| F at t = 30000 | 0.8337 |
| mean / min / max | **0.83988 / 0.83330 / 0.84630** |
| spread | **±0.8%, no secular trend** |
| samples with no lump detected | **0 of 315** |
| energy drift | **5.0 × 10⁻⁵ relative** over the full integration |

F oscillates — 0.833 → 0.845 → 0.838 → 0.834 → 0.837 → 0.845 → 0.834, a slow breathing with period near 15000 — and
does **not** decline. **The object survives 25× its unpinned loss time with no measurable decay.** The other three runs
agree at t = 3900–9600: F = 0.8458 (L = 384), 0.8442 (L = 512), 0.9336 (amplitude 1.2, from 0.9361).

**All four runs have since completed the full T = 30000**, and every one is flat:

| run | F start → end |
|---|---|
| L = 256 | 0.8333 → **0.8337** |
| L = 384 | 0.8333 → **0.8391** |
| L = 512 | 0.8333 → **0.8394** |
| L = 512, amplitude 1.2 | 0.9361 → **0.9358** |

**Box-independent to 0.7%** across a doubling of L, and stable at both amplitudes — as it must be once ε_m = E/L³ drives
nothing.

**This confirms the drainage diagnosis.** Removing the one mode that lets ρ move converts an object that dissolved at
t = 1200 into one that is stationary at t = 30000.

### What this does and does not establish

**Does:** background drainage was the *entire* dispersal mechanism in the unpinned runs; with ρ fixed, as the quantum
theory fixes it, these objects are stable on every timescale reached. The pinned F is also **box-independent**
(0.834 / 0.846 / 0.844 across L = 256/384/512), as it must be once ε_m = E/L³ no longer drives anything.

**Does not:** establish a radiative lifetime. **The box is still periodic, so radiation that leaves returns**, and this
is exactly the review's original warning now applying to the pinned runs. What the data bounds is *net* loss, not gross
radiation. The relevant observation is that the non-core fraction has remained at its initial ≈16% (1 − 0.8333 =
0.1667) rather than growing — so there is no net accumulation in the radiation bath, and the object equilibrated with
whatever bath exists almost immediately rather than feeding it. **The exp(−c/ε) rate of §5 remains unmeasured**, and
measuring it needs an absorbing boundary, which this code does not have.


---

## Correction from the round435 audit: the pin is not the loop

**The inference above — that the pinned runs are "the physically meaningful ones, because one loop fixes ρ anyway" —
is invalid, and is withdrawn.** **[Theorem]** Freezing k = 0 leaves **every k ≠ 0 mode of σ massless**, so the 1/r
binding is fully intact in those runs, whereas the one-loop potential gives σ a mass **at all k**. The pinned runs are
evidence about **the classical theory with its zero mode removed** — a third theory, neither C nor D. **No local
mechanism removes k = 0 alone.**

What survives unchanged: the drainage diagnosis itself (τ ∝ L^1.5, exact dx-independence, abolished by the pin), and the
fact that **one loop does stop the drain**, since a local potential gives mass at all k. So the drainage is absent from
the physical theory — but the pinned runs are not a measurement *of* that theory.

**Two further corrections:**

- **"Finite-volume artefact" is right only for one object in otherwise empty space.** **[Theorem]** At finite mean
  density the drain time is **ρ/√ε̄ = 1/√(4πG_eff ε̄)** — the free-fall time — **independent of L**. The drain is
  physical in any cosmological setting; only the box-set value for an *isolated* lump is an artefact.
- **§4's orbital stability belongs to the classical theory only.** **[Theorem, standard Schrödinger–Newton numbers]**
  R₉₉m ≈ 9.9/(N_pα) and binding per quantum ≈ 0.16(N_pα)² with α = G_eff m². Fitting inside the Yukawa range
  R < 1/m_σ needs N_pα ≳ 1.6, i.e. binding ≈ 40% of the rest mass, where the non-relativistic reduction that *produced*
  the Choquard equation fails. For R ≫ 1/m_σ, σ exchange becomes a **contact** attraction and the reduction is exactly
  the **focusing cubic NLS §4 excluded** — supercritical and unstable in 3D. What plausibly remains are ordinary
  oscillons of 1–6 Compton wavelengths at ε ≳ 0.2, where exp(−c/ε) is **not** small, so §5's long-lifetime argument goes
  too.
- **§5's radiation estimate covers single-σ emission only.** The σ²φ² vertex exists because m² ∝ (ρ+σ)², and
  **φφ → σσ carries no form-factor suppression.**
- **Wording:** "radiate" and "persist indefinitely" cannot both be asserted. The honest claim is no decay above a stated
  bound over a stated time — weak in a periodic box, where the radiation returns.

---

## CORRECTION (round439): §§1–3 above are scoped far more narrowly than they were written

Challenged on the claim that matter cannot be stable, I checked round412 and round420. **They establish stable matter
in three dimensions, and this report's framing contradicts them wrongly.**

**What round412/420 actually established** (15-field reduced sector, smooth limit):

- Stationary lumps on a branch parameterised by **charge J and frequency ω**, solved at 840 fixed charges across
  d = 1…6.
- **Stability by the Vakhitov–Kolokolov criterion: stable wherever dJ/dω < 0**, unstable elsewhere (rates 3e−3…1.5e−2).
- **Dense full-spectrum checks confirm the stable points, including d = 3, ω = 0.27.**
- The J ∈ [52, 95] instability is an **internal-cell (y-residue) mode, not spatial**: 24 spatial perturbation runs
  (l = 1, l = 2 m = 0, l = 2 m = 2, noise) all decay at |λ| ≤ 2.4e−3 while the internal mode grows at 0.0156–0.0310.
- **Objects form spontaneously and land on this branch** (round420): within 3% in energy when dilute; two charge-135
  lumps merge to charge 251 at E = 76.10, ω = 0.2256 against the branch's 74.82, 0.2277.

### Where each claim here actually applies

| claim above | true scope | bears on the solved branch? |
|---|---|---|
| §1 "Derrick is prohibitive" | **static** solutions only | **No.** These oscillate at ω ≈ 0.2–0.4. Evading Derrick by time dependence is exactly how Q-balls, boson stars and oscillons exist |
| §2 "nothing persists", R(t) ≥ t/3 | the **zero** background, generic data | **No.** The solutions sit at finite amplitude on a non-zero background |
| §3 "they are not Q-balls" | the **full 625-component theory**, where Z₅ is discrete | **No.** Round412 works in the 15-field reduced sector, whose stability operator carries a **Coriolis term** — the signature of a complex-field Q-ball analysis with an exact U(1) and a genuinely conserved J |

**§2's "so there are no oscillons, breathers or Q-balls" is wrong as written.** It is a statement about the X = 0
background that was phrased as a statement about the theory. §3's heading is likewise wrong without its qualifier.

### The real open question this exposes

The two results are not in conflict, but their junction is a genuine physics question that neither round settled:

> **Does the reduced sector's U(1) survive in the full theory?** Round436's vertex-set computation found that **no
> continuous symmetry is consistent with the full set of mod-5-neutral quartics**. If the 15-field truncation's U(1) is
> among those broken, then J is only approximately conserved, the truncation is not protected, and the VK-stable
> Q-balls become **long-lived oscillons that slowly leak charge** rather than eternally stable objects.

That is a refinement, not a refutation: **linear stability at d = 3 stands either way**, since it is a property of the
linear operator and does not require exact charge conservation. What is at stake is whether "stable" means eternal or
means long-lived with a nonperturbative leak rate — which is precisely the exp(−c/ε) question that the ρ-drift finding
left untested.

**The ρ-drift result (§5 below, and round437) remains correct and is not in tension with any of this**: it explains why
the *simulations* showed dissolution without implying the branch is unstable.
