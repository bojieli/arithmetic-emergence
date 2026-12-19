# Direct comparison of two moving clocks

Each clock was calibrated against its own rest history, then their elapsed ages were compared on the same laboratory endpoints. At .3 the narrow k2 axial clock from R1124 and the k1 axial clock from R1123 differed by a maximum of **26.56 ppm** on the fine step, with 8.7 million of 12.3 million intervals exceeding 2 ppm and none exceeding 100 ppm. Their full-interval difference was 3.40 ppm. The coarse comparison reached 51.40 ppm, showing that time discretization contributes materially.

The Richardson phase extrapolation gave a pair maximum of 23.54 ppm and full-interval difference −1.91 ppm. Keeping both widths at 70 instead increased the fine pair maximum to 402.92 ppm on 2174–3250 despite only 4.74 ppm over the entire span. Of 12,263,628 overlapping intervals, 262,673 exceeded 100 ppm. These are correlated comparisons. The equal-width test has only one time step. At the coarse step, the narrow clock's own maximum was 51.69 ppm. The direct pair result is distinct from each clock's error against the nominal proper time because their reference phases and preparation errors partially cancel.

The comparison uses separately calibrated rest clocks, the same nominal path and a positive five-cycle sector. It does not establish that arbitrary matter profiles share one clock law.


[Protocol](protocol.md) · Pair measurements (`results.log`) · [Higher-speed forecast](forecast.md). For the three narrow comparisons the threshold counts in order are 2, 25, 100 and 500 ppm. Reproduce with the R408 Python environment and pair.py.

## Why the duration matters

![Clock errors on successive intervals](windows.png)

The figure plots each clock against predicted proper elapsed time. It uses one fixed duration of 1,049 laboratory units, just over 1,000 proper units, with every integer starting time from 2,000 through 6,951. Across the full 6,000 laboratory units, the four errors are just +3.63, +4.01, +7.03 and +8.37 ppm in legend order. The wide second-frequency example reaches +394 ppm on the plotted intervals. Allowing longer intervals raises that individual peak to +404 ppm. The direct comparison between clocks above subtracts their readings on identical intervals before finding the maximum.

[Rendering script](plot.py) · Numerical ranges (`plot.log`) · [Third-step forecast](third.md)

## Additional controls

The [two-Gaussian mixture](../../round1130/mixture/protocol.md) and the original single Gaussian use the same internal frequency. Their direct age disagreement reached +25.23 ppm at .3 on 6398–7448 despite just +.384 ppm over the full span. Thus differences of this order do not require a change in internal frequency.

At .5 the first-frequency single Gaussian gives a particularly clear comparison. All three runs use the same detector and inverse phase procedure. All incorporate a phase gradient and initial envelope motion. Only the axial case imposes the expected contraction along the direction of travel.

| Preparation | Whole interval ppm | Worst signed ppm | Fraction above 500 ppm |
|---|---:|---:|---:|
| Original | −3496.05 | −7733.53 | 99.75% |
| Amplitude reduced by 1/√γ | +490.89 | +1830.70 | 48.00% |
| Longitudinal width reduced by 1/γ | +4.93 | +35.58 | 0% |

Interval enumeration (`controls.log`) uses 11,744,281 overlapping intervals per case and the R1123 rest calibration. The amplitude adjustment passes a 500 ppm whole-span criterion even though 5,637,152 of those intervals exceed it. The strongest preparation supplies speed-dependent initial data. These comparisons leave the dynamical origin of such a preparation unresolved.

## Direct transfer to half speed

All three [predictions](forecast.md) held. The paired measurements (`higher.log`) show the following signed differences in ppm. The second frequency is measured against the first.

| Second frequency | Full span | Largest signed rate | Lab endpoints | Above 500 ppm |
|---|---:|---:|---:|---:|
| Width 70/φ | −22.04 | −58.58 | 5800–7469 | 0 |
| Width 70 | +74.44 | +851.86 | 2393–3548 | 60,339 |

Both rows cover 11,744,281 overlapping intervals at h=1, dt=.05. The wide second clock alone reaches +855.60 ppm against the nominal proper rate. Both large discrepancies occur on the same interval. A clock read at a fixed point on the nominal trajectory need not coincide with its own moving intensity center. A changed trajectory requires a consistent change to the time assigned to it. The fixed-path comparison therefore cannot decide how precisely a receiver traveling with a localized object would read. Separate time-step and receiver checks are in progress.

The script [higher.py](higher.py) verifies these direct differences from R1126 and R1132 moving records with the R1123, R1124 and R1128 rest records. The resting and moving domains differ longitudinally. All walls are beyond the estimated round-trip distance through 8000.

## Does moving the detector fix the half-speed discrepancy?

For the wide second carrier, R1143's receiver tests (`../../round1143/recenter/base.log`) reduce the error on the original worst interval from +856 to +518 ppm by tracking the intensity centroid and correcting elapsed time for the measured motion. Another interval then reaches +1,017 ppm. The offset sweep (`../../round1143/recenter/base-offset.csv`) tested 17 matched offsets from −8 to +8. Some lose monotonic phase and none meet the 500 ppm requirement throughout. This rules out several simple measurement fixes on this grid. It does not rule out every physically motivated clock observable.

The duration check (`check.log`) also finds a +732 ppm discrepancy for the direct two-clock comparison on a 1,155-unit laboratory interval beginning after t=5,000. The failure therefore extends beyond the early interval at 2393–3548. Durations, receiver choices and the relative size of internal modes all affect the maximum.

## The third time step

The forecast (`forecast.log`) for the matched-width .3 pair at dt=.025 gave −22.685 ppm at 5306–6781. The measurements (`third.log`) gave −22.774 ppm at precisely those endpoints. Across all intervals the forecast missed by at most .672 ppm. Extrapolating phases from steps .05 and .025 gives −23.657 ppm compared with −23.542 from .1 and .05. The largest interval-wise change between those extrapolations was .895 ppm. The full-span discrepancy at the finest step is only −.582 ppm. This check supports temporal stability at h=1. It leaves the spatial error open. [Replay script](third_static.py) uses the corrected name for the static reference.

## Both speeds at dt=.025

The new direct comparisons (`fine.log`) use the same scoring rules and quiet twins at the smaller step. Entries are signed peaks in ppm. The extrapolation combines phases pointwise at .05 and .025 and assumes quadratic temporal error.

| Speed | Second width | dt=.05 | dt=.025 | Extrapolated at h=1 |
|---|---|---:|---:|---:|
| .3 | 70/φ | +26.56 | −22.77 | −23.66 |
| .3 | 70 | +402.92 | +382.91 | +376.27 |
| .5 | 70/φ | −58.58 | −70.08 | −73.99 |
| .5 | 70 | +851.86 | +789.89 | +774.48 |

At .5 the wide pair disagreed by over 500 ppm on 65,354 of 11,744,281 intervals. The remaining temporal discrepancy matters, but the preparation ordering and the 500 ppm decision persist. [The independent calibration test](../../round1146/common/shared.md) found that fitting a clock to known ages from several speeds can bring it under 500 ppm. That is a different question from predicting moving times using only a quiet rest calibration. Reproduce this table with [fine.py](fine.py).

## What changes with spatial refinement?

At spacing .5 and time step .05 the direct equal-width gap at .3 peaked at +447.07 ppm on 2175–3273, compared with +402.92 at spacing one. The full span gave +31.25 ppm. Looking at identical intervals across the two grids gives a maximum change of 140.38 ppm. [Joint refinement prediction](joint.md) · Stored predictions (`forecast_joint.npz`) · [Scoring](joint_check.py).

At speed .5 with matched mW, the peak gap reached +81.90 ppm at 4733–5889 and the entire span gave +20.52 ppm. No interval exceeded 100 ppm in this case. The signed whole-span change from the coarser mesh was +42.56 ppm, so the sign of this small effect depends on resolution. Spatial comparisons (`space2.log`). For the independent question of fitting a common calibration to the wider second clock, see the [625.59 ppm obstruction at spacing 2/3](../../round1146/common/spatial-results.md).

At speed .5, h=.5 and dt=.05 the equal-width gap reached +1494.27 ppm over 2391–3605, with 80,398 of 11,744,281 intervals exceeding 500 ppm. The whole span gave +61.81 ppm. A separate [matched trajectory comparison](../../round1166/shared/report.md) found the result sensitive to the detector trajectory. Straight path data (`space3.log`).

Joint grid results (`joint_check.log`) at speed .3, h=.5, dt=.025 give a peak of +427.893 ppm at 2176–3274. The phase forecast overestimated the peak by 2.417 ppm. No interval exceeded 500 ppm. Both predictions passed.
