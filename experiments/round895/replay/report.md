# R895 · Causal comparison with a real source, its scalar replay and a zero-area pulse

**The fixed-site phase comparison recovers the broad M−W rate reversal in both the actual source and the scalar replay.** Applying the same current-sample estimator to both gives 147 microtime RMS discrepancy over the first 280 units after nominal arrival. The late 480–720 slopes still differ by +6.01 ppm. After opposite pulses cancel their signed area, the same detector sees a nonzero deposited age and large negative late rate.

## What the comparison can see

The [protocol](protocol.md) keeps [R890](../../round890/count/report.md) unchanged. Register four simultaneous phase streams at launch. Let w and m be isolated W and M phases, a and b their exposed counterparts. If isolated phases increase, a positive value of

    D = w(m⁻¹(b)) − a

means M has reached a later isolated event than W. W4 interpolates w versus m on the current and three previous observations. No numerical times, trajectory, supplied rate or future record enter this estimate. W8d3 estimates the event three observations earlier with eight isolated knots. At arrival 720, its latest event is 717. A trailing average integrates W4 over one turn of the isolated W phase. An online trend fits D against isolated W phase for its last eight turns. The evaluator alone supplies the R890 isolated W rate for conversion to microtime, the nominal arrival 200/.71276819, window labels and full R36 inverse for scoring. W4 and W8d3 matched truncated-prefix recomputations at arrivals 400, 540, 600 and 720.

Primary phases use R860's k=2 charged principal-angle increments. An oriented alternative removes the simultaneous channel mean and uses just the first two observations to define a plane. Both need ordered, well-resolved samples, a common launch and matched observations. Here all records have dense regular sampling. [R890's irregular sampling limitations](../../round890/count/report.md) still apply. These are comparisons across runs, with the isolated histories supplied separately.

## Real source and opposed scalar replay

[R791](../../round791/uniform/report.md) saved R36 phase, without the raw fixed-site channels. The original four R36 phases suffice for the causal map. After that check I located [R840's exact rerun](../../round840/source/report.md) with all fixed-site vectors. Its four moving phase histories agree with R791 within 5.7×10⁻¹⁴ rad. Thus the comparison can also be made entirely at the fixed launch site, without moving centroids. [R883](../../round883/replay/report.md) and [R875](../../round875/return/) use R862 isolated fixed-site samples, truncated to the same arrivals as the exposed clocks.

Evaluator rates in ppm. The first three windows begin relative to nominal arrival. The last uses absolute frame indices. RMS is against the corresponding moving R36 inverse over the first 280 units, after subtracting the value at nominal arrival as in R883.

| Record and readout | 0–100 | 100–200 | 200–280 | 480–720 | RMS microtime |
|---|---:|---:|---:|---:|---:|
| R791 R36 reference | −10.55 | +1.94 | +27.84 | +26.31 | — |
| R791 R36 W4 | −10.38 | +2.49 | +28.05 | +26.21 | 908 |
| Real source fixed W4 | −10.64 | +2.35 | +27.37 | +27.72 | 1011 |
| Real source fixed oriented W4 | −10.50 | +2.11 | +27.34 | +27.51 | 1166 |
| R883 R36 reference | −10.85 | +4.43 | +28.51 | +33.89 | — |
| Replay fixed W4 | −10.69 | +4.97 | +28.82 | +33.73 | 909 |
| Replay fixed oriented W4 | −10.56 | +4.78 | +28.98 | +33.95 | 1070 |

All rates pass the 4 ppm transfer test. In the original R791 R36 streams, waiting three observations reduces early RMS from 908 to 65. The same delay reduces fixed-site source and replay RMS to 205 and 65. A trailing turn reduces these to 238 and 159, but shifts the small middle source rate to −.45 ppm. The sign of this small interval is fragile. Immediate eight-turn trends available at acquisitions 380 and 720 change from −7.76 to +23.62 ppm of isolated W phase for the actual source, and −7.80 to +33.10 for the replay. Secondary R840 source strengths .75 and .50 give positive late W4 rates +15.27 and +6.82 against R36 +15.13 and +6.91. Rerun scores (`rerun.txt`)

The [R883 criteria](../../round883/replay/protocol.md) compare replay **to source**. With W4 on both fixed sites the early RMS is 146.92 and the three rate differences are −.045, +2.624 and +1.445 ppm, meeting 300 microtime and 5 ppm. Shared interpolation errors can cancel. Comparing W4 replay directly to the original R791 inverse yields 997 microtime and fails. Waiting three observations gives 147 for matched estimators and 216 against the original inverse, passing both. The W4 late difference +6.01 ppm remains outside 5 ppm, a separate diagnostic in R883. The early agreement cannot establish sufficiency of the scalar trace. Detailed methods (`summary.txt`)

## Zero-area return

Use W4 separately for both pulse orientations, sharing the two isolated histories. Take half the difference between the two M−W outputs. This uses six distinct histories. The free-probe area is −2.03×10⁻¹⁰ in the R875 output (`../../round875/return/latest.log`).

| Odd readout | 540–720 ppm | 600–720 ppm | Age at 720, microtime |
|---|---:|---:|---:|
| R875 R36 inverse | −51.96 | −56.29 | −3665.9 |
| Fixed W4 | −51.88 | −56.13 | −3714.3 |
| Fixed oriented W4 | −52.12 | −56.25 | −3805.8 |
| Fixed W4 trailing one turn | −50.14 | −55.95 | −3195.3 |

The immediate W4 odd trend changes from +21.7 at 560 to −56.2 at 720. Exposed M slightly leads its isolated reference on 169/181 regular-pulse and 69/181 inverted-pulse observations in 540–720. W4 thus **extrapolates** by up to .00278 rad. W8d3 brackets every query and gives −51.76 and −56.14 ppm through 717, against R36 −51.82 and −56.25 on the same support. Its event-717 age is −3361 vs −3454. No delay-compensated guess is made at 720. Extrapolation audit (`audit.csv`)

## Replay

Run `sh round895/replay/replay.sh` from project root. [Scoring](score895.py), [raw-source extension](rerun.py), summary CSV (`scores.csv`), source CSV (`rerun.csv`). The n codes 0, 1 and −3 denote W4, one trailing turn and W8d3. The reverse-pulse transfer is reported separately in [R890](../../round890/count/report.md).
