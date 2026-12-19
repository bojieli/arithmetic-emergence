# R408 clocks — do two different clocks built from the same rule agree about time dilation at the same speed?

Written 2026-12-15 as a salvage write-up. The previous session on this lane was stopped mid-sentence by a model
safeguard while drafting this text; its GPU queues were left running and are still running. Everything below is scored
from data on disk with the lane's own scripts (`score408.py`, `analyze408.py`, `fit408.py`, `final408.py`,
`table408.py`). No new runs were launched and no new solver or estimator was written. Saved by the coordinator; the
harness blocked the agent from writing this file.

## Headline verdict

**The pre-registered question cannot be answered as posed, and the pre-registered protocol says so itself.** Decision
criterion 4 — "anything whose value changes by more than 0.1 pp between amplitude 1.0 and 1.2 is dominated by internal
excitation" — fires decisively on every configuration: across 59 matched pairs differing *only* in launch amplitude the
median change is **0.183 pp** (range 0.024 to 0.674), against criterion 1's convergence threshold of 0.05 pp. The
quantity this lane measured is a property of how the packet was prepared, not of time.

This is the conclusion three other lanes reached by other routes, and R408 should be read as corroboration rather than
as an open investigation. Universal relativistic time is a theorem of the smooth limit (round416/floor,
round411/qclock), and an exactly boosted bound object keeps it to better than one part in 10^7. R408 launched by an
**instantaneous phase-gradient kick applied to a profile prepared in isolation**, which is not a boosted bound state, so
it could not have measured the theorem's residual even in principle.

The genuinely new contribution is a *decomposition* of the preparation error: in this setup the kick is the small part
and the profile is the large part.

## Scope

Canonical model, R392 `core.cu` with R397 physical-spacing edits, applied by `build408.py`. **Original counter rule**;
species 1 (first-harmonic carrier) and species 2 (second-harmonic carrier) of the five-fold counter. float32 CUDA. One
profile family, R = 20, absorber width 25, absorbing radius L/2 − 16. Speeds v = 0.31 and 0.22 only; launch amplitudes
1.0 and 1.2 only (0.9 and 1.1 queued, not done); spacings h = 1.0, 0.9, 0.771, 0.667 at L = 540; time steps dt = 0.25,
0.125, 0.0625; boxes L = 450, 540, 630, 700 done, others queued; T = 420 only, fit window from t = 210 (T = 840
queued). Estimators: `main` = history estimator (phase against the rest trajectory at accumulated proper time);
`simple` = late-window rate ratio minus sqrt(1−v²). Readout path = local energy centre, radius 40 (column 82), phases
at columns 89/91/93. 28 cells complete, 760 scored rows in `all_scores.csv` including re-scored R395/R397 legacy data.

## Validation checks and outcomes

| # | Check | Outcome |
|---|---|---|
| 1 | Build verification, int32 vs int64 binaries, all 122 columns, t <= 16 | **PASS**, bitwise identical |
| 2a | Full replay of R395 N540 s1 v=.31 dt=.25 T=420, all columns | **PASS**, max abs diff **0.0** |
| 2b | Full replay of R397 N700 s1 v=.31 dt=.25 T=420 | **PASS**, max abs diff **0.0** |
| 3 | Re-score of legacy data must reproduce R397's 0.2233 (s1) / 0.1502 (s2) | **PASS**, all four digits |
| 4 | Time-step convergence order | **PASS**, 18 three-level sets give q = 1.95 to 2.22; dt→0 corrections 0.003–0.071 pp |
| 5 | Box convergence L=630 vs L=700 at h=1.0, dt=.25 | **PASS**, agree to <= **0.0004 pp** in all 7 configurations |
| 6 | Box convergence of the box the spacing ladder was run in (L=540) | **FAIL** — see bug 1 |
| 7 | Rest runs genuinely at rest | **PASS**, fitted rest speeds 1e-8 to 1e-9 |
| 8 | Secant speed matching to the pre-registered 1e-4 | **PASS as run** (final iterate ~1.0e-5) but the target is window dependent — bug 2 |
| 9 | Window-start robustness (210 vs 315), pre-registered | **NOT DECIDABLE**, only 9 of 380 rows survive the filter — bug 2 |
| 10 | Compactness / non-dispersal check on every run | **PASS**, all 760 rows valid |

## A. Box ladder (main estimator, pp, dt = 0.25, h = 1.000)

| species | amp | v | L450 | L540 | L630 | L700 | L630−L700 | L540−L630 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.0 | 0.22 | +0.1624 | +0.0408 | +0.0307 | +0.0307 | +0.0000 | +0.0101 |
| 1 | 1.0 | 0.31 | +0.2719 | +0.0567 | +0.0099 | +0.0098 | +0.0001 | +0.0468 |
| 1 | 1.2 | 0.22 | +0.4190 | +0.2464 | +0.2314 | +0.2314 | −0.0000 | +0.0150 |
| 1 | 1.2 | 0.31 | +0.5872 | +0.2812 | +0.2108 | +0.2107 | +0.0001 | +0.0704 |
| 2 | 1.0 | 0.22 | +0.0873 | −0.0029 | — | −0.0105 | — | — |
| 2 | 1.0 | 0.31 | +0.0879 | −0.0729 | −0.1082 | −0.1083 | +0.0001 | +0.0353 |
| 2 | 1.2 | 0.22 | +0.2042 | +0.0591 | +0.0450 | +0.0450 | +0.0000 | +0.0141 |
| 2 | 1.2 | 0.31 | +0.7624 | +0.4808 | +0.4081 | +0.4078 | +0.0004 | +0.0727 |

The box converges by L = 630. L = 540 is short by 0.010 to 0.073 pp, worse at the higher speed — the same size as the
whole effect under study.

## B. Spacing ladder at L = 540, dt → 0 (q = 2 Richardson), main estimator, pp

| species | amp | v | h=1.000 | h=0.900 | h=0.771 | h=0.667 | trend |
|---|---|---|---|---|---|---|---|
| 1 | 1.0 | 0.22 | +0.038 | +0.045 | +0.052 | +0.056 | **grows** as h→0 |
| 1 | 1.0 | 0.31 | +0.050 | +0.070 | +0.090 | +0.101 | **grows** as h→0 |
| 1 | 1.2 | 0.22 | +0.270 | +0.230 | +0.205 | +0.194 | falls |
| 1 | 1.2 | 0.31 | +0.298 | +0.261 | +0.240 | +0.238 | falls |
| 2 | 1.0 | 0.22 | −0.012 | +0.004 | +0.019 | +0.027 | **grows** as h→0 |
| 2 | 1.0 | 0.31 | −0.085 | −0.052 | +0.005 | +0.041 | **grows**, crosses zero |
| 2 | 1.2 | 0.22 | +0.037 | +0.025 | +0.072 | +0.084 | non-monotone |
| 2 | 1.2 | 0.31 | +0.410 | +0.222 | +0.080 | +0.073 | falls |

**The sign of the spacing trend depends on the launch amplitude.** At amplitude 1.0 the discrepancy grows as the
lattice is refined; at 1.2 it shrinks. The same pattern holds in the converged box L = 630 (amp 1.0 v=.31: +0.0099 at
h=1.0 to +0.0297 at h=0.9; amp 1.2 v=.31: +0.2108 to +0.1733), so the box is not the cause. The pre-registered additive
model eps = e0 + c_h h^p + c_t dt^q + c_L f(L) does not hold.

## C. Extrapolations — reported, not to be relied on

| species | amp | v | main e_inf | simple e_inf | h-model spread (h^4/h^2/plateau), main |
|---|---|---|---|---|---|
| 1 | 1.0 | 0.22 | +0.046 ± 0.006 | +0.047 ± 0.006 | +0.060 / +0.071 / +0.054 |
| 1 | 1.0 | 0.31 | +0.051 ± 0.019 | +0.049 ± 0.019 | +0.113 / +0.144 / +0.096 |
| 1 | 1.2 | 0.22 | +0.170 ± 0.026 | +0.129 ± 0.024 | +0.173 / +0.128 / +0.200 |
| 1 | 1.2 | 0.31 | +0.148 ± 0.023 | +0.043 ± 0.020 | +0.217 / +0.182 / +0.239 |
| 2 | 1.0 | 0.22 | +0.022 ± 0.013 | +0.052 ± 0.013 | +0.036 / +0.059 / +0.023 |
| 2 | 1.0 | 0.31 | +0.004 ± 0.044 | +0.061 ± 0.044 | +0.064 / +0.142 / +0.023 |
| 2 | 1.2 | 0.22 | +0.072 ± 0.019 | +0.040 ± 0.020 | +0.091 / +0.126 / +0.078 |
| 2 | 1.2 | 0.31 | −0.064 ± 0.119 | −0.142 ± 0.112 | −0.047 / −0.248 / +0.076 |

These fit a non-monotone, amplitude-sign-dependent trend inside an unconverged box; for species 2 amp 1.2 v=0.31 the
three h-models span 0.32 pp. **Treat e_inf as bookkeeping, not as a measurement.**

## D. Estimator and readout-path dependence

- **History versus simple late-window estimator**, same run: max |main − simple| = **0.1143 pp** (species 1, amp 1.2,
  v = 0.31, N540 L540 dt = 0.0625); 0.0583 pp at amp 1.0. Independently consistent with round417's bound of up to
  0.16 pp, with the bias growing with excitation exactly as round417 would predict.
- **Readout path** (phase columns 89/91/93, one readout family): spread within a run 0.001–0.005 pp at amp 1.0 for
  species 1, up to **0.065 pp** (history) and **0.162 pp** (simple) at amp 1.2. Smaller than round417's 0.24–0.47 pp,
  but round417 varied the oscillation / energy / local-core *paths*, which this lane did not. **The two ranges are not
  comparable and must not be merged.**
- All numbers in A–C are the history estimator on the local-energy-centre path, column 82, phase column 89.

## E. Packet excitation — the new contribution

Relative width swing (max−min over mean, second half of the run), width defined verbatim from `score408.check()`:

| species | amp | at rest | after the v=0.31 kick | added by the kick |
|---|---|---|---|---|
| 1 | 1.0 | **0.040** | 0.045–0.048 | +0.005–0.008 |
| 1 | 1.2 | **0.357–0.360** | 0.379–0.396 | +0.003–0.039 |
| 2 | 1.0 | **0.077–0.079** | 0.070–0.086 | −0.007 to +0.008 |
| 2 | 1.2 | **0.432–0.446** | 0.452–0.522 | +0.020–0.076 |

The amplitude-1.2 packet's width oscillates by about **36% (species 1) to 44% (species 2) while at rest, before any
kick**. Amplitude 1.0 breathes at 4% and 7.8%. Neither is a bound state of the potential; amplitude 1.2 is grossly
excited, and the kick adds comparatively little further breathing. **The preparation error decomposes with the profile
dominant and the kick subdominant.** The brief attributes 1–5% excitation to the kick; this lane's measurement is
consistent with that for the kick itself and shows the larger term came from choosing the profile amplitude.

**Negative result, stated plainly:** the rms-width contraction is **not** a precision test of length contraction here.
Moving-to-rest rms width ratio against sqrt((1−v²+2)/3) scatters from −0.033 to +0.011 with a clear amplitude trend
(amp 1.0 scatters ±0.006 about the prediction; amp 1.2 is systematically low by 0.005–0.033). An apparent 3.5e-4
agreement in one configuration (species 1, amp 1.0, v = 0.31, L = 630) is coincidence. **Do not cite it.**

## Verdict against each pre-registered prediction

**Criterion 1 — converges to special relativity (|e0| < 0.05 pp, consistent with 0 within 2 sigma): UNDECIDED for want
of data**, for every clock and speed. The spacing ladder the extrapolation rests on was run at L = 540, which checks 5
and 6 show is 0.010–0.073 pp from the converged box, and its trend is non-monotone with an amplitude-dependent sign.
The closest thing to support is a single box-converged, least-excited point — species 1, amp 1.0, L = 630, h = 1.0,
dt = 0.25 — at **+0.0099 pp (v = 0.31)** and **+0.0307 pp (v = 0.22)**, both inside the band. That is one (h, dt) point,
not an extrapolation, and is reported as such.

**Criterion 2 — persistent deviation (|e0| > 0.1 pp, stable under box, window and amplitude): REFUTED.** Values above
0.1 pp occur, up to +0.76 pp, but none is stable: they move 0.010–0.073 pp under the box, 0.024–0.674 pp under
amplitude, and up to 0.114 pp under the estimator. Stability under the time window was not testable (bug 2). **There is
no persistent deviation in this data.**

**Criterion 3 — species agree if the difference is under 0.1 pp, otherwise report non-universality of the packet rather
than of time: SPLIT, exactly along excitation.**

| amp | v | e_inf sp1 | e_inf sp2 | difference | verdict |
|---|---|---|---|---|---|
| 1.0 | 0.22 | +0.046 | +0.022 | **0.024 pp** | agree |
| 1.0 | 0.31 | +0.051 | +0.004 | **0.047 pp** | agree |
| 1.2 | 0.22 | +0.170 | +0.072 | **0.098 pp** | marginal |
| 1.2 | 0.31 | +0.148 | −0.064 | **0.212 pp** | disagree |

At the less excited amplitude the clocks agree well inside the threshold; at the strongly excited one they disagree by
over twice it and differ in sign. Per the protocol's own instruction this is **non-universality of the packet, not of
time**, and section E identifies the packet property responsible.

**Criterion 4 — anything changing by more than 0.1 pp between amplitudes is excitation-dominated: CONFIRMED
decisively, and it subsumes the rest.** 59 matched pairs: median |delta| = **0.183 pp**, max **0.674 pp**, min 0.024 pp.
Largest in the converged box L = 630: species 2 v = 0.31 runs from **−0.1082 pp** at amp 1.0 to **+0.4081 pp** at
amp 1.2, a swing of **0.516 pp** that changes sign.

## Bugs and methodological faults

1. **The spacing ladder was run in an unconverged box.** All four spacings were run at L = 540, which differs from the
   converged box by 0.010–0.073 pp, velocity dependent; the converged box has only **two** spacings, which cannot fit an
   exponent. This is the brief's protocol warning (a) — box before spacing — reached independently in a solver with an
   absorbing layer rather than a periodic seam.
2. **The pre-registered speed match is to a window-dependent quantity.** The secant matched the late-window fitted speed
   to about 1e-5, but re-fitting the same trajectory with window start 315 instead of 210 moves the fitted speed by a
   median **1.15e-3** and up to **9.05e-3** — 10 to 90 times the pre-registered 1e-4 tolerance. These objects are not
   moving at constant speed, so "matched to 1e-4" is a property of a fit window, not of a run. Only **9 of 380** rows
   survive the filter at the later window, so the pre-registered window-robustness check **could not be performed**.
   Where both windows scored (7 cells) the shift in eps ran from −0.018 to +0.054 pp, already at criterion 1's
   threshold.
3. **The additive error model is wrong for this observable**: the sign of the h-dependence reverses between amplitudes
   in both boxes. Inferred cause — the kick's initial condition is re-derived at each spacing, so refining h changes the
   prepared object rather than resolving a fixed one. Marked as inferred; no run here isolates it.
4. **Dead code.** `final408.py`'s Aitken block contains an abandoned expression guarded by `if False`, and `fit408.py`
   has a similar fragment in its constant-model line. The live paths were checked by hand against the printed ladders;
   the dead branches should be deleted before reuse.
5. **No amplitude between 1.0 and 1.2 was completed**, so the amplitude at which the h-trend changes sign — the cleanest
   available preparation diagnostic — is bracketed but not located.

## Agreement and disagreement with the settled picture

**Agrees.** Many apparent clock discrepancies in this project are preparation rather than physics, measured here
directly; the simple estimator is biased relative to the history estimator by up to 0.1143 pp, inside round417's bound,
with the bias growing with excitation; a kicked packet is not a boosted packet.

**No disagreement found.** Nothing here contradicts the theorem of universal relativistic time, the one-part-in-10^7
figure for an exactly boosted bound object, or the opposite-sign second error term below a few parts in 10^8. This lane
cannot test any of them: its smallest well-controlled deviation is 0.0099 pp, three to four orders above the floor
round416 reaches, and its objects are 4–44% excited rather than exact boosts. **R408 does not bear on the convergence
exponent and must not be used to fit one.**

## Queued work still running

All three queues were alive at the time of writing and re-read their queue file after every cell, so they can be
extended by appending `cell <species> <N> <L> <dt> <amp> <T>`.

| host | dir | GPU | queue | done | pending |
|---|---|---|---|---|---|
| cloudml | `/public-tools/c408` | 2 | `queue1.txt` (species 1) | 7 | **22** |
| cloudml | `/public-tools/c408` | 3 | `queue2.txt` (species 2) | 6 | **23** |
| cloudml2 | `/tmp/c408` | 1 | `queueC.txt` (box / amplitude / long-T) | 15 | **41** |

Output lands as `n<N>_L<L>_s<sp>_a<amp>_dt<dt>_T<T>_v<vv>_<iter>.json` and `.dat`, with a `cell_*.done` marker per
cell. Retrieve and re-score with `bash pull.sh`. Note that `pull.sh` does `rm -rf new` first and rebuilds the CSVs from
scratch, so back them up if a comparison is wanted.

**Pending cells most worth having, in priority order.** (1) `s1/s2 N800 L720 dt 0.25, 0.125, 0.0625 amp 1.0` — a dt
ladder inside a converged box, and with `N700 L630 dt 0.125` a start on a box-converged spacing ladder; this is the one
thing that would turn criterion 1 from undecided into decided. (2) `s1/s2 N600/N810 L540 amp 0.9 and 1.1` — locates the
amplitude where the h-trend changes sign. (3) `s1/s2 L800, L900` — confirms the L = 630 convergence against two larger
boxes. (4) `T = 840` cells — the pre-registered relax-before-timing test, and the only remaining route to a
window-robustness check after bug 2. (5) `N900 L540` fine-dt cells extend the *unconverged-box* ladder and are the
lowest value of the pending work.

A later round should fix bug 2 before trusting any new speed match: match on a window-independent speed — the
history-estimator trajectory slope, or total displacement over the whole post-relaxation window — rather than on a
late-window polynomial fit.

## Replay

    cd ~/arithmetic-emergence/round408/clocks
    bash pull.sh                                              # fetch, rebuild all_scores.csv
    .venv/bin/python analyze408.py all_scores.csv main 210    # ladders + dt Richardson
    .venv/bin/python final408.py  all_scores.csv main         # extrapolation detail
    .venv/bin/python table408.py                              # summary, both estimators

Remote working dirs are in `host`. Legacy inputs are `legacy/` (R395, R397) and `s379/`; `legacy_scores.csv` is their
re-scoring and is concatenated into `all_scores.csv` by `pull.sh`.
