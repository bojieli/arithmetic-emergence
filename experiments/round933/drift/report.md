# R933 · Quiet startup recovers predictable reference drift

**Startup calibration recovered 99 of 100 panels with independent unknown offsets and gains, and 99 with quadratic drift.** This matches the clean panel. Selecting between four candidate drift models from startup data also worked on 97 of 100 fresh noiseless panels. A new gain change introduced after calibration defeated the same procedure on all 100 panels.

These are injected reference readout errors on the saved [R926](../../round926/reference/report.md) trajectories. Neither physical clock perturbations nor new source dynamics were simulated.

## What is measured

Retain R926's paired isolated calibration tables from R840, one W reference phase read alongside each exposed clock, and the disjoint four-slot schedules with bounded dropout. W₀, Wⱼ, M₀ and Mⱼ are measured on mutually exclusive arrivals after launch. Across j=1…4 there are ten exposed histories. Each history has its own offset and drift, with the same zero-shift readings used throughout. The detector has the ordered unwrapped phases, their launch registration, a prior paired calibration of isolated W and M, and the assumption that the receiver is effectively isolated through turn 12. No time labels or sampling intervals enter the detector.

During startup, map each exposed phase y through its species' isolated table to the expected simultaneous W phase w. Regress the measured reference u against w using only the samples from one complete exposed turn up to but excluding the first observed crossing of turn 12,

    u − w = a + b w + c w²/480.

Freeze at the crossing, solve the monotone quadratic for corrected w, then apply the R926 common coordinate C to both clocks. Affine models set c=0. The detector learns from 38–42 samples per history. The evaluator locates the freeze at frames 185–194, well before nominal arrival near 281. Startup differs from exact isolation by as much as 7.2×10⁻⁷ rad. Prefix checks on the first three masks, four cuts per case, confirm the same frozen coefficients and previously emitted contrasts. Later four-knot alignment still incurs a reporting delay.

[Protocol](protocol.md) fixes independent offsets up to ±.02 rad, gains up to ±100 ppm and, for quadratic drift, additional slope up to ±100 ppm at w=240 rad. Coefficients are uniform. Across each panel's twelve R899 contrasts require RMS below 1 ppm and correlation above .8. The evaluator selects windows. Fitting rates against the reference label C or using the external timing comparison yields equal pass counts. The original threshold is 90/100.

| Injected reference error | Correction | Passes /100 | Median RMS ppm |
|---|---|---:|---:|
| Clean | None | 99 | .529 |
| Affine | None | 0 | 105.34 |
| Affine | Affine | 99 | .529 |
| Quadratic | None | 0 | 131.03 |
| Quadratic | Affine | 0 | 57.00 |
| Quadratic | Quadratic | 99 | .529 |
| Cubic | Quadratic | 0 | 35.27 |
| Affine then new gain after startup | Affine | 0 | 10.01 |

Seed 933. Maximum affine gain error was .00168 ppm. With quadratic drift the maximum gain and extra-slope errors were .0071 and .0516 ppm. The cubic control adds a term proportional to w³ with random slope contribution up to 100 ppm at w=240. Primary scores (`scores.txt`)

## Stress tests

The secondary panel (`stress.txt`) uses seed 934. Entries are passes out of 100.

| Change | Affine | Quadratic |
|---|---:|---:|
| Default, turn 12 | 96 | 97 |
| Stop at turn 6 | 96 | 96 |
| Stop at turn 16 | 94 | 8 |
| Stop at turn 20 | 1 | 0 |
| Isolated calibration sampled half a frame earlier after launch | 96 | 91 |
| Gaussian reference noise, 10⁻⁶ rad | 96 | 95 |
| Gaussian reference noise, 10⁻⁵ rad | 92 | 2 |

The half-frame donor is synthesized by cubic interpolation before processing. Including exposed data past the quiet interval contaminates the drift estimate. Extending the window blindly can be worse than using a shorter interval. Noise in the quadratic fit is magnified when extrapolating several startup-window lengths.

Drift can act in different coordinates. Injecting it in C and correcting there gives 96 and 97 passes, respectively. Treating the same defect as a polynomial in raw phase gives zero in both cases. To test unknown families, each of the ten reference streams independently receives affine or quadratic error in raw phase or C. Compare four models fit on turns 1–8 by their raw readout residuals on turns 8–12, then refit the selected family over turns 1–12. An alternative uses the Bayesian information criterion on the startup interval. Both use only pre-exposure readings.

| Seed 935 | Held-out turns | Information criterion | True family supplied |
|---|---:|---:|---:|
| No noise | 97 | 97 | 96 |
| 10⁻⁶ rad noise | 96 | 96 | 95 |
| 10⁻⁵ rad noise | 8 | 6 | 10 |

The held-out-turn procedure chose the generating label on 811/1000 noiseless streams. Similar predictions can arise from nearby fits even when the family label is ambiguous. The small pass-count differences do not establish superiority over supplying the correct family. [Selection design](family.md) and scores (`family.txt`)

## Identifiability

On a quiet paired interval the isolated relationship fixes expected W phase at each exposed observation. Distinct startup values give a full-rank affine or quadratic regression, provided the phase map and receiver stability are known. This justifies estimating a persistent readout error in that family. Common timing changes that affect both clocks and preserve their relationship are invisible to this comparison.

Outside that family, let x be the hidden reference coordinate, y the exposed age, and g the reference readout. For any monotone h equal to the identity during startup, replacing x by h(x) and g by g composed with h⁻¹ preserves every observed y and g(x), including all calibration points. It changes the inferred lag from y−x to y−h(x). In the late-change control an additional term d max(w−90,0), with d uniform within ±10 ppm, vanishes throughout training. The apparent gain fit remains accurate on startup, yet later slopes fail. Arbitrary future differential drift requires an independent constraint or renewed calibration.

Run `sh round933/drift/replay.sh` from project root. [Estimator](drift.py), [stress tests](stress.py), [family selection](family.py).
