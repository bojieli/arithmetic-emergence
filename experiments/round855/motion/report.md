# R855 · Signed response at a volume centroid

**The .48 acceleration failure disappears on the prespecified R55 kinetic volume trajectory.** The original axial errors of −5.58% and −7.89% become +.71% and +1.54%. The .40 kick also passes both windows. All three kinetic apertures pass the acceleration and phase criteria at both kicks. The shorter window is fragile. Removing one observation from each end pushes both R55 acceleration errors above 2%.

## Matched results

[Protocol](protocol.md) and [analysis plan](analysis.md) follow the failed [R846](../../round846/response) axis diagnostic. These runs use W in the balanced medium at axial spacing .02, radial spacing 2, with uncontracted phase kicks, signed imposed gradients ±.0003 and a fixed independent neutral speed u=.713625356. Rest and zero-gradient records come from [R847](../../round847/volume/report.md). For each trajectory we interpolate all 125 axial channels at its own location and estimate the R813 Hilbert phase. Velocity v and rest frequency ω₀ also follow their corresponding trackers.

For position acceleration A and quadratic phase coefficient C take the plus-minus difference divided by .0006. Their predictions are v²−u² and ω₀ v sqrt(1−v²/u²). Percent errors below mean observed divided by predicted minus one. A negative acceleration error means weaker inward response since the prediction is negative. Rate error is the moving/rest slope ratio minus sqrt(1−v²/u²). Require absolute errors below 2% acceleration and 5% phase, and check the prior .003 rate threshold separately.

| Kick | Frames | K55 speed | Rate error | Axis acceleration error | K55 acceleration error | K55 phase error | Causal phase check |
|---|---|---:|---:|---:|---:|---:|---:|
| .40 | 40–200 | .407483 | +.000480 | −2.688% | +.058% | −.913% | −.655% |
| .40 | 60–180 | .406999 | −.000345 | −1.444% | +1.992% | −3.798% | −.075% |
| .48 | 40–200 | .457693 | +.000283 | −5.577% | +.705% | +3.821% | −.798% |
| .48 | 60–180 | .456697 | −.000146 | −7.890% | +1.545% | −2.415% | +.221% |

The K55 pass at .40 over 60–180 has only .00835 percentage point headroom in acceleration. The highest .48 kinetic phase error is 3.821% in magnitude. For K55 the R796 causal fit explains at least 96.6% of centered power across all scored histories. Neither high kick meets the older .90 projected retention requirement. In zero gradient, R40 retention was .830 for .40 and .781 for .48. A good apparent acceleration on a selected path therefore does not demonstrate a stable localized clock or an exact law.

## What shifts the reading?

The K measurement iterates a tapered spherical aperture six times, starting at the original axis center, using internal displacement variance plus velocity variance divided by .407². D omits velocity. Both use a nonneutral signal and supplied weighting. These are local power centroids, distinct from a centroid of total energy. Each signed history has its own position estimate. The R846 and R847 axis controls were replicated before the signed volume scores.

For .48 over 40–200 the original signed acceleration per gradient is −.295156 against −.312589. Replacing just the speed in the predicted response changes the target to −.299779, cutting the error to −1.542%. Remeasuring the actual motion gives −.301893, for +.705%. On 60–180 changing the denominator alone leaves −4.309% and the full trajectory measurement is required to pass. [Controls](controls.md) and full ledger (`matched.csv`)

| Tracker | .40 acceleration 40–200 / 60–180 | .48 acceleration 40–200 / 60–180 |
|---|---:|---:|
| K40 | −.04 / +.25% | −.01 / −.08% |
| K55 | +.06 / +1.99% | +.71 / +1.54% |
| K65 | −.43 / +1.59% | +.42 / +1.44% |
| D40 | +.39 / −1.21% | +.20 / −.28% |
| D55 | +.75 / −2.85% | +.19 / +3.51% |
| D65 | +.39 / −4.60% | −.23 / +5.09% |
| Axis charge displacement | −1.75 / −6.62% | −6.17 / −3.98% |
| Axis mass displacement | −1.75 / −6.62% | −6.14 / −3.97% |

All reported volume phase errors stay below 5%. The high-kick D tracks have R796 fit-quality failures over 40–200, and D55 and D65 also fail that diagnostic in the shorter interval. No tracks were dropped. Per-sign quality (`history.csv`)

## Sensitivities

* Changing R813's harmonic regression to a plain quadratic gives K55 acceleration errors .090% and 1.706% for .40, .628% and 1.185% for .48. All four remain inside tolerance. A post-score window check (`windows.txt`) varying both boundaries symmetrically by one or two frames retains all primary passes. On 61–179 K55 reaches +2.052% for .40 and +2.087% for .48. On 62–178 it reaches +2.281% for .48. These correlated checks expose endpoint sensitivity.
* The phase comparison has its own finite-window bias. In [synthetic controls](controls.md), a clean rotating signal with the predicted curvature at speed .4577 returns +4.08% and −3.48% Hilbert errors in the two windows. The R796 causal check stays within .0013% on the synthetic cases. On actual K55 records it stays within .8%. The synthetic errors were not subtracted.
* Moving the sampling point changes the phase. A post-score diagnostic integrates the instantaneous k=2 phase derivative along the spatial segment between the original axis tracker and each volume center. It fits the plain quadratic response of this phase difference. At .48 the predicted K55-minus-axis shift relative to the axis phase target is +2.13% / +3.79%, compared to +2.14% / +3.82% directly measured in k=2 and +2.28% / +3.58% in the causal mass clock. The same wave contributes to both motion and apparent age. Path differences (`differences.csv`)

All 136 common columns agree exactly with R846 or R844/R806 controls. Float32 spatial bank interpolation reproduces the original detector signals to 7.5×10⁻⁹. The extra zero-gradient rate and causal checks do not alter the R813 decision. The detector choices, imposed field and finite acquisition interval limit physical interpretation.

Run `sh round855/motion/replay.sh`. See [tests](tests.py), [scoring](score.py), diagnostics (`results.txt`) and replication checks (`checks.csv`).
