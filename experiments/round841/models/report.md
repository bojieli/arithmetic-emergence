# R841 · What the clock measurements distinguish

**The independent signal is curvature of rate loss versus measured squared speed.** In the uncontracted kicks, the loss per unit squared speed rises by 4.22% for W, 4.41% for M and 4.45% for P from low to high kick. That comparison needs no chosen light speed. Among five equally calibrated one-scale models, the square root transfers best from a boosted W calibration to kicks in all 57 processing variants. But a tolerance of .003 admits a quadratic-in-speed law under this calibration, and the existing speed range has little power to separate models with two free parameters.

## Measured quantities

Use [R806](../../round806/finest), [R813](../../round813/transfer) and [R823](../../round823/kicks) balanced, zero-background-gradient records. Each body has a rest reference, two imposed boosts and two uncontracted phase kicks. Boost preparation already incorporates relativistic assumptions. Kick preparation keeps the rest profile and quadratures. Transfer to kicks is informative even though all these data were already available when this comparison was designed. Only the R844 forecasts (`forecast.csv`) are prospective.

The primary readings are the slope v of the recorded mass centroid and the ratio r of moving and resting R796 causal phase slopes, over 40–200. Both can be measured before specifying a rate law. v uses a centroid with kinetic weight scaled by .407, and the phase also follows that trajectory. They share systematic errors. Even the kicking experiment uses a prepared profile, imposed phase winding, externally sampled times, a layered balanced axial medium and a supplied radial speed. No rhythm here derives time or a light speed from order alone.

### A dimensionless contrast

For two trials on one profile use

    Δ = [(1−r_high)/(1−r_low)] (v_low/v_high)² − 1.

The speed normalization cancels. A rate affine in v² with unit rest intercept gives Δ=0. Positive Δ indicates a faster-than-quadratic increase in rate loss. An overall multiplicative error in speeds cancels. A speed-dependent bias can mimic curvature.

| Launch | W | M | P | Full processing range |
|---|---:|---:|---:|---:|
| Kicks .18 to .32 | +4.219% | +4.414% | +4.453% | +3.277% to +4.526% |
| Boosts .30 to .50 | +4.733% | +4.733% | +4.764% | +4.507% to +4.986% |

For the kicks, a strictly quadratic rate would require the true high/low velocity ratio to be larger than measured by sqrt(1+Δ)−1, or 1.63–2.24% across all variations. As a post-analysis check calibrating solely at each low kick and extrapolating to the high kick, quadratic rate errors are +.00388 to +.00552. The square-root errors range from −.00107 to +.00042, while a fourth-order expansion gives −.00028 to +.00119. This contrast and direction of extrapolation were added after the predeclared fits. Details (`curvature.txt`)

## Equal calibration

Use x=(v/.713625356)² with the independently calculated neutral speed. Define F(y) as below. Each law predicts r=F(y), with unit rest intercept. No shift, r=1, makes errors .04494–.12711 on kicks. Other variants have zero parameters for y=x, one for y=a x anchored exactly to W .50 boost or fitted by least squares to all six boosts, and two for y=a x + b x² fitted to all six boosts. For fitted a the reference speed only fixes units of the parameter.

| Law F(y) | W .50 a | Kick RMS, no fit | Kick RMS, anchor | Anchor max | Kick RMS, all boosts one scale | Kick RMS, two terms |
|---|---:|---:|---:|---:|---:|---:|
| sqrt(1−y) | 1.00122 | .000113 | .000086 | .000157 | .000124 | .000120 |
| 1−y/2−y²/8 | 1.00950 | .000772 | .000318 | .000418 | .000309 | .000143 |
| 1−y/2 | 1.07316 | .005712 | .001639 | .002239 | .001427 | .000147 |
| exp(−y/2) | 1.15225 | .010472 | .003260 | .004482 | .002771 | .000192 |
| 1/(1+y/2) | 1.23932 | .014576 | .004913 | .006779 | .004095 | .000253 |

These are predictions on six kicks with no kick calibration. On the five remaining boosts after the W anchor, RMS errors in the same order are .000093, .000269, .001675, .003407 and .005184. Every fitted two-term model predicts all kicks to within .00050. The two-parameter square root has b=.00178, compared with b=.30443 in the affine form. The latter is a fitted polynomial with a −.15221 coefficient on x². This captures a substantial higher-order contribution without identifying the complete square-root series. An arbitrary smooth redefinition of velocity could transform one monotone curve into another.

### Robustness and velocity bias

Use five windows, 40–200, 60–180, 40–140, 100–200 and 40–240. Compare causal phase with R813 retrospective Hilbert and raw charge phase. For velocity use the original center, charge-power center, mass-displacement center and interpolated midpoint kinetic center. The midpoint is unavailable at 240, leaving 57 joint variants. Each refits the same calibration data for all laws. Changing the velocity estimate keeps the sampled waveform fixed, so it only tests speed inference. These overlapping deterministic checks do not provide 57 independent replications.

For the anchored square root the kick RMS is .000062–.000109 across causal windows and .000062–.000615 across all 57 variants. For the fourth-order law it is .000300–.000336 and .000292–.000745, respectively. The paired ranking favors the square root in every variant, but the absolute scales overlap. Anchored affine RMS remains .001591–.001836. Applying the original .003 max-error criterion accepts all three across all variants. The exponential and reciprocal fail. At the low kick the anchored affine law would need changes of −.00496 to −.00507 to the recorded speeds at fixed W .50 calibration, versus changes of −.00086 to −.00096 for fourth order and −.00009 to −.00019 for square root. The four low-kick tracker estimates span .000036–.000103. That spread is a sensitivity, not an upper bound on shared bias. Fits and individual errors (`results.txt`)

## Prospective R844 W forecasts

[Protocol](protocol.md), parameters (`forecast.txt`), full numeric forecasts (`forecast.csv`) and SHA-256 record (`forecast.sha256`) were frozen before inspecting R844 results. Primary validation compares each anchored F at the **measured** velocity and independently recorded moving/rest ratio. The table also predicts velocity from launch k using the two R823 W points, with (k/v)²=.65521601+2.11163368 k². These are joint launch and clock predictions. A separate weak-dispersion speed estimate uses v=u²k/sqrt(ω_rest²+u²k²), u=.713625356.

| k | Empirical v | Weak v | Anchored square root | Anchored fourth | Anchored affine |
|---|---:|---:|---:|---:|---:|
| .10 | .121596 | .123241 | .985358 | .985238 | .984421 |
| .25 | .281773 | .286489 | .918644 | .918211 | .916345 |
| .40 | .401392 | .409757 | .826586 | .827562 | .830242 |
| .48 | .449219 | .459507 | .776699 | .779988 | .787377 |

The rate columns use empirical v and each model's own W .50 calibration. At k=.48 the competing speed estimates change the square-root prediction by .01192, larger than the difference between the square root and the anchored affine law. A rate prediction from k alone conflates the clock law with the kick response. At the empirical .48 speed, even the flexible two-parameter laws predict .776480, .778198, .778411, .780967 and .783857 respectively in the order of the model table. Resolving square root versus the first two polynomial rivals would require sensitivity below .002 in the observed ratio, including velocity uncertainty. High-kick retention is also a separate requirement for interpreting the signal as a localized body.

## Reproduction

Run `sh round841/models/replay.sh`. [Fit code](compare.py), [contrast](curvature.py) and [holdout scorer](holdout.py) read the local histories. The scorer adds all R844 files present without changing any fit, including matched Hilbert forecasts. Holdout log (`holdout.txt`) uses predicted minus observed. For independent forecast verification, run `shasum -a 256 -c forecast.sha256` in this folder. Regenerating [model.py](model.py)'s forecasts is separate from replay to preserve the original numerical record.

## First three R844 observations

[Partial prospective validation](partial/report.md) covers the .25, .40 and .48 records. The original kinetic tracker favors the square root under equal one-scale calibration. Displacement-only velocity sensitivity and nearly tied two-parameter fits limit inference. The empirical launch forecast missed the .003 rate threshold at .48 despite a successful conditional prediction.
