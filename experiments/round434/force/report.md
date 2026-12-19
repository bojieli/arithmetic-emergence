# Round 434 — Do two objects fall together on the inverse-square schedule?

Round431 §4 derived the binding independently of the Nordström route: a localized object of energy E carries a
radial-mode tail **σ = −E/(4πρr)**, hence a universal attraction with **G_eff = 1/(4πρ²)**. Round410's `tail.py`
states the same prediction in the project's own form, **δ⟨X²⟩(r) = −E/(2πr)** — and the two agree *exactly*, since
δ⟨X²⟩ = 2ρσ gives σ = −E/(4πρr). Two independent derivations, one operator.

This round asks whether the objects actually *move* that way.

## Method, and why it is normalisation-free

Positions are not logged, but the lump **count** is, so the moment two objects become one is recorded. For two equal
masses released from rest under an inverse-square attraction,

    t_ff = (π/2) √(r³ / 2GM)   ⟹   **t ∝ r^1.5**

The exponent is independent of every normalisation — of G, of the mass, and of the background ρ². That makes it the
part of the prediction worth testing with this diagnostic. Runs: the solved amplitude-1.0 object duplicated at
separations 60/90/120/160, **in phase** (the relative phase is otherwise randomised and matters), with **ρ pinned**
(round431: the unpinned background drains and would dissolve both objects before they met).

## The prediction was stated before the data arrived

Anchoring on the one clean point available at the time (separation 120 → t = 900):

| separation | predicted t ∝ r^1.5 | **measured** |
|---|---|---|
| 60 | 318 | **≤ 200** (merged within the first sampling interval) |
| 120 | 900 (anchor) | 900 |
| **160** | **1385** | **1500** |
| 90 | 585 | queued |

**The 160 point came in at 1500 against 1385 — an 8.3% miss, about one sampling interval of 100.**

## What the exponent says

From the two clean points: **1.78 ± 0.31** (the error from ±50 sampling resolution on each), consistent with 1.5 at
0.9σ. The separation-60 point is excluded, not fitted: its profiles already overlap at t = 0 and it merged inside the
first sample, so it records contact, not infall — and indeed it is *faster* than the 318 that the law predicts, which
is what touching objects should do.

**A systematic pushes the exponent up, in the observed direction.** These objects merge on *contact*, at separation
≈ 2R ≈ 40, not at zero: the measured time is the fall from r₀ to r_c, not the full free-fall. The exact fraction is
(2/π)[arccos√x + √(x(1−x))] with x = r_c/r₀, giving 0.908 at r₀ = 120 and 0.942 at r₀ = 160. Correcting,

    t_ff(120) = 900/0.908 = 991 ,  t_ff(160) = 1500/0.942 = 1592 ,  ratio 1.606 vs 1.539 predicted
    corrected exponent = **1.65** (from 1.78)

So the correction moves the result toward 1.5 by about a third of the discrepancy, and the residual sits inside the
sampling error.

## Verdict, and what is not claimed

**Consistent with the inverse-square law; not a sharp confirmation.** Two clean points at 100-unit sampling cannot do
better, and sharpening it needs finer output and more separations.

**G is not extracted here, deliberately.** The coefficient requires the background ρ² in the run's own units, and
`nbar` is a density assembled from the run's totals rather than ρ² — pinning the mass normalisation would take a careful
read of the integration code. After round432, where exactly this kind of assumed convention inverted a conclusion, an
estimate of G from a guessed normalisation is worth less than nothing. **The scaling is normalisation-free and is the
claim; the coefficient is open.**

## The complete data, and the honest verdict

All four separations are in. Excluding sep 60 (contact-dominated — overlapping profiles, merged inside the first
sampling interval, and *faster* than the law predicts, as touching objects should be):

| separation | predicted ∝ r^1.5 | measured | ratio | contact-corrected t_ff |
|---|---|---|---|---|
| 90 | 585 | **500** | 0.855 | 587 |
| 120 | 900 (anchor) | 900 | 1.000 | 991 |
| 160 | 1386 | **1500** | 1.083 | 1592 |

**Exponents** — raw: 2.043 (90→120), 1.776 (120→160), 1.909 overall. **Contact-corrected** (r_c ≈ 40, exact free-fall
fraction): 1.820, 1.648, **1.734 overall**.

    **exponent = 1.73 ± 0.46** , sampling-limited and dominated by the r = 90 point
    the predicted 1.5 lies **0.50σ** away — consistent

**But the exponent sits above 1.5 at every interval**, and the measured times bracket the prediction (low at 90, high at
160). That is suggestive of a slightly steeper law, and it is within the error bar, so nothing is claimed from it.

### Why this method cannot do better, and what supersedes it

Three systematics that cannot be removed without position data:

1. **The merge criterion is not a fixed physical separation.** The lump finder reports one object when two become
   indistinguishable *to it*, which depends on their profiles. My r_c ≈ 40 is a guess, and the correction it feeds is
   the difference between 1.91 and 1.73.
2. **The objects are not point masses.** At 2–4 radii the force is not exactly Gm²/r².
3. **Their mass is not constant** — they exchange energy with the field during infall.

**Round437 supersedes this as evidence.** The field-level tail test confirms the *same* 1/r potential to **0.08% with
nothing fitted**, at correlation 0.999993, by comparing fields point by point rather than timing a collapse. That is a
direct measurement of the potential; this was an inference from dynamics under three uncontrolled systematics. **Where
the two bear on the same prediction, round437 is the result and this is the weaker corroboration.**

No tension arises: an exactly 1/r potential confirmed to 0.08% is fully compatible with a merge exponent of 1.73 ± 0.46,
since the systematics above all push the apparent exponent up and none of them is bounded by this data.

## Still open

- The separation-90 point (predicted 585), which would give a third clean point and halve the exponent's error.
- The coefficient, hence G, after the normalisation is established from the code.
- Whether `tail.py` has been run on the completed q8 structure-formation set (2855 run directories, 285 light logs, no
  summary on disk): it measures **the same 1/r tail at field level against the measured energy density, with no fit**,
  which is a stronger test of the same prediction than merge times can be.
