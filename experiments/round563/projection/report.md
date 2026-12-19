# R563 · A real scalar readout and the two-frame limit

Five new hidden pairs each provided a single real waveform at known j0 with no timing, motion, or complex phase disclosed. The angular dipole and quadrupole of the counter variance predicted all five timing shifts to within .000190 ppm. Single snapshots and two frames failed the primary thresholds. A later diagnostic identifies a missing contribution from products of even and odd incident components.

## Measurements and primary outcome

At internal row zero, the scalar S=Σ_z(X_z−mean X)² is unchanged by all permutations of the five counters, even if reordered independently at each event. It requires access to all five values at that row. The corresponding intensity I=|Σ_z X_z exp(4πiz/5)|² is invariant to cyclic translation and reversal. The third observable X₀ requires a labeled counter. On each fixed sphere at r20 or r40 take spatial Legendre coefficients at ℓ1,ℓ2. Normalize each by ℓ0 for S and I only. Use t400…1080. The matched zero reference is R561 j0 at +.38282158 ppm, which retains interior emission. The unknown L,R multipliers change the initial exterior sector only. All timings are R88 matched j0 values at t900…1100.

The temporal band, projection method and timing equation come from R561. We applied the same 681-point Hann window and frequency interval (−.50,−.25) to S and I. The X₀ control used (−.78,−.56) identified in a retrospective k2 surrogate. Each case succeeds when both complex errors are below .02 and timing and corrected errors are below .025 ppm. The table gives worst absolute errors across the five hidden pairs.

| Method | Passed | Max complex error | Max ppm error |
|---|---:|---:|---:|
| Variance, primary band | 5 | .000425 | .000190 |
| Intensity, band | 5 | .000462 | .000164 |
| Raw counter, surrogate band | 0 | 1.69369 | .56193 |
| Variance, difference t401−400 | 0 | .17401 | .16067 |
| Intensity, difference t401−400 | 1 | .11304 | .06659 |
| Raw counter, difference t401−400 | 1 | .27691 | .36382 |

The primary timing RMS was .0000906 ppm. The real counter control reversed the sign of the imaginary response on the known common i launch. After this calibration check, before opening the hidden fields, we added a secondary two-column real regression on the chosen band. It reduced the maximum X₀ amplitude error to .182, still failing 4/5 cases. Unfiltered snapshot and two-frame joint fits also failed, with genuinely divergent iterations for some power snapshots. Four iterations are a numerical prescription without a convergence guarantee.

## Conditioning

For variance, the t401−400 real linear matrices for u=(R+L)/2 and v=(R−L)/2 have singular values (8.05, .843)×10⁻⁵ and (11.04,.278)×10⁻⁵. Both have rank two. The worst-direction response is weak. Independent additive real observation noise of RMS σ yields linear amplitude RMS gains 168745σ and 508895σ before quadratic updates, compared with only 1525σ and 1646σ in the primary band. At one radius the single temporal difference supplies just one real value per angular order, hence only one linear constraint per complex component. Rank alone cannot establish accuracy or unique nonlinear recovery.

## Retrospective diagnosis

Sliding the first-difference estimator through the five disclosed records, only 9.3% of variance windows with three consecutive samples met both gates for all five cases. All 32-frame variance windows did. The corresponding fractions for k2 intensity were 99.3% at three samples and 100% at four. Raw X₀ failed some cases even at 32 consecutive samples. These windows are correlated.

The odd spatial response must flip under v→−v. Its allowed quadratic terms include real and imaginary parts of uv and u conj(v) as well as the two components of v. The primary short estimator modeled only the linear components, using a mixed trial that also excites the omitted terms. We fitted all six odd directions per radius and time on the known calibration runs and four out of five revealed pairs, withholding each fifth pair in turn. The even model was left as before. Simultaneous nonlinear least squares on t401−400 now gave worst amplitude errors .0522 for S, .00193 for I and .000688 for X₀. Corresponding timing errors were .05586, .00128, .000303 ppm. This is a retrospective fit with only six nonzero odd calibration rows per fold, so the odd design has no spare degrees of freedom. R566 tests new pairs. It would be premature to treat any readout as a detector arising from the same dynamics.

## Reproduction

Use ../../round408/clocks/.venv/bin/python. Verify method.sha256, extra.sha256 and forecast.sha256. Concatenate the output of estimate.py and extra.py to reproduce prediction.txt. score.py reads the revealed raw measurements. conditioning.py prints singular values and noise amplification. minimum.py and polynomial.py inspect retrospective windows and odd response terms. ../compact supplies the corrected interpolation of real fields and separate checks of the sealed launch and forecasts.
