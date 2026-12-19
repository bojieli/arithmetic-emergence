# Round 439 — Is the Q-ball charge exactly conserved? The U(1) question made measurable

## Why this round exists

Challenged on whether matter can be stable, I checked and **round412/420 are right: d = 3 stability is validated**
(Vakhitov–Kolokolov, dJ/dω < 0, dense full-spectrum confirmation at ω = 0.27; the J ∈ [52,95] instability is an
internal-cell mode, with 24 spatial perturbations decaying at |λ| ≤ 2.4e−3). Round431's framing contradicted that
wrongly and has been corrected — **Derrick forbids *static* solitons, and these oscillate at ω ≈ 0.2–0.4**, which is
exactly how Q-balls evade it.

That correction left one genuine question at the junction of two established results:

> Round412's stability analysis lives in a reduced sector with an **exact U(1) and conserved charge J**. Round436's
> vertex-set computation found that **no continuous symmetry is consistent with the full set of mod-5-neutral
> quartics**. If that U(1) is among the broken ones, J leaks and the VK-stable Q-balls are **long-lived oscillons**
> rather than eternal objects.

## The diagnostic was already in the code

Reading the CUDA kernel, the logged quantities `N1` and `N2` are computed as

    a_i = (circulant S_i) * x ,   n_i += a_i · p        i.e.  **Q = xᵀ T p**

which is the Noether charge of a rotation generator T in field space. The generators are

    **S1[k] = sin(2πk/5)** ,  **S2[k] = sin(4πk/5)**

the imaginary parts of the Z₅ characters ω^k and ω^{2k}. **So N1 and N2 are exactly the Noether charges of the U(1)
phase rotations of the counter-Fourier modes X̂₁ and X̂₂** — precisely the symmetries round436 predicted cannot all
survive the full vertex set. The question is therefore directly measurable as **drift in N2**, with no new tooling.

**The stable-branch object is pure sector 2:** N2 = 38.395792 against the solved J = 38.395782 (1 part in 10⁶,
consistent with discretisation), while **N1 ≈ −2×10⁻⁹**, i.e. zero. So a single charge is at stake.

## Preliminary bound

Over t = 2500 → 2800 at N = 256, dx = 2.0, pinned, ball start from sol1.0 (J = 38.3958, ω = 0.394592):

    N2 = 38.395792 at every sample, constant to six decimals
    ⇒ **|dN2/dt| < 4×10⁻¹⁰** (a bound, not a measurement)

Two runs to T = 200000 are extending this baseline ~70×: **r439_leak_j38** (sol1.0, J = 38.3958) and
**r439_leak_j44** (sol1.2, J = 44.4771, ω = 0.385336). Both are **below** the J ∈ [52,95] instability window, so both
should be stable by round412 — any drift is charge leakage, not the known internal mode.

## What each outcome would mean

| result | interpretation |
|---|---|
| N2 exactly flat to 10⁻¹⁰ over 2×10⁵ | the U(1) is **effectively exact** in this sector; the Q-balls are genuine and round436's no-U(1) result does not reach the charge that labels them |
| N2 drifts at a measurable rate | the charge leaks; "stable" means **long-lived**, and the rate is the quantity to compare against Segur–Kruskal/Fodor exp(−c/ε) |
| drift falls steeply with amplitude | consistent with a **nonperturbative** leak, the oscillon picture |

**Caution carried forward from round437:** the two runs differ in amplitude *and* in J. They bound the leak but cannot
separate those two dependences, so no exponent should be read from a two-point comparison. Pinning removes ρ-drift,
which is what made the earlier dissolution measurements meaningless.

**Note on scope:** `form.py` evolves the 25-component sector (C = 25·NY), not round412's 15-field reduced sector, so
this tests charge conservation in a *larger* sector than the stability analysis assumed — which is the right direction
for the question being asked.

---

## Result: no measurable charge leakage in the 25-component sector

Fitting N2 at full precision from the jsonl (481 samples, t = 0…4800), both stable-branch objects show a statistically
enormous but physically tiny drift — **and the two agree too well to be physics:**

| run | J | relative dN2/dt | relative dE/dt |
|---|---|---|---|
| r439_leak_j38 | 38.3958 | **+1.23×10⁻¹⁴** | −1.455×10⁻¹⁰ |
| r439_leak_j44 | 44.4771 | **+1.19×10⁻¹⁴** | −1.435×10⁻¹⁰ |

**Two independent arguments show the charge drift is numerical, not leakage:**

1. **The relative rates are universal.** Two different objects — different amplitude, different J, different ω — drift
   at relative rates agreeing to **3%**. Physical charge leakage driven by symmetry-breaking vertices would depend on
   amplitude and charge; round-off accumulation scales with the quantity being tracked, which is what is seen.
2. **Energy, which the exact dynamics conserves, drifts 10⁴× faster.** dE/dt is −1.4×10⁻¹⁰ relative per unit time
   (−1.2×10⁻⁵ absolute over t = 5230). That drift is *definitively* integrator error, and **the charge is conserved
   ten thousand times better than the integrator conserves energy.** A physical leak hidden four orders of magnitude
   below the scheme's own energy error would be undetectable in principle, let alone claimed.

    **Bound: |relative dN2/dt| ≲ 1.2×10⁻¹⁴ per unit time, consistent with zero.**
    Total spread over t = 4800: 3.3×10⁻⁹ absolute, 8.6×10⁻¹¹ relative — float64 round-off territory.

**So the U(1) labelling the Q-ball branch is conserved to numerical precision here**, and round436's "no continuous
symmetry survives the full vertex set" does *not* reach it in this sector. At this level the objects are genuine
Q-balls, not slowly-leaking oscillons.

### The caveat that matters, and the decisive test

`form.py` with the default **NY = 1 evolves only 25 of the 625 components**. If the U(1)-breaking vertices involve
components outside that set, then **the 25-sector is a consistent truncation that preserves the charge**, and the
breaking would appear only in the fuller theory. The null result above is then a statement about the truncation, not
about the model.

`--NY 5` raises this to **C = 25·NY = 125 components**, bringing in the y-direction. The object initialises there
cleanly (N2 = 38.395876, N1 ≈ −4.9×10⁻¹⁶), so the same drift fit applies directly. **If N2 drifts at NY = 5 while it
does not at NY = 1, the breaking lives in the y-components and the leak rate is measurable; if it does not drift, the
charge survives in a sector five times larger and the Q-balls look robust.** Running now.

> **Method note.** The 76σ drift at NY = 1 is exactly the kind of result that four earlier sections of round437 would
> have reported as a finding. It is significant, reproducible, and numerical. **Checking it against the integrator's
> own energy error — a quantity whose exact conservation is known — is what distinguished the two**, and that check
> cost one command.

---

## CORRECTION: the measurement above is vacuous, and the "tension" was never physics

A review found the error, and it is decisive. **Every r439 run above was launched with `--rule rev`** (confirmed in
`runs/r439_leak_j38.args.json`: `"rule": "rev"`; it is also `form.py`'s default).

**There are two potentials in this project and I treated them as one.** `round406/lift/report.md` defines

    **V_new = [V(X) + V(TX)]/2** ,  T flipping the sign of the k = ±1 counter-Fourier amplitudes

and says in so many words: *"This is an imposed continuous symmetry. The model no longer has the original complete
nonlinear selection rule."*

**Under V_new the U(1) is exact by construction.** T-invariance forces every surviving quartic to have an even number
of odd labels, hence an even label sum; a sum ≡ 0 mod 5 with magnitude at most 8 must then be exactly 0. So
X̂_k → e^{ikα}X̂_k is a symmetry of V_new. **My flat N2 is an identity, not evidence** — I measured a symmetry that had
been imposed by hand and reported it as a finding about the model. The N1 ≈ −2×10⁻⁹ I noted is likewise just what
`rev` gives.

**And round436's no-U(1) result applies to the original V, which V_new is not.** The tension I posed — "does the
reduced sector's U(1) survive?" — dissolves: under `rev` it is imposed, under `orig` it does not exist. No physics
question was ever at stake.

### A proof that replaces round436's search, and strengthens it

For an internal generator A (antisymmetric), the X_i³X_j coefficient of δV is **½ A_ij (M_ii − M_ij)**. Verified
directly on the 625 operator:

    diagonal **uniformly 6/8 = 0.75** ; off-diagonals ∈ {−1/8, 0}, **all ≤ 0** ; **min(M_ii − M_ij) = 0.75 > 0**

so vanishing of that coefficient forces A_ij = 0 for every i ≠ j, and an antisymmetric matrix with no off-diagonal part
is zero. **The original theory has no continuous internal symmetry whatsoever** — stronger than round436's exhaustive
search, which only covered U(1) charge assignments on the counter labels, and obtained in one line instead of a
computation.

### What actually happens under the original rule

Round406 already measured it: **the initially empty k = ±1 pair grows to 0.24–0.28 of the object's amplitude within 800
time units**, against below 3×10⁻¹⁴ under `rev`. So:

- **"Linear stability holds either way" was wrong.** Under `orig` there is **no stationary background to linearise
  about**. The sum-±5 terms (2,2,0,1) and (2,2,2,−1) are **linear in X̂_{±1}**, so they act as a **source**, not as a
  perturbation of the spectrum, driving the k = ±1 fields at 2ω and 3ω.
- **The radiation channels are open across the whole branch.** With m₁ = 0.3594 (lightest k = ±1) and m₂ = 0.4156
  (constituent), 2ω exceeds m₁ for every ω > 0.18.
- **Segur–Kruskal suppression holds only at the weak end**, with form factor ~exp(−πk_rad/2κ), κ = √(m₂²−ω²):

| ω | k_rad/κ | suppression |
|---|---|---|
| 0.3946 (sol1.0) | 5.4 | exponentially small |
| 0.27 (the confirmed stable point) | 1.3 | **order unity** |
| 0.2277 (the merged object) | 0.8 | **none** |

- **The consequence is worse than "eternal versus long-lived":** a radiating object **drifts down the branch into the
  J ∈ [52,95] window and dies abruptly.**

### Consistency of the truncation, settled analytically

The criterion is that the subspace be closed under the cubic map of the equation of motion □X = ½X∘M₀(X∘X); a
sufficient condition is that it be the **fixed set of a symmetry subgroup** (Palais, symmetric criticality).
**Under `rev` the 15-field sector is the fixed set of T together with y- and w-translations — consistent and
protected. Under `orig`, T is not a symmetry and Z₅ has no proper subgroup, so nothing protects the restriction**, and
it fails at quadratic order through the source term above.

> **The deepest point of the review.** The monomials that break the U(1), that break closure of the sector, and that
> make the counter arithmetic "mod 5" rather than integer **are the same monomials**. **Stable matter and finite
> arithmetic are in direct conflict in the nonlinear sector** — you can have the Q-balls or the mod-5 selection rule,
> not both. That is a structural statement about the construction, and it is the sharpest thing anyone has said about
> it this session.

**Runs now going under `--rule orig`** (r439_orig_j38, r439_orig_j44, T = 20000) to measure the fate directly rather
than re-deriving it.

**What this round establishes, corrected:** nothing about the model. It establishes that I ran a test of an imposed
symmetry, and that the question it was meant to answer was already answered in round406's records.

---

## THE MEASUREMENT, DONE PROPERLY: the original rule destroys the objects

Same profiles, same box, same pin, same integrator — only `--rule orig` instead of `rev`.

| | `rev` (U(1) imposed) | **`orig` (the real rule)** |
|---|---|---|
| N2, sol1.0 (J = 38.3958, ω = 0.3946) | 38.395792, flat | **38.3958 → 29.2797 by t ≈ 6770 (−23.7%)** |
| N2, sol1.2 (J = 44.4771, ω = 0.3853) | 44.477105, flat | **44.4771 → 32.4518 (−27.0%), halves by t = 5070** |
| N1 (k = ±1 charge) | ≈ 10⁻¹⁶ | **fills from zero to −2.28 and −2.56** |
| relative dN2/dt (early) | ≤ 1.2×10⁻¹⁴ | **−2.146×10⁻³ and −2.179×10⁻³** |
| energy | conserved | **conserved to 0.13% and 0.055%** |
| bound fraction F | 0.84 / 0.93, steady | 0.833 → 0.742 → **lump finder loses the object (nan)** |

    **the charge leaks 1.8 × 10¹¹ times faster under `orig` than the `rev` bound allows**

### Why this is unambiguous

**Energy is conserved to ~0.1% while charge falls by a quarter.** Time translation is unbroken, so the integrator is
working; the U(1) is broken, so its charge is not conserved. **That is the signature of symmetry breaking rather than
numerics, and it needs no argument from drift ratios** — unlike the vacuous `rev` measurement above, where I had to
infer the numerical origin by comparing against the integrator's own energy error.

**N1 filling from 10⁻¹⁶ to order 1 is round406's measurement reproduced**: the sum-±5 terms (2,2,0,1) and (2,2,2,−1)
are *linear* in X̂_{±1}, so they **source** the empty sector rather than perturbing a spectrum. There is no stationary
background to linearise about, exactly as the review said.

### What this settles

> **"Stable matter at d = 3" holds only under the revised rule, where the U(1) was imposed by hand.** Under the
> original rule — the rule whose selection rule *is* the mod-5 arithmetic — these objects lose a quarter of their
> charge within t ≈ 6800 and half by t ≈ 5000. They are not Q-balls and not long-lived oscillons; they are **transient**.

This is the structural conflict measured rather than argued: **the monomials that make the arithmetic finite are the
monomials that dissolve the matter.** Round412/420's stability analysis is correct and remains correct — it simply
describes V_new, a different theory from the one that produces mod-5 arithmetic.

**Caveat kept deliberately:** both runs start from profiles solved in the *revised* rule, so part of the early transient
is relaxation away from a state that is not a solution of `orig` at all. **That makes these rates upper bounds on
lifetime, not measurements of a decay constant** — the clean version needs profiles solved in `orig`, which the review
notes may not exist as stationary objects in the first place. The qualitative verdict (transient, not stable) does not
depend on that distinction; any quoted rate does.

---

## CORRECTION 2: the objects are metastable, not transient — and N2 oscillates rather than decays

Extending the `orig` runs to t ≈ 12 000 and looking at the trajectory rather than its endpoints overturns the verdict
above.

**N2 is strongly oscillatory, and N1 anti-correlates with it.** For j38: 38.4 → 28.9 → 36.0 → 28.7 → 36.9 → 28.3 → 32.6,
a period of roughly 3500 with excursions of ±25%. **Charge sloshes between counter-sectors 1 and 2**; it does not
simply leak. My "N2 halves by t = 5070" was **an oscillation trough misread as a decay milestone** — the same endpoint
reasoning the previous section warned against.

The quantity to watch is the **sum**, and after the initial relaxation it decays slowly:

| | j38 (ω = 0.3946) | j44 (ω = 0.3853) |
|---|---|---|
| N1+N2 total change | 38.40 → 24.68 (−35.7%) | 44.48 → 25.76 (−42.1%) |
| **late-time (t > 6000) relative d(N1+N2)/dt** | **−3.54×10⁻⁶ per unit t** | **−1.67×10⁻⁶ per unit t** |
| **e-folding time** | **2.8×10⁵** | **6.0×10⁵** |
| object at end | nl = 1, never lost | nl = 1, but F reached **0.0000** and recovered |
| F | 0.833 → 0.625 (min 0.355) | 0.930 → 0.246 (min 0.000) |
| energy drift | −0.145% | +0.005% |

**Corrected verdict: the objects are metastable with e-folding times of order 10⁵ — 23 to 50× the simulated span —
not transient.** They survive the whole run. **This is the long-lived oscillon picture, which is what Segur–Kruskal
predicts**, and it is a much better outcome for the model than "the objects dissolve".

**What the earlier section got right:** the U(1) *is* broken under `orig` (N2 varies by ±25% where `rev` holds it to
10⁻¹⁴), the k = ±1 sector *does* fill from zero, and energy stays conserved throughout, so none of this is numerics.
**What it got wrong:** reading the initial relaxation — the object adjusting away from a profile solved in a *different
potential* — as the decay rate. The caveat was recorded and then not applied.

**What cannot be concluded.** The late-time rates run **opposite** to the suppression ordering (j44, the less
suppressed, decays slower), but the two objects shed different amounts in the transient and j44 briefly vanished from
the lump finder, so they are not comparable at late times. **No ω-dependence should be read from this pair**, and the
suppression table remains a prediction awaiting a proper test — which needs profiles solved in `orig`, if stationary
ones exist there at all.

> **Third rate claim walked back tonight, and for the same reason each time: a number quoted before establishing what
> the comparison held fixed.** Here the fix was to look at the trajectory instead of its endpoints, which took one
> script and overturned the conclusion.

---

## Sector size: two controls closed, and a result that qualifies the lifetime

**(1) The timestep control is dead and superseded.** `r439_dt_fine` (N = 512, dx = 1.0) failed with
`OutOfMemoryError` — 10.7 GB requested on top of 144 GB already allocated. It was meant to test whether the `rev`
charge drift is round-off, which is now established three other ways (universal relative rates across different
objects; energy drifting 10⁴× faster; and the NY = 5 check below). **Not worth re-running at a feasible size.**

**(2) NY = 5 under `rev`: the charge is conserved in the 125-component sector too.**

| sector | rel dN2/dt | rel dE/dt |
|---|---|---|
| NY = 1 (25 components) | +1.30×10⁻¹⁴ | −4.00×10⁻¹¹ |
| **NY = 5 (125 components)** | **+2.00×10⁻¹⁴** | −1.39×10⁻¹⁰ |

Charge drift rises 1.5× while the integrator's energy drift rises 3.5×, so the charge stays at round-off in the larger
sector. **This is the expected result, not a discovery**: under `rev` the T-averaging makes the U(1) exact in the *full*
theory, so no sector can break it. It closes the question I had posed — "does the breaking live in the y-components?" —
by confirming the question was ill-posed for `rev`.

**(3) NY = 5 under `orig`: a much shorter oscillation period, and a loss rate not yet measurable.**

**I first wrote that this run "loses charge an order of magnitude faster", from N2 = 30.15 at t = 100 against t ≈ 1900
for the same value in the 25-component run. That was wrong, and wrong the same way as Correction 2 — I compared an
oscillation trough to a trough-crossing time.** At t = 200 the NY = 5 run has recovered to **N2 = 37.19**. It is
oscillating, with a period near **200 rather than 3500**.

**What is real:** the 125-component sector oscillates roughly 17× faster, which is a genuine structural difference —
more components, more channels, faster exchange.

**What is not yet established:** any statement about net loss. Comparing sums, NY = 5 is at −3.9% by t = 200 while
NY = 1 is at −8.7% by t = 15000, which *would* imply a far faster rate — but one period is almost entirely initial
transient, and the transient is exactly what Correction 2 showed must be discarded. **A net rate needs many periods.**

> **The metastability result is therefore still open, not overturned.**

**Proper fits (late half only, transient discarded), with significances:**

| sector | late relative d(sum)/dt | e-folding | significance |
|---|---|---|---|
| 25 components (t = 0…19080, fit from 9540) | −4.94×10⁻⁶ /t | **2.0×10⁵** | **3.1σ** |
| 125 components (t = 0…1730, fit from 870) | −6.11×10⁻⁵ /t | **1.6×10⁴** | **1.3σ** |

**The 125-component lifetime looks ~12× shorter, but at 1.3σ it is not established** — that run is at t = 1730 of
20000. **And the 25-component figure itself moved from 2.8×10⁵ to 2.0×10⁵ as data accumulated**, which is what 3.1σ
should feel like: the earlier value was quoted with more confidence than it had. **Quote these as order-of-magnitude
with the significance attached, never as a lifetime.**

> **Fourth oscillation-trough misread of the session.** The pattern is now unmistakable: in an oscillating system,
> *every* single-sample comparison I make is wrong, and the only reliable statement is a fit over many periods with the
> transient discarded. Recording it here because the error recurred *within an hour* of my writing the correction that
> diagnosed it.

---

## Method: the oscillation period is 880, and my "3500" was my own display stride

Autocorrelation of the detrended sum (25-component run, t = 20000, 2001 samples) gives a **dominant period of 880 at
autocorrelation 0.94**; the 125-component run gives **220 at 0.80**.

**I had reported ~3500, read off a table printed every 630 time units.** Sampling a period-880 signal at stride 630
**aliases** into an apparent beat near 3500. *The period I quoted was an artefact of my own print interval* — the same
class of error as reading E_tot agreement across different meshes as a control, one level further down: a property of
the instrument mistaken for a property of the system.

**Consequence for every rate in this report:** a fit window must span **≥ 5 periods**, and the transient must be
discarded first. Applying both:

| run | sector / box | t_end | periods in fit window | late relative d(sum)/dt | e-folding | sig |
|---|---|---|---|---|---|---|
| r439_orig_j38 | 25 comp, L = 512 | 20000 (complete) | **11.4 ✓** | −5.318×10⁻⁶ | **1.9×10⁵** | **3.5σ** |
| r440_ny5_orig | 125 comp, L = 384 | 4820 | **11.0 ✓** | −1.713×10⁻⁵ | 5.8×10⁴ | 1.7σ |
| r441_box256 | 25 comp, L = 512 | 4410 | 2.5 ✗ | −1.724×10⁻⁵ | — | 1.5σ |
| r441_box384 | 25 comp, L = 768 | 1290 | 0.7 ✗ | −1.716×10⁻⁴ | — | 2.5σ |

**Exactly one number in this project's lifetime work is currently trustworthy: e-folding 1.9×10⁵ at 3.5σ, for the
25-component truncation in an L = 512 box.** The 125-component run hints at ~3× shorter but sits at 1.7σ. The
box-dependence runs have no verdict at all; the earlier sign flip between two runs of *identical configuration*
(+2.98×10⁻⁵ at t = 3170 against −5.32×10⁻⁶ at t = 20000) is explained by the shorter one having only 1.8 periods in its
window.

> **Standing rule for this system, now demonstrated rather than asserted:** it oscillates, so *no* statement from a
> single sample, an endpoint pair, or a fit spanning under five periods has survived scrutiny tonight — five such
> claims were made and all five were withdrawn. **Measure the period first, then fit.**

## The oscillation is a harmonic series, and it is 42% of the signal

Autocorrelation peaks above 0.30, both runs:

| run | periods found (autocorr) |
|---|---|
| 25 comp, t = 20000 | **880** (0.94), **220** (0.87), **1760** (0.87), **660** (0.87) |
| 125 comp, t = 5970 | **890** (0.82), **220** (0.82), **670** (0.78), **1110** (0.68) |

**All are multiples of a 220 fundamental** (220, 3×, 4×, 8×), and the two sector sizes share the same structure — so
the oscillation is intrinsic to the dynamics, not to the truncation.

    detrended peak-to-peak swing: **13.7 on a mean of 30.8** — i.e. **42% of the quantity being measured**

**This is why every rate has been so hard to establish.** A trend of −1.6×10⁻⁴ accumulates 1.6 units over t = 10000,
about a quarter of one swing amplitude. Two thousand samples buy only 3.5σ against that. **Any claim from fewer than
~10 of the longest period is noise**, which retroactively explains all five withdrawn rate claims in this report.

**Sufficiency, by run:** 25 comp has 22.7 of the 880 and 11.4 of the 1760 — **adequate**. 125 comp has 27 of the 220 but
only **5.4 of its 1110** — **marginal**, and its 1.7σ figure should not be quoted until t ≳ 10000.

## What the user's question established: the object is not decaying

Asked what "leak" could mean in a periodic box where nothing can escape, the answer is that **it cannot mean escape, and
my usage was wrong.** Separating the quantities on the completed 25-component run (t = 0…20000):

| quantity | late slope | significance | reading |
|---|---|---|---|
| total charge N1+N2 | −1.597×10⁻⁴ | **3.5σ** | genuinely declining |
| total energy | −1.154×10⁻⁷ | 1.9σ | conserved (integrator error) |
| **bound fraction F** | −3.571×10⁻⁶ | **0.9σ** | **no measurable decay** |

**The object is present in 201 of 201 samples; nl never reaches 0.** F falls 0.83 → ~0.52 in the initial relaxation and
then stops, oscillating about 0.52 with no significant trend over the last 10 000 units.

> **Two distinct phenomena were conflated under "leak".** (1) **Charge non-conservation**: pointwise, everywhere,
> because the sum-±5 vertices do not conserve it — *no transport, nothing escapes*. The energy control proves it: same
> sealed box, energy conserved, charge not, the difference being which symmetry survives. (2) **The object dissolving
> into waves**, which is box-dependent and, in a periodic box, **reversible** — radiated waves return and the object
> re-forms, which is what the 42% oscillation in F is.
>
> **So the e-folding time of 1.9×10⁵ is the charge non-conservation timescale, NOT the object's lifetime. The object
> shows no measurable decay over 1250+ of its own internal periods.** This is a materially more favourable result than
> anything earlier in this report, and it was obtained by being asked what the word meant.

**Caveat that keeps the box test alive:** persistence in a periodic box is partly a box property, since dissolution is
reversible there. In infinite space the radiation would not return. The L = 512/768/1024 series tests exactly that.
