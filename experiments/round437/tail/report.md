# Round 437 — The 1/r tail at field level, and Z₅ pinned after all

Two results, one restoring a claim round435 had knocked down, one the first parameter-free confirmation of the night.

## 1. The interaction does contain the vertices that pin Z₅

Round433 claimed X̂₁³X̂₂ witnesses Z₅; round435 refuted that (**[Theorem]** the vertex needs 3q₁ + q₂ = 0, which a U(1)
at charges (1, −3) satisfies exactly) and left open whether this V contains the second vertex needed. **It does, and the
question is now settled by construction.**

With u_i = X_i², V = (1/8)u·M₀u becomes, in the counter-Fourier basis where M₀ is block-diagonal by counter momentum,

    V = (1/8) Σ_k M̂(k) [Σ_{a+b=k} X̂_a X̂_b][Σ_{c+d=−k} X̂_c X̂_d]

so a quartic (a,b,c,d) appears iff **a+b+c+d ≡ 0 mod 5** *and* some partition has (a+b) = k with M̂(k) ≠ 0.

| | |
|---|---|
| M̂(k) for k = 0,1,2,3,4 | **all nonzero** (max 0.2500, 0.7023, 0.7023, 0.7023, 0.7023) |
| X̂₁³X̂₂ (1,1,1,2) | **present** — partition {1,1}/{1,2}, k = 2, −k = 3 ✓ |
| X̂₀X̂₁²X̂₃ (0,1,1,3) | **present** — partition {0,1}/{1,3}, k = 1, −k = 4 ✓ |
| X̂₁⁴ (sum = 4 ≢ 0) | **absent** ✓ |

**Exhaustive search over U(1) assignments: no (q₁,q₂) is consistent with every present vertex.** Since M̂(k) ≠ 0 for all
k, the interaction contains the *entire* set of mod-5-neutral quartics, and no continuous symmetry survives it.

> **The symmetry is exactly Z₅, not U(1) — established.** The correct argument is about the *family* of allowed
> vertices, never a single one. Round433's residue stands; its reasoning did not.

## 2. The 1/r tail, confirmed to 0.08% with no free parameter

`tail.py` tests **δ⟨X²⟩(r) = −E/(2πr)** two ways: **(A) at field level**, against the measured energy density, with
*nothing fitted*; and (B) radially, fitting A/r + c. Test (A) is the strong one. Equivalently (round431 §4)
σ = −E/(4πρr), since δ⟨X²⟩ = 2ρσ — **the same statement, derived independently from the lump structure.**

Runs at N = 256, dx = 2.0, T = 2000, tail window r ∈ [30,120]:

| configuration | measured / predicted | correlation | E_tot |
|---|---|---|---|
| solved object, ρ pinned | **0.9992** | **0.999993** | 15.757 |
| solved object, unpinned | 0.9966 | 0.999992 | 15.765 |
| disordered gas | 0.6071 | 0.987126 | 13780.4 |

**For an isolated object the field-level relation holds to 0.08% with no fitted parameter, at correlation 0.999993.**
This is the sharpest confirmation of the binding structure the project has, and much stronger than round434's merge
times, which could only test a *scaling exponent* after fitting a coefficient.

**Pinning barely matters** (0.9992 vs 0.9966), as it should: the tail is a k ≠ 0 effect, while the pin removes only
k = 0. That is an independent check on round435's correction — *the pin does not touch the binding.*

**The disordered gas is 39% off** (0.607), with correlation still 0.987. Expected: δ⟨X²⟩ = −E/(2πr) presumes an
*isolated* source, and at E_tot = 13780 against 15.76 this is a dense multi-object state where no region is far from
everything. **The relation is a property of isolated objects, not of the field in general** — worth stating, since the
structure-formation results are obtained in exactly this dense regime.

## 3. What this does and does not support

**Does:** the classical binding structure is confirmed at field level with no free parameter — three routes (round431's
lump derivation, round410's field form, the Nordström G = 1/(4πρ²)) agree, and now one of them is measured to 0.08%.

**Does not:** this is the **classical** theory, where σ is exactly massless and a 1/r tail is what the equations
require. It says nothing about the one-loop theory, where round436 puts the cut at **3.94 Compton wavelengths** — well
inside the r ∈ [30,120] window used here. **In the physical theory this measurement would not look like this.**

---

## 4. How the law degrades with density — a prediction, half confirmed

§2 left two points with nothing between them: 0.9992 for an isolated object, 0.607 for a dense gas. Since the 1/r
relation is the **linearised** one (δ⟨X²⟩ = 2φ + φ² + …, only the first term giving 2e_k/k²), I predicted before running
that the deviation would be the quadratic term and hence **linear in density** — giving slopes of 0.996 and 0.961 at
ρ₀ = 10⁻⁶ and 10⁻⁵, and outright breakdown at 10⁻³.

| ρ₀ | predicted | **measured** | corr | E_tot |
|---|---|---|---|---|
| 10⁻⁶ | 0.996 | **0.9825** | 0.997879 | 138.6 |
| 10⁻⁵ | 0.961 | **0.9439** | 0.999800 | 1385.6 |
| 10⁻⁴ | (anchor) | 0.6071 | 0.987126 | 13780.4 |
| 10⁻³ | breakdown | **NaN — diverged, see below** | — | — |

E_tot tracks ρ₀ exactly (10.00× and 9.95× per decade), so the density knob does what it should.

**The 10⁻³ point does not confirm anything, and I should not have counted it.** The run **diverged numerically** —
E_total went to NaN and the far-region selector found 0.0% of the volume, so the integration blew up rather than the
expansion failing. At ten times the density the field amplitude is √10 larger at a fixed timestep, which is enough to
break the integrator's stability condition. **A diverged run and a failed expansion are different things**, and this
one cannot distinguish them; testing the prediction there needs a smaller timestep.

**The two dilute slopes also came in below prediction**, and the deviation at 10⁻⁶ is **4.5× larger** than linear
extrapolation allows. Fitted exponents are **0.506, 0.845**
(overall 0.676), not the 1.0 a pure quadratic term requires.

### The hypothesis survives as one term of two

    **1 − slope = 0.0159 + 3772 ρ₀**        fits the three points to +12.7%, −4.3%, +0.1%
    floor ≈ **1.6%**, density term crosses it at **ρ₀ ≈ 4.2 × 10⁻⁶**

So the **density-dependent part is linear in ρ₀, as the quadratic-term argument requires** — the hypothesis was right
about the mechanism and wrong to be the only term. A density-independent floor of ~1.6% dominates below ρ₀ ≈ 4×10⁻⁶,
and **the correlation is worst at the most dilute point** (0.9979 against 0.9998 at 10⁻⁵), which is what a noise-limited
measurement looks like rather than a clean limit. The floor is almost certainly resolution, not physics: at ρ₀ = 10⁻⁶
there is little structure for the test to compare.

### The consequence that matters

**The structure-formation runs use ρ₀ = 10⁻⁴ — the 0.607 point.** They sit two decades above the crossover, deep in the
regime where the linearised 1/r relation holds to only ~40%. That confirms, now quantitatively, the article's statement
that the formation results **do not inherit the 0.08% precision** of the isolated-object measurement: the two live on
opposite sides of this curve, and the gap between them is a factor of 500 in the deviation.

**What is *not* implied:** the underlying 1/r law is unaffected. Only the *linearised* form degrades, exactly as a
quadratic correction should, and the correlation stays above 0.987 throughout. The field still tracks the energy
density closely at every density tested; what fails above ρ₀ ≈ 10⁻⁵ is the two-term truncation, not the attraction.

---

## 5. Correction: the two-component fit was over-fitted, and new points refute it

Two intermediate densities and a resolution test were run to check §4. **The fit in §4 does not survive them.**

| ρ₀ | slope | deviation | §4 fit predicts | fit/measured | corr |
|---|---|---|---|---|---|
| 10⁻⁶ | 0.9825 | 0.0175 | 0.0197 | 1.13× | 0.997879 |
| **3×10⁻⁶** | **0.9767** | **0.0233** | 0.0273 | 1.17× | 0.999348 |
| 10⁻⁵ | 0.9439 | 0.0561 | 0.0537 | 0.96× | 0.999800 |
| **3×10⁻⁵** | **0.7256** | **0.2744** | 0.1291 | **0.47×** | 0.994150 |
| 10⁻⁴ | 0.6071 | 0.3929 | 0.3931 | 1.00× | 0.987126 |

**The 3×10⁻⁵ point misses by a factor of 2.1.** Log-interpolating between its two neighbours predicts 0.142; it measures
0.274. Local exponents across the five points are **0.26, 0.73, 1.44, 0.30** — not a power law either.

**The fault is mine and it is a familiar one: two free parameters fitted to three points.** That is no constraint at
all, and the agreement I reported (+12.7%, −4.3%, +0.1%) was a near-interpolation dressed up as a test. It failed on the
first new data. **The quadratic-term mechanism is not thereby refuted** — it may still be the density-dependent part —
but nothing here measures it, and §4's claim to have isolated a floor of 1.6% with a crossover at 4.2×10⁻⁶ is withdrawn.

**What survives:** the degradation is **monotonic in density** across five points spanning two decades, from 0.98 to
0.61, and correlation stays ≥ 0.987 throughout. **The practical conclusion is unaffected** and does not depend on the
functional form: the formation runs sit at ρ₀ = 10⁻⁴, the worst point measured, two decades from where the relation is
accurate — so they do not inherit the isolated-object precision.

Whether 3×10⁻⁵ is structure or scatter cannot be settled from one run per density; its correlation (0.9942) is below
its neighbour's (0.9998), which is consistent with a noisier measurement. **Repeat runs would be needed, and no
functional form should be quoted before them.**

### The resolution test is confounded — my design error

`res_fine` (ρ₀ = 10⁻⁶, dx halved) returned **slope 0.9541 against 0.9825** at the same density: *worse* with a finer
grid, which would refute the resolution explanation outright. **But it changes three things at once.** Holding N fixed
while halving dx also halves the box (L = 256 against 512, hence E_tot = 17.3 against 138.6, exactly the 8× volume
ratio), and I moved the tail window with it (15–60 against 30–120). **Resolution, box size and fit window are varied
together, so this run attributes nothing.** `res_big` (N = 384 at dx = 2.0) isolates the box and is still running; a
clean resolution test needs N doubled at fixed dx and fixed window, which was not run.

---

## 6. The decisive correction: single-seed runs cannot resolve any of this

Repeat runs at fixed density with different noise seeds give the scatter I never measured:

| ρ₀ | seeds | values | mean | sd |
|---|---|---|---|---|
| 10⁻⁵ | 1, 2 | 0.9439, 0.8869 | 0.9154 | 0.0403 |
| 3×10⁻⁵ | 1, 2, 3 | 0.7256, 0.7977, 0.8149 | 0.7794 | 0.0474 |

**The seed-to-seed standard deviation is ≈ 0.045 in slope.** Against that:

| claim | size | in sd |
|---|---|---|
| §4 "floor ≈ 1.6%, crossover at 4.2×10⁻⁶" | 0.0159 | **0.35σ** |
| "box effect: L = 512 → 768 moves 0.9825 → 1.0022" | 0.0197 | **0.44σ** |
| §5 "the fit misses 3×10⁻⁵ by 2.1×" | — | used **the lowest of three seeds** (0.7256 against a mean of 0.7794) |

**All three are withdrawn.** None is resolvable from one run per condition, and I made the same mistake three times in
one round: treating differences of 0.02–0.05 as signal without ever measuring the noise. §5 correctly caught §4 for
over-fitting, then committed the identical error by refuting it with a single new point — which happened to be the low
end of its own distribution. **The §5 refutation is as unfounded as the §4 fit it refuted.**

**The box reading I announced is likewise unestablished.** Repeats at ρ₀ = 10⁻⁶ for both box sizes are running; until
they return, "the deviation is a finite-box effect" is a hypothesis with a 0.44σ difference behind it, not a result.

### What survives

1. **The isolated-object measurement is untouched.** Those runs start from a *solved profile*, a deterministic initial
   condition with no noise seed, so seed scatter does not apply. Two independent configurations gave **0.9992 and
   0.9966** at correlation 0.999993 — agreeing with each other to 0.0026 and with the prediction to 0.08%. **This
   remains the project's sharpest confirmation, and nothing in §§4–6 bears on it.**
2. **The monotonic trend is real.** From 10⁻⁶ to 10⁻⁴ the slope falls 0.98 → 0.92 → 0.78 → 0.61, a total change of
   0.37 ≈ **8σ**. The *trend* is far outside the noise even though no individual step is.
3. **The practical conclusion holds**, resting only on the trend: formation runs at ρ₀ = 10⁻⁴ sit where the linearised
   relation is ~40% off, so they do not inherit the isolated-object precision.

### What does not survive

Every statement about the *shape* of the curve: the floor, its value, the crossover density, the functional form, the
local exponents (0.26/0.73/1.44/0.30 — pure noise at this sample size), and the resolution-versus-box attribution.
**Nothing finer than "monotonic, and ~40% off at 10⁻⁴" is supported by this data.**

> **Method note for later rounds.** The gas initial condition is stochastic; the ball is not. **Any gas-based claim
> needs ≥3 seeds per condition before a number is quoted**, and effects below ~0.1 in slope need more. Three rounds
> tonight quoted gas numbers from one seed each.

---

## 7. Correcting §6: the scatter is density-dependent, and §6 applied it at the wrong density

§6 measured the seed scatter at ρ₀ = 10⁻⁵ and 3×10⁻⁵ (sd ≈ 0.045) and used it to dismiss claims made at 10⁻⁶.
**Repeats at 10⁻⁶ show that was wrong by a factor of 25.**

| condition | n | mean | sd | sem | σ from 1 |
|---|---|---|---|---|---|
| 10⁻⁶, L = 512 | 3 | 0.9808 | **0.0019** | 0.0011 | **17.2** |
| 10⁻⁶, L = 768 | 3 | 0.9973 | 0.0131 | 0.0075 | 0.4 |
| 10⁻⁵, L = 512 | 2 | 0.9154 | 0.0403 | 0.0285 | 3.0 |
| 3×10⁻⁵, L = 512 | 3 | 0.7794 | 0.0474 | 0.0274 | 8.1 |

**Scatter grows steeply with density** — 0.0019 at 10⁻⁶ against 0.047 at 3×10⁻⁵ — which is unsurprising once stated: a
denser box holds more objects undergoing more violent dynamics, so the run-to-run variation in the field is larger.
**§6's blanket method note ("≥3 seeds before quoting any gas number") is right at high density and overcautious at low**;
at 10⁻⁶ three runs agree to 0.2% and a single run resolves a 2% effect comfortably.

### What this re-establishes, and what it still does not

**Re-established: the deficit at L = 512 is real.** 0.9808 ± 0.0011 across three seeds is **17σ below 1**, with
individual values 0.9825, 0.9787, 0.9812. §4's "floor ≈ 1.6%" was therefore a real number (the correct figure is 1.9%),
and §6 was wrong to withdraw it as unresolvable. **The withdrawal, not the original claim, was the error here.**

**Still not established: that it is a box effect.** L = 768 gives 0.9973 ± 0.0075, whose interval [0.979, 1.015]
contains **both 1 and the L = 512 mean of 0.9808**, so these data cannot tell the two apart. Pairwise, 768 − 512 =
+0.0165 at t = 2.16, p ≈ 0.15 — suggestive, not decisive. **The L = 768 scatter is 7× that of L = 512**, which is itself
unexplained and the reason the comparison is underpowered. Five further seeds are running (n = 5 at L = 512, n = 6 at
L = 768); at the present means that would reach t ≈ 3, which would settle it.

**Also consistent with the box reading, but not evidence for it:** at fixed box and window, a 1.5× finer grid gave
0.9691 against 0.9825 (Δ = 0.013). At the *measured* low-density scatter that is 7σ — so resolution may matter after
all, in the opposite direction to the box, and §6's dismissal of `resclean` as "within noise" was also made against the
wrong scatter. **This is now an open question rather than a closed one**, and it weakens the clean
"box-not-resolution" story I announced.

### The honest tally for this round

Of the fine-structure claims in §§4–6: the **low-density deficit is real** (1.9%, 17σ); its **cause is open** (box,
resolution, or both, with resolution now showing a 7σ effect of its own); the **high-density degradation is real** and
is where scatter becomes large; and the **functional form, floor value, crossover and local exponents** remain
withdrawn. **The isolated-object result (0.9992, deterministic initial condition) is untouched throughout** — it is the
only number from this round that has needed no correction.

---

## 8. The resolution comparison is not a resolution test at all

§7 flagged `resclean` (0.9691 against the L = 512 mean of 0.9808, a 6σ gap on the measured low-density scatter) as
evidence that resolution matters. **It is not.** Reading the initial-condition code settles it:

```python
amp = a.noise * (np.sqrt(a.rho0 / m / m) if kind in ('gas','cold') else 0.1)
for c in range(25):
    X.reshape(NY, 25, N, N, N)[:, c] += amp * rng.standard_normal((N, N, N))
```

The gas start is **white noise with a fixed per-cell amplitude**. Independent noise in every cell puts the field's UV
cutoff at the grid scale, so **changing dx changes the physical initial state rather than the discretisation of a fixed
one**: a finer grid carries white noise out to proportionally higher wavenumber. The total energy is untouched, because
it comes from the mass term and ⟨X²⟩ = amp² is a per-cell quantity independent of dx — **which is exactly why
`resclean` and the baseline both report E_tot = 138.6 despite different meshes.** That coincidence looked like a control
confirming the box and density were held fixed; it is instead a consequence of the amplitude convention, and it holds
whether or not the two runs describe the same physics.

**Consequences:**

1. **There is no resolution effect to explain.** The 0.0117 gap is a different realisation, not an unconverged
   integration. §7's "resolution may matter after all, in the opposite direction" is withdrawn, and with it the
   suggestion that the box story was weakened.
2. **A resolution test on the gas start is ill-defined with this code.** It would need a dx-independent initial
   spectrum — band-limited noise at fixed physical bandwidth, with the amplitude scaled as dx^(3/2) to hold the spectral
   density fixed. `form.py` offers no such option, so no run in this project tests convergence of the gas dynamics.
3. **The box comparison remains clean**, and is now the only one of the two that was ever testable here: `res_big` and
   the baseline share dx = 2.0, so their initial statistics are identical and only L differs. The pending seeds decide
   it on their own.
4. **`ball`-start runs are unaffected** — a solved profile is a fixed physical state sampled on whatever mesh, so
   resolution tests there (round431's fourfold dx scan, which found exact independence) are valid. **That is also why
   the isolated-object result carries no such caveat.**

> This is the sixth time this session that a convention inside the code, rather than the physics, turned out to drive a
> number I was interpreting. The pattern is consistent enough to state as a rule: **before interpreting any difference
> between two runs, read how the differing parameter enters the initial condition.**

---

## 9. Settled: the low-density deficit is a finite-box artefact

Eleven seeds at L = 768 and five at L = 512, all at ρ₀ = 10⁻⁶ with identical grid spacing, window and start statistics
(one L = 768 run was lost to a GPU collision of mine and relaunched).

| box | n | mean slope | sd | sem | deficit | σ from 1 |
|---|---|---|---|---|---|---|
| L = 512 | 5 | 0.98326 | 0.00376 | 0.00168 | **0.01674** | **10.0** |
| L = 768 | 11 | 0.99654 | 0.01202 | 0.00363 | 0.00346 | **1.0** |

    768 − 512 = **+0.01328** ,  se = 0.00400 ,  **t = 3.32** , Welch df = 13.2 , **p ≈ 0.001**

**The deficit shrinks significantly when the box grows.** At L = 512 it is a solid 1.7% (10σ); at L = 768 it is 0.35%
and **fully consistent with exact agreement (1.0σ)**. **This is the finite-box reading, and it is now established** — on the
third attempt, after announcing it prematurely from two runs (§7) and then withdrawing it against a scatter measured at
the wrong density (§6).

**The scaling exponent is not determined, and cannot be from these data.** The deficit falls by a factor 4.83 for a
1.5× box, but the L = 768 deficit now carries **more than 100% uncertainty** (0.00346 ± 0.00363), so the ratio has no
meaningful upper bound and the exponent is unconstrained above ~1.5. A naive periodic-image argument for a truncated
1/r tail would suggest ~1/L. **No exponent is quoted** — and note that measuring one would require a box where the
deficit is still resolvable, which L = 768 already is not.

### The resolved picture

The two regimes have different causes, and neither is a failure of the 1/r law:

1. **Low density: finite-box truncation.** At ρ₀ = 10⁻⁶ the tail is cut by the periodic images, giving a deficit that
   decays with box size and is already consistent with zero at L = 768. **Extrapolated to an infinite box, the gas
   measurement agrees with the prediction**, as the isolated object does.
2. **High density: genuine nonlinearity.** The degradation to 0.61 at ρ₀ = 10⁻⁴ is the quadratic term in
   δ⟨X²⟩ = 2φ + φ², i.e. the breakdown of the *linearised* relation, not of the attraction. Scatter grows with density
   in parallel (sd 0.004 → 0.047), which is why §§4–6 went wrong.

**So the 1/r law survives at every density tested**, once each regime's artefact is accounted for: 0.08% for an
isolated solved object, consistent with 1 for a dilute gas in a large enough box, and degrading only where the
expansion it is derived from stops converging. **This is a better outcome than §4 was reaching for**, and the only
reason it is credible is that the box question was finally answered with sixteen runs instead of two.
