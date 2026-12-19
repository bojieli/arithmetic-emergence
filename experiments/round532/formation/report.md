# R532. Can a new cloud tell time without calibrating its own slope?

## First held-out experiment

The [prospective prediction](protocol.md) uses a cloud's binding as a frequency indicator. A larger mean energy within 100 divided by the mean RMS radius should correlate with stronger scalar attraction and a slower carrier. In a weakly bound single-mode virialized Gaussian, the density-weighted mean potential scales as −√(3/π)E/(4πR) with R the three-dimensional RMS radius. The kinetic contribution cancels one quarter of that shift in the single-particle energy under the inverse-distance virial relation. Here the oscillator has large radial excursions, many species and incomplete mass capture in a finite aperture. The corresponding heuristic underpredicts binding in the training data.

From the R525 archive use 15 trajectories, each contributing ten training and future pairs. Fit a robust affine rule by soft L1 regression with scale .0004. Selected after comparing candidate fits on that archive, the new forecast uses

    ω = .41425058 − .02527876 mean(E100) / mean(RMS100).

The frozen files (`frozen.sha256`) precede any new evolution. The primary target is a local k_z=2 cosine at r=10 with only the preceding 200 time units passed through the same fixed causal .405 filter as R525. Each rate predictor reads [10000,12000), forecasts [12000,14000), then separately reads [14000,16000) and forecasts [16000,18000). A one-shot holdout also extends from 12000 through 18000. Start the predicted phase at the last descending crossing preceding the holdout. Linear interpolation can use data through the cutoff. The state predictor needs one tick for the phase origin. It never measures the cloud's tick rate.

Pass means worst unwrapped tick error under one radian, fractional rate error under .001 and all R525 energy, amplitude and interval gates satisfied. The rate error compares to an independent slope fit in the holdout. These are deterministic consecutive blocks. Independent seeds define the units of comparison. The primary end point is the first 2000 on the ordinary clouds. Rates and gate failures of every launch are retained in scores.csv.

Each new cloud starts from rest with a random internal vector orthogonal to the constant, a Gaussian envelope and energy 18.24275249. Widths are 100 for seeds 201…204, 80 for 205–206 and 120 for 207–208. Four extra W100 clouds combine three independent vectors with radial weights 1, cos(r/W), cos(2r/W). Original forces evolve 125 internal components in the w-independent sector with spherical symmetry, spatial step 2, leapfrog step .2, damping only from radius 600 to 1200. The core is unpinned. R525 details the solver and cautions about propagation of high harmonics.

| Predictor | First passes /8 | First median rate error ppm | First median worst phase rad | Second passes /8 | Extended passes /8 |
|---|---:|---:|---:|---:|---:|
| E100 / RMS100 | 1 | 1039 | 1.270 | 2 | 0 |
| E50 only | 1 | 1077 | 1.310 | 2 | 0 |
| Overall training median | 0 | 7744 | 6.296 | 0 | 0 |
| Random training median | 2 | 1571 | 1.449 | 2 | 1 |
| First random training median | 2 | 1152 | 1.251 | 2 | 0 |
| Clock's own previous slope | 5 | 393 | .784 | 6 | 1 |
| Gaussian heuristic | 0 | 4978 | 4.092 | 0 | 0 |

**The primary test failed.** The binding estimate lowers median rate error slightly relative to the best trained constant, and passes fewer complete phase forecasts. All eight satisfy the first detector gates. The coherent readout across x and y gives 2/8 against a constant's 3/8. None of the four spatial mixtures pass with the binding model in either shorter test. Two pass each with their own slope. The .001 threshold matters, and an apparently small fractional rate error can accumulate to more than a radian over roughly 130 cycles.

## Second held-out experiment

I added new detectors to the eight ordinary runs above and repeated them as a training set. Their original channels agree to 10⁻⁸. The additional measurements use the field at a series of snapshots, without momenta or estimates of temporal derivatives.

One candidate measures the restoring force. Project both r(X−1) and its instantaneous acceleration onto the lowest k_z=2 x profile with y average, counter cosine and radial weight r exp(−r²/1800) up to 100. Call those projections U and F. The acceleration is computed from the known field equation using the spatial stencil. For λ=−ΣUF/ΣU² the estimated angular rate is 2 asin(dt √λ/2)/dt. For a monochromatic signal this is the exact leapfrog relation. A joint variant sums the numerator and denominator over both sine and cosine before dividing. These estimators follow the field shape and require no crossing history. Several coupled oscillations can spoil the monochromatic approximation.

A simpler alternative reads the scalar monopole σ=⟨X−1⟩ over all 125 components at a fixed radius. Regress the next rate against the **previous** mean σ over the 2000 measurement window. This uses only field values. Permuting these snapshots does not change the predictor. The most recent local crossing still provides the origin for phase. When leaving one training cloud out at a time, the r=10 regression gave absolute rate error .000200 at the median and 13/16 rate-gate successes. The joint force regression gave .000256 and 11/16.

I froze the [r=10 scalar predictor](quotient.md) as primary before running the new panel. Its full training fit is

    ω = .4185253950309076 + .2687781415915250 mean(σ10).

A negative shift of the core scalar lowers the fitted rate. The intercept lies above the bare mass and should not be extrapolated toward vacuum. This is an empirical law for this stage of the collapse. It does not use a phase slope from the target.

Use two further sets of eight ordinary launches (221–228 and 241–248) with the same width arrangement as 201–208. The independent mixed cases are 229–232. The previous criteria, timing, spatial resolution, energy and filter all stay fixed. The rule must beat every constant on first-window pass count **and** median fractional rate error. The new constant is the median .40871773147 of the 16 training rates.

| Predictor | First passes /16 | First median error ppm | First median worst phase rad | Second passes /16 | Extended passes /16 |
|---|---:|---:|---:|---:|---:|
| **Scalar at 10** | **9** | **467** | **.787** | **10** | **4** |
| Scalar at 30 | 12 | 458 | .756 | 10 | 5 |
| Scalar at 50 | 12 | 360 | .882 | 9 | 7 |
| Cosine force | 7 | 844 | 1.182 | 7 | 2 |
| Joint force | 7 | 561 | 1.104 | 8 | 2 |
| Joint force with affine fit | 9 | 402 | .841 | 9 | 2 |
| E100 / RMS100 | 8 | 527 | .888 | 9 | 3 |
| Overall R525 median | 0 | 8650 | 7.027 | 0 | 0 |
| Random R525 median | 4 | 1025 | 1.311 | 8 | 2 |
| First random R525 median | 4 | 1891 | 1.486 | 3 | 2 |
| New training median | 6 | 1491 | 1.357 | 3 | 1 |
| Clock's own previous slope | 8 | 634 | 1.042 | 9 | 2 |

**The second primary test passed.** The scalar predictor improves on both the highest constant pass count and the smallest constant median error. The own-slope method is competitive and has a lower second-window rate error of 389 ppm against 601 ppm. Small differences in counts between predictors should not be taken as a ranking. Even the original energy/size estimator did substantially better on these seeds. The two outer-radius variants are secondary comparisons.

All 16 remained above the energy floor over the first holdout. Three failed the relative amplitude gate. Among the others, seed 224 illustrates how rate and phase differ. Its rate was predicted to 19 ppm but accumulated a peak error of 1.25 radians, losing a pass. In the secondary coherent detector the scalar-at-10 predictor passes 10/16 first and 11/16 second. The new mixed launches yield only 2/4 and 0/4 in the primary local channel. The same scalar law passes 0/4 over 6000 in the mixed group. Generalization to clouds with spatial variation in internal orientation remains weak.

### Is the predictor reading more than initial width?

The [additional checks](checks.md) were defined before inspecting the second-panel scores. Reassign the predictions among 16 targets in 20000 random permutations, holding each target's gate, history and phase anchor fixed. Under unrestricted reassignment the median permutation gives 1758 ppm and 3 passes. Within the three initial-width groups those medians are 1479 ppm and 5 passes. The within-width fractions scoring at least as well as the observed assignment were .00170 on rate and .00700 on count, with an add-one adjustment. They test exchangeability within width, not superiority over a particular constant estimator. They are separate one-sided descriptive permutation tests without multiplicity correction. The association persists at fixed initial width.

Keeping the same frozen scalar coefficients and shortening the state average to the last 500 gives 789 ppm and 9 passes. Taking only 200 gives 1798 ppm and 4 passes. The scalar signal itself varies. A single reading was never assumed sufficient. Snapshot reversal in the averaging window leaves every predicted slope unchanged.

### Sensitivity and limits

Halving dt on seeds 221…224 with the same rule changes first-window median fractional error from 1027 to 527 ppm and median peak phase error from 1.39 to 1.17 radians. Seed 224 switches from failure to success. Seed 221's apparent observed frequency moves from .41244 to .40919, with large residuals in both. A leading vacuum leapfrog rate adjustment changes no pass decisions on these four. The control does not establish a continuum timing error. All comparisons are for this discretization, spherical symmetry and limited internal sector.

A causal filter and repeated field measurements still presuppose a time standard and an external observer. This experiment shows limited transfer **after** collapse. It does not show the formation of reliable clocks from generic spatial disorder or a universal observer-independent frequency. The decomposition into a slow scalar profile and faster ticks is an empirical predictor here. The profile could correlate with binding, mass composition, age or radial excitation. Further discrimination requires interventions at matched energy and composition.

## Files and replay

Run `sh local.sh` with the R408 Python environment or set PYTHON to an interpreter with NumPy and SciPy. Run `sh replay.sh` for CPU evolutions with Apple clang++ and the R525 directory in place. This was local CPU only. The 44 histories include 32 distinct new initial conditions, eight repeats with additional diagnostics and four time refinements. The SHA-256 manifests identify the frozen files and training outputs. Compare by running `shasum -a 256 -c frozen.sha256` and likewise frozen2.sha256 on the original platform. Floating-point fits may differ across compilers or BLAS implementations.

The data/ arrays have R525's first ten columns. Those in train/, test/ and half/ append Ucos, Fcos, Usin, Fsin, σ10, σ30, σ50, in that order. Files scores.csv and scores2.csv contain every forecast. The summary columns are launch class, channel (1 local, 2 coherent), cutoff, horizon, model, total, detector gates passed, full passes, median fractional error in ppm and median maximum unwrapped phase error in radians. In permutation.txt, the seed rows list width, gate, pass, minimum E50/E₀, prediction, observed rate, absolute fractional error, maximum phase error, minimum relative amplitude and worst fractional interval error. The half-step comparisons are in sensitivity.txt with predicted and measured rates and two sets of (ppm, phase, pass), before and after the leading vacuum-rate adjustment.
