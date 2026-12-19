# R817 · Translated clocks at the mass-block center

**The frozen order-only mass-block detector gave the correct complete counts at both 200 and 240 on all 15 translated histories, for every subsequence starting at 40 with gaps ≤7.** The maximum accumulated difference from the dense causal clock was .343 rad in XY and .049 rad in balanced. That is a statement about recorded histories under a sampling bound. The upstream trajectory still uses regular sampling and an assumed scale.

**The tracker affects the measured rate ratio more than translation in the fastest XY tests.** On unchanged identity launches, switching from charge to mass tracking changes the moving/rest ratio by −.00921. Under the mass tracker, translating the initial condition changes it by at most .00094. In balanced, the tracker effect is much smaller.

## Independent transfer

The [protocol](protocol.md) specifies reuse of R796, R804 and R810 with no tuning on [R809](../../round809/translation/protocol.md). These are existing runs on W, not fresh blind launches. Each orientation has rest, .30 and .50 launches. Tags 01, 10 and 22 label internal left translations with the layer coefficients held fixed, and 22 is available only for XY. Identity controls use R802 with the mass center, and R792/R795 with the charge center. All use h=.04.

The R809 [spatial tracker](../../round809/translation/reduce.py) projects the axial field onto the 14-dimensional mass block. It adds the mean of current and previous squared norms to the squared change divided by .407². It computes a weighted axial centroid and advances it half a step using the previous centroid difference. It interpolates all 125 channels there. The k=2 centroid recorded for comparison has no role in selecting this position. The tracker is causal but needs simultaneous spatial access, the graph, regular sampling and a supplied frequency scale. Thus thinning these records tests the downstream counter. It does not establish a fully autonomous spatial detector.

## Tracker and translation contrasts

The R802 archived charge centroids equal the R792/R795 positions exactly for all six identity controls. First compare detectors **on the same launches**. Then vary translation at fixed mass tracker. Numbers below are for 40–200. Ratio and velocity changes are signed for the tracker swap. Translation columns give the largest absolute change from identity.

| Medium, launch | Tracker Δv | Tracker Δratio | Translation max Δv | Translation max Δratio |
|---|---:|---:|---:|---:|
| XY .30 | +.002569 | −.001110 | .001521 | .000137 |
| XY .50 | +.011749 | −.009213 | .002771 | .000941 |
| Balanced .30 | +.000020 | −.000009 | .000219 | .000056 |
| Balanced .50 | +.000018 | −.000016 | .000683 | .000366 |

The .50 XY tracker swap changes velocity and ratio together. The ratio residual against acoustic prediction changes by only −.000091. Through 240 the identity center positions differ by up to 2.746 length units and registered causal phases by .866 rad in XY, versus .0073 units and .0018 rad in balanced. Holding the mass tracker fixed, the maximum translated .50 phase difference is .121 rad in XY and .031 rad in balanced. Translated charge-centered waveforms are unavailable, so the full interaction of tracker choice with translation remains unmeasured. Paired differences (`shifts.csv`)

As an additional control (`relabel.txt`), apply the exact edge-preserving permutations directly to the unmodified identity histories. This coordinate relabeling changes dense causal phase by less than 3×10⁻¹² rad and geometric readings by less than 6×10⁻¹⁴. The measured translation effects require changed histories, which include the changed paths.

## Dense causal age and rate

The [R796 detector](../../round796/causal/report.md) fits the last 24 mass-block readings, measures their endpoint temporal quadrature and accumulates overlap angles. The rest record supplies elapsed clock age by prefix-only interpolation. Phase registration at 40 is unchanged thereafter. The minimum explained power was .9977 and the minimum normalized overlap exceeded .9999. Truncating each input at sample 106 preserved all available prior readings within 10⁻¹⁰ rad.

Errors below subtract sqrt(1−v²/u²) at measured centroid speed v. Acoustic u is .739785923 for XY and .71276819 for balanced. The empirical u is R802's previously fitted .73290406 and .71477212 respectively. No velocities enter the clock readout. Ratio and both error columns use 40–200. Late error uses a separate slope over 160–240 with the same acoustic speed. Age columns give the peak absolute discrepancy from constant-speed acoustic age over each indicated interval, in rest samples.

| Medium | Tag | Launch | Ratio | Acoustic error | Empirical error | Late error | Age 40–200 | Age 40–240 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| XY | 01 | .30 | .951158 | −.000846 | +.000083 | −.000847 | .136 | .176 |
| XY | 10 | .30 | .950931 | −.000205 | +.000741 | −.000122 | .045 | .058 |
| XY | 22 | .30 | .951042 | −.000757 | +.000176 | −.000710 | .134 | .163 |
| XY | 01 | .50 | .858342 | −.003765 | −.000951 | −.003819 | .558 | .700 |
| XY | 10 | .50 | .859030 | −.001284 | +.001570 | −.001405 | .212 | .377 |
| XY | 22 | .50 | .859270 | −.003253 | −.000447 | −.003556 | .618 | .724 |
| Balanced | 01 | .30 | .953728 | +.000231 | −.000036 | +.000160 | .038 | .046 |
| Balanced | 10 | .30 | .953776 | +.000173 | −.000093 | +.000144 | .029 | .035 |
| Balanced | 01 | .50 | .865858 | +.000555 | −.000257 | +.000538 | .087 | .109 |
| Balanced | 10 | .50 | .866297 | +.000350 | −.000458 | +.000387 | .054 | .068 |

Eight of ten moving cases pass all R796 thresholds at 200. Two fastest XY cases miss the .003 acoustic rate tolerance. All ten meet that rate tolerance with R802's empirical speeds. Through 200 absolute disagreement with R792-style retrospective Hilbert phase is below .074 rad. By 240 no case passes every criterion. Most rest references miss .25 rad near the boundary, and moving XY 22 .30 reaches .467 rad. R796 found a similar boundary artifact even for an exact circular signal. The age discrepancy remains below one sample throughout, while raw charge phase departs from the causal carrier by up to 36.56 rad in translated XY and .023 rad in balanced. All rates (`rates.csv`)

## No timestamps in the downstream counter

Use 100 shared masks of gaps 1–5 per history, preserving both endpoints. The R804 mass sphere, R810 mean-subtracted sphere and R810 eight-reading learned plane have zero slips and zero endpoint count errors on these masks at both horizons. Precision varies. Through 240, 329/900, 443/900 and 324/900 XY cases respectively exceed .25 rad drift. All 600 balanced cases pass that precision test for each detector. Masks share histories and the detectors share a tracker. The learned plane omits the graph internally but inherits it via the spatial track.

The additive R804 sphere also admits an exhaustive shortest/longest path recurrence. For all subsequences with gap ≤7 it recovers complete endpoint counts at both horizons. At gap 8 all five translated rest histories allow at least one half-cycle slip by 200. With random gaps up to 10, 725/900 XY and 500/600 balanced cases slip by 240. Recovering counts thus depends on a density assumption that an observer given only the ordered vectors cannot check. The reference for this test is a measured oscillator phase, not an independently supplied proper time.

Run `sh round817/local/replay.sh`. [Detector transfer](validate.py), [relabel check](relabel.py), event scores (`events.csv`), exhaustive mass-block bounds (`bounds.csv`) and summary (`results.txt`) use only archived records and local CPU.
