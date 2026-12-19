# R914 · Source phase contrasts at a fixed site

**The R899 phase prediction survives causal fixed-site comparison.** Across the twelve primary contrasts, W4 has 0.431 ppm RMS error and correlation .99943 with the frozen radial prediction. The late absolute mean remains 6.93 ppm below the scalar prediction. Under irregular sampling the contrast depends strongly on whether subtraction cancels common interpolation errors.

## Frozen transfer

[Protocol](protocol.md) and hashes (`protocol.sha256`) retain [R895](../../round895/replay/report.md) with the same [R860](../../round860/memory/) isolated W and M references for every shift. Shift 0 uses [R840](../../round840/source/) full-strength raw channels. Shifts 1–4 use [R899](../../round899/phase/). Moving phases regenerated from these ten exposed records agree with their R791 and R899 originals within 6×10⁻¹⁴ rad. The evaluator reproduces R899's R36 score of .39144 ppm and .99575 correlation.

At each acquisition use only the fixed launch-site channels. The charged counter accumulates the principal angle of successive complex k=2 channel overlaps. A second counter needs no graph and projects the mean-subtracted channels onto an oriented plane set by the first two acquisitions. For isolated W and M phases w and m, and exposed phases a and b, compute

    D = F(b) − a,   F = w ∘ m⁻¹.

W4 uses the latest four paired samples of m and w for cubic interpolation. Positive D means M leads, up to interpolation error. The comparison needs only the current and past observations. W8d3 instead waits three arrivals to estimate a past event from eight knots. Prefix checks at five cuts reproduce emitted values and trailing eight-turn trends. No frequency, elapsed times, fitted clock velocity or future phase enters the online calculation.

The evaluator converts W radians to microtime using R890's isolated mean rate, then uses R899's time windows and spline registration. First three intervals start at nominal arrival 200/.71276819, last is absolute. Each shifted row minus shift zero in the first three columns gives the twelve contrasts. Require RMS below 1 ppm and correlation above .8.

| Source shift | 0–100 | 100–200 | 200–280 | 480–720 |
|---|---:|---:|---:|---:|
| 0 | −10.642 | 2.349 | 27.369 | 27.720 |
| 1 | −9.966 | 5.377 | 26.298 | 25.925 |
| 2 | −11.676 | 4.495 | 24.914 | 27.552 |
| 3 | −9.585 | 2.901 | 28.191 | 26.727 |
| 4 | −11.258 | 6.366 | 24.229 | 26.449 |
| Mean minus scalar prediction | +.338 | −.083 | −2.316 | −6.927 |

Late contrast RMS is .214 ppm despite the mean bias. Dense W4 differs from observed R36 contrasts by .286 ppm RMS. Moving the same causal counter to R36 reduces that to .0028, identifying the spatial path as the main difference. The graph-free fixed W4 scores .432 ppm against predictions, W8d3 .431 and a trailing one-turn W4 average .862. Regression of D against w on evaluator-selected interval samples gives .422 ppm without the rate conversion. The strictly online trailing eight-turn slopes are negative by frame 380 and positive by 560 and 720 at every shift. The weak middle interval does not have uniform sign by frame 480. Dense results (`dense.csv`) and verification (`dense.txt`)

## Why shared observations matter

Seed 914 uses 100 retained masks per gap range. Each mask includes launch and endpoint. The estimator only sees retained snapshots. In separate sampling, each shift uses a different mask, keeping its four inputs simultaneous. The evaluator interpolates readings onto the original comparison windows. The raw RMS column measures absolute errors across all 15 early slopes against R36 before subtraction. Values are medians across masks.

| Gaps | W4 schedule | Prediction RMS ppm | Raw RMS ppm | Passes /100 |
|---|---|---:|---:|---:|
| 1–2 | Shared | .431 | 18.73 | 100 |
| 1–2 | Separate | 28.48 | 21.36 | 0 |
| 1–5 | Shared | .435 | 151.07 | 100 |
| 1–5 | Separate | 245.65 | 177.35 | 0 |

For shared acquisitions the leading interpolation ripple cancels in F(bⱼ)−F(b₀). This leaves accurate shift differences even when individual slopes are unreliable. At gaps 1–5 only 13/100 shared W4 masks give every online trend sign correctly. Waiting three samples restores all those signs for gaps 1–2 with separate schedules, while only 3/100 meet the contrast threshold. Mask results (`masks.txt`)

## Exploratory recovery with separately thinned records

After the sparse failures, [match.py](match.py) pairs each shifted run to zero whenever isolated W readings differ by at most .05 rad. For each matched arrival, recompute both estimates using their latest **common** isolated knots. Match on the already counted phases before choosing knots, retaining the winding information from all arrivals. This can be done in order with a buffer until both streams have reported. Fit directly on retained matched samples within the evaluator windows. This changes the scoring interpolation too, so the control compares separate W4 values at exactly the same accepted samples. That control passes 0/100 on both gap panels. Common four-knot interpolation passes 100 and 43, two-knot linear 100 and 69. Seed 914 checks (`match.txt`)

[Confirmation masks](validation.md) at seed 915 give 100 and 46 with charged four-knot comparison. The graph-free counter gives only 3 and 0 despite matching the correct arrivals. Its first two retained observations can select different planes. As a further diagnostic, supply a shared second launch snapshot to establish orientation, then remove this extra observation from the eligible comparison knots. [Orientation check](orientation.py)

| Mask seed | Detector | Knots | Passes at gaps 1–2 | Passes at gaps 1–5 |
|---|---|---:|---:|---:|
| 915 | Charged | 2 | 100 | 68 |
| 915 | Oriented, ordinary startup | 2 | 5 | 0 |
| 915 | Oriented, shared startup | 2 | 100 | 98 |
| 916 | Charged | 2 | 100 | 76 |
| 916 | Oriented, shared startup | 2 | 100 | 95 |
| 916 | Oriented, shared startup | 4 | 100 | 95 |

Seed 916 repeats the startup change on fresh masks. Fitting against isolated phase in the same evaluator windows also yields 95/100 for both shared-startup variants. Missing fits count as failures. All gated coincidences matched true common frames and none were missed. This success relies on the hidden common acquisition grid. Deliberately disjoint even and odd schedules with only launch and end in common produce zero estimable panels. Within-run simultaneity, initial registration, resolved windings and access to the same isolated clocks remain inputs. These are masks on the same physical runs. The experiment does not recover clocks at arbitrary asynchronous times or explain the missing absolute response.

Run `sh round914/causal/replay.sh` from the project root. [Primary code](compare914.py), validation (`validation.txt`), startup scores (`orientation.txt`).
