# R847 · The clock rate must follow the measured trajectory

**Resampling the carrier on the same path used for speed removes 94.35% of the .48 kick's tracker-dependent residual range.** The fixed square-root range falls from .019507 to .001102 across the original axis tracker and six volume trackers. This exceeds the prespecified factor-of-two reduction, including on the second window. The R55 kinetic volume tracker favors a square-root rate over the matched fourth-order rival. The strongest two kicks still lose substantial projected power, so an accurate rate establishes neither localization nor a unique physical center.

## Matched measurement

These are the same W launches as R844, plus R806 rest. The four fresh runs reproduce all 136 common columns exactly. A 125-channel bank on the symmetry axis permits reevaluation at each candidate center. The original center uses the projected mass block on axis. Each volume center uses the axial first moment of an axisymmetric ball's nonuniform internal displacement power with the instantaneous internal mean removed. K adds the corresponding velocity power scaled by .407⁻², D omits it. The radius is 40, 55 or 65. The reducer initializes each center from the original axis tracker and iterates six times with a tapered radial edge. The K55 choice was fixed before scoring. The readout still uses a local axial field evaluated at the inferred center, rather than a spatial average over the ball.

For each path, interpolate all channels at each position and apply the 24-frame causal R796 mass-block phase estimator. Divide the phase slope by the rest slope from the corresponding tracker. Velocity-only comparisons retain the original axis clock ratio while changing v. Signed errors here are **observed minus predicted**, opposite the R841 forecast tables. The fixed prediction is sqrt(1−(v/.713625356)²). The rival scale factors were frozen on the R806 W .50 boost at the original mass center over 40–200 and stay unchanged for every trajectory and window.

| K55, 40–200 | Speed | Rate ratio | Fixed, speed only | Fixed, matched | Anchored sqrt | Anchored fourth | Anchored affine in v² |
|---|---:|---:|---:|---:|---:|---:|---:|
| .25 | .283486 | .917719 | +.000923 | +.000007 | +.000112 | +.000543 | +.002394 |
| .40 | .407483 | .820889 | +.007395 | −.000059 | +.000183 | −.000999 | −.004163 |
| .48 | .457693 | .766842 | +.016382 | −.000396 | −.000070 | −.003977 | −.012438 |

For K55 the three-kick RMS errors are .000231 fixed and .000130, .002388, .007698, .013834, .018887 for anchored square root, fourth, affine, exponential and reciprocal respectively. The fourth-order error at .48 exceeds .003 at K55 in both windows, whereas the original axis tracker gives −.002452 at 40–200. This distinction still depends on the detector. At 60–180 the K55 .48 errors are −.000039 fixed, +.000286 anchored square root and −.003545 anchored fourth. The anchored square root has lower three-kick RMS than the anchored fourth across all nine matched trackers and both windows. All scores (`results.csv`) and sensitivity (`sensitivity.txt`)

## How much of the variation cancels?

| Kick | Window | Speed range | Fixed residual span, speed only | Matched span | Fraction remaining |
|---|---|---:|---:|---:|---:|
| .25 | 40–200 | .001872 | .001133 | .000180 | 15.86% |
| .40 | 40–200 | .008539 | .008225 | .000330 | 4.02% |
| .48 | 40–200 | .017005 | .019507 | .001102 | 5.65% |
| .48 | 60–180 | .015695 | .017976 | .000985 | 5.48% |

For .48 over 40–200 the six volume centers alone give .005666 → .001102. Restricting to the original and kinetic volume centers gives .018259 → .000583. The three axis-derived estimates alone, including the two R841 displacement choices, give .001710 → .000854. At .25 and .40 the latter small axis-only ranges grow slightly. The strong cancellation is not a general guarantee for arbitrary pairs of paths. Ranges (`spreads.csv`)

### Why the phase follows

For phase ωt−κz a change in path slope δv shifts the moving/rest ratio by −κδv/ω_rest. This offsets the tangent of the square-root prediction when κ=ω_rest v/(u² sqrt(1−v²/u²)). The [synthetic controls](synth.md) verify first-order cancellation, no cancellation for a spatially constant phase and doubling with the opposite gradient.

The .48 axis-to-K55 speed change is +.014216. The rate changes by −.016777 while the fixed prediction changes by −.016222. Independently of the temporal fit, the mean k=2 spatial gradient magnitude at the original axis center is .47524 versus tangent-matching .45240. Integrating the measured spatial phase derivative between the paths predicts −.016586 of the rate change, within .000192. The same check predicts −.007319 versus −.007454 at .40 and −.000908 versus −.000915 at .25. This uses the same spatial field through another projection and is a mechanism check. The projection's local phase gradient need not equal a transported 14-component phase gradient. [Method](analysis.md) and gradient diagnostics (`gradients.csv`)

### Failures and numerical checks

* At .48 the kinetic paths satisfy the .8 R796 explained-power threshold throughout 40–200. The displacement-only volume centers fall below it for 14, 20 and 23 samples respectively near the beginning. The two auxiliary displacement trackers fail for 17 samples each. All are retained in the main comparison. Position differences from the original axis after removing a quadratic trend have RMS .40–.53 length units on displacement-only volume centers, versus .075–.084 on kinetic centers. The global validity flag covers the entire 23–240 history starting with the first fit at frame 23. Interval checks (`quality.csv`)
* The original projected R40 power retention fractions are .9202, .8301 and .7815. Neither high kick passes .90. These are finite-window measurements in a prescribed layered balanced medium. A phase gradient alone can cancel center sensitivity. The cancellation does not independently identify the correct trajectory or prove an exact time law.
* Float32 axial bank interpolation agrees with the double-precision original center samples within 4.7×10⁻⁹ and accumulated phase within 5.45×10⁻⁸ rad. Replacing six spatial taps by four or eight changes matched ratios by at most 1.05×10⁻⁶. This addresses interpolation sensitivity, not convergence of the simulation discretization. Checks (`checks.csv`) and tap sensitivity (`interpolation.txt`)

Run `sh round847/volume/replay.sh` from the project root. The original files contain a nonliteral np.int64(721) dimension in their NPY headers. [The read-only adapter](bank.py) validates those exact headers and byte counts, then maps the float32 payload. The original banks were unchanged. The pre-score versions of the scripts in [frozen](frozen) differ from the active scoring and spatial-gradient code only by the loader adaptation. [Score](score.py), [synthetic tests](tests.py) and [spatial-gradient check](gradient.py) are local.
