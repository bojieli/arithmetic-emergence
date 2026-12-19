# R870 | Breathing and carrier drift after a closed pulse

**A change in breathing phase accounts for part of the oscillation and very little of the long-window carrier shift.** In the homogeneous radial model the two effects coexist. At the finer time step W mainly changes its breathing amplitude. M and P change both phase and amplitude. Resolving the carrier directly gives fractional frequency changes of −0.201, +1.534 and +1.268 ppm for W, M and P. A synthetic control that changes the breathing modulation while keeping the carrier fixed generates less than .02 ppm of apparent drift over the same long window.

These are pulse-dependent finite-time responses of prepared internal states. The external incident field has already disappeared. An altered state can change its mean frequency through nonlinear coupling to the breathing amplitude itself. This analysis separates the measured carrier shift from readout bias caused by breathing phase. It cannot distinguish every possible physical cause of the carrier shift or establish a permanent detuning.

## 1. Extract breathing without the clock's accumulated count

Use the R858 linear radial trajectories for the R850 pulse, ending at 450. Work in the 25-component complex counter-k2 sector Z at the center. Denote the isolated norm by r, its linear perturbation by δr, the integrated clock phase by φ and its variation by δφ. Recover δφ by undoing the R858 phase-to-age Jacobian. Over 540–8640 fit each of these four real signals with a quadratic trend, a fundamental and second harmonic using Hann weights and the prior R858 periods 1734, 704, 726. Let R and C be the complex fundamental coefficients for r and φ. For a small perturbation, the real part of δR/R is fractional amplitude change, the imaginary part is phase advance in radians. Test whether the independently observed clock variation δC equals C δR/R.

| Receiver | δR/R, gain | phase advance | δC/C, gain | phase advance | residual using phase only | residual using both |
|---|---:|---:|---:|---:|---:|---:|
| W | −10.25% | −.00125 | −10.32% | −.00088 | 100.0% | .76% |
| M | +3.80% | +.07210 | +4.00% | +.07005 | 49.6% | 3.54% |
| P | +2.80% | +.07549 | +2.75% | +.07602 | 34.0% | .93% |

Here h=2, dt=.0625. Residuals are complex harmonic amplitude errors divided by |δC|. The corresponding harmonic age amplitudes are 1495, 3032 and 4464 microtime. A change in the phase of a single shared breathing mode predicts opposite phase changes of the ±1 sidebands of the clock signal. An independent fit to the raw complex waveform below checks this very specific signature. Because the numbers summarize nearly periodic trajectories, adjacent samples are correlated and should not be treated as independent replications.

## 2. Bypass the clock's phase unwrapping

Project Z onto a fixed complex unit vector parallel to its isolated initial value to obtain z. The central peak maximizes |F(ω)|², where F is the Hann-windowed Fourier sum of z with time origin at the record midpoint. Search around the isolated carrier within 0.3 breathing frequencies. For the linearized perturbation δF, implicit differentiation of the stationarity condition gives

    δω = −Re[δF′ conj(F) + F′ conj(δF)] / [Re(F″ conj(F)) + |F′|²].

This method directly tests a carrier shift. It does not use the increments of phase between successive observations to calculate the change. The isolated count only seeds the frequency search. Independently maximizing summed Fourier power across all 25 channels in multi.py reproduces the projected result to within .00001 ppm.

| Receiver | spectral shift dt=.125 | spectral shift dt=.0625 | separate channel range, finer dt | joint sideband fit |
|---|---:|---:|---:|---:|
| W | −.2056 | −.2006 | −.2044 to −.1956 | −.1995 |
| M | +1.6370 | +1.5338 | +1.5052 to +1.5590 | +1.5338 |
| P | +1.3070 | +1.2683 | +1.2683 to +1.2684 | +1.2668 |

In joint.py fit the isolated z and its variation simultaneously across frequencies carrier+k×breathing for k=−2…2. Each complex coefficient is quadratic in centered time. Evaluate the phase derivative of their ratio at the record midpoint. This allows each sideband independent phase and amplitude changes. Moving the truncation to k=±1 or ±4 changes the inferred carrier by less than .001 ppm. M's sidebands shift in phase relative to the carrier by −.07195 and +.07259 rad, P's by −.07445 and +.07403. Both agree with the separate breathing estimate. W's two sidebands change in amplitude by −10.29% and −10.53%, with relative phases near zero. Individual sideband *frequency* estimates, especially W's weak upper sideband, are sensitive to line separation and fit choice. They are not reliable enough here to assign a stable shift of the breathing period.

### Leakage controls

Demodulate the actual isolated trajectory to v=z exp(−iωt) and remove its Hann-weighted mean v₀. Apply the measured breathing gain g and phase change q to generate a synthetic perturbation of the residual modulation,

    δz = exp(iωt) [g (v−v₀) + (q/Ω) v′],

where Ω is the breathing angular frequency. For a genuine modulation with many harmonics this is a first-order time translation and gain change. It shifts all demodulated fluctuations, including some that may be unrelated to the breathing mode. A second control estimates g and q locally from the complex ratio of demodulated δr and r, with Gaussian smoothing of width .4 breathing periods. Recompute the spectral estimator on both controls. At the finer step:

| Receiver | phase only | phase plus gain | time-varying phase and gain | actual shift |
|---|---:|---:|---:|---:|
| W | −.00005 | −.00005 | −.00082 | −.20064 |
| M | +.01385 | +.01385 | +.01366 | +1.53376 |
| P | +.01844 | +.01844 | +.01643 | +1.26833 |

A +2 ppm injected carrier shift is recovered within .00002 ppm. A pure time translation by the common −.37986 delay contributes under .001 ppm to the summed-power estimate. The leakage numbers are measured controls, not uniform error bounds. Short intervals can behave differently. In 540–4320, a synthetic W gain and phase variation gives +.208 ppm versus an actual shift of −.066 ppm. With fewer than three W breathing cycles the method does not reliably resolve very small drift. In 1000–8100 the actual shifts remain −.193, +1.532 and +1.277 ppm.

## 3. Match the receiver cycle explicitly

Demodulate its norm at the prior breathing frequency and smooth in the complex plane with a Gaussian of width .4 periods. Use the unwrapped angle plus the carrier of that demodulation as a breathing coordinate. Fit accumulated clock phase versus time at equivalent points in successive cycles between 720 and 8280, varying the chosen offset across 16 equally spaced angles. The fitted slope variation includes movement of the observation times. Explicitly, if xᵢ are centered crossing times, w is the baseline slope and eᵢ the fit residuals,

    δw = Σ [ xᵢ (δφᵢ + (φ′ᵢ−w)δtᵢ) + eᵢ δtᵢ ] / Σ xᵢ².

At dt=.0625, median shifts across offsets are −.201, +1.062 and +1.330 ppm. Ranges are [−.236,−.172], [+.268,+1.096] and [+.994,+1.739]. All offsets preserve the inferred signs. M is particularly sensitive to this estimator. Varying the smoothing width from .3 to .5 periods preserves median signs. A direct local subtraction of estimated modulation is sensitive to filtering and can worsen the residual, especially for M. The joint global fit is more stable. See breath.txt.

A sweep of window choices with endpoints spaced by 90 confirms the weak receiver is marginal on short records. For windows of length 3600, W's carrier shifts range from −.449 to +.058 ppm. Every tested window of length 5400 or 7200 preserves all three signs. The finer-step ranges for duration 7200 are [−.209,−.188] for W, [+1.493,+1.577] for M and [+1.266,+1.289] for P.

## 4. Full nonlinear radial experiment

Extend the R858 spherical-mean incoming wave to t=8640, separately at full strength and reversed sign. Compare each to its isolated solution. Use the actual spectral peak in each trajectory, keeping the same projection and time window. A positive pulse here means the original R850 sign, a negative initial excursion of the incident scalar.

| Receiver | original | reversed | odd half-difference | even half-sum | matched-cycle median odd |
|---|---:|---:|---:|---:|---:|
| W | −.18433 | +.21734 | −.20084 | +.01650 | −.215 |
| M | +1.74160 | −1.32368 | +1.53264 | +.20896 | +1.070 |
| P | +1.45036 | −1.07993 | +1.26514 | +.18521 | +1.334 |

Entries are ppm, dt=.0625. All nonlinear odd spectral shifts agree with linear spectral shifts to within .004 ppm at this step. At dt=.125, the odd shifts are −.206, +1.633 and +1.296 ppm. Differences between the steps exceed the nonlinear odd versus linear discrepancies. The nonlinear matched-cycle check uses separate crossing times on each trajectory and preserves the same signs at all 16 offsets. The common time translation is included in this nonlinear experiment. Its contribution to a breathing phase is Ω times the delay, about −.0034 radians for M, so exact identity with the curvature-only harmonic phase is unnecessary.

In an additional check using the original shorter R858 nonlinear records, compare both signs at full and quarter amplitude through t=4320. These records contain integrated phase, so estimate spectral power using exp(iφ). At dt=.0625 the odd frequency shifts divided by strength agree within .0006 ppm across the two strengths, and the even shifts divided by squared strength agree within .00002 ppm. This supports approximate first- and second-order behavior for that readout. The shorter record does not by itself resolve W's drift.

## 5. Suppress the breathing response while retaining carrier shift

A separate exploratory intervention in shape.md was specified after the single pulse analysis. Use M and leading pulse midpoints 180, 300 and 510. All three pulses have 60-unit transitions and return 120 units after their respective leading midpoints. Compute each response separately from the same isolated preparation. Fit only the real and imaginary parts of δR/R for the M norm over t=800–4320 at dt=.125. Form the cross product of those two rows and normalize its largest magnitude to one. The resulting weights are −1, +.1813949811 and −.9756104600. No clock readout or carrier slope was used to choose them.

The preselected criterion was a residual breathing response below 10% of the largest individual response in 4320–8640 while keeping over 10% of the largest individual carrier shift. Keep the same weights at both time steps. The interval is a temporal holdout within the same trajectories, not an independent physical replication.

| dt | interval | norm harmonic residual | clock harmonic residual | carrier shift | carrier retained |
|---|---|---:|---:|---:|---:|
| .125 | 800–4320 | 0 by construction | 1.26% | −.784 ppm | 30.7% |
| .125 | 4320–8640 | 2.89% | 3.46% | −.747 ppm | 22.9% |
| .0625 | 4320–8640 | 3.29% | 3.69% | −.765 ppm | 26.0% |
| .0625 | 800–8640 | 1.48% | 1.69% | −.771 ppm | 28.0% |

The response vector for the carrier has a component outside the span of the two norm responses. At dt=.0625 the orthogonal residual is 11.86% of the carrier vector norm on 4320–8640 and 14.35% on 800–8640. The three responses are strongly related, with finite numerical separation. The result only separates the measured dominant harmonic from the central spectral response. Other internal modes and ongoing relaxation remain possible causes of the shift.

A full nonlinear radial check used these three pulses at h=2, dt=.125 in the actual launch data, for both signs. On 4320–8640 the positive and reverse carrier shifts were −.59349 and +.89418 ppm. The odd part was **−.74383 ppm** versus the linear prediction −.74677. On 800–8640 it was −.75909 versus −.76146. The odd norm harmonic magnitude over the late half was .006253 before removing the common time displacement, 7.56% of the largest individual linear response. Subtracting the predicted +.68155 time translation times the isolated derivative gives .002381, or 2.88%. The raw and corrected age harmonic amplitudes were 220 and 116 microtime, versus 3348 for the strongest individual linear response. Both comparisons support the separation. The carrier comparison itself used raw peaks with no displacement subtraction.

## Reproduction and files

Run `bash replay.sh` to regenerate the analysis from saved arrays or `bash replay.sh full` to rerun all new radial evolutions as well. Use the R408 Python environment or set PYTHON to a NumPy/SciPy Python executable. The full run compiles only local CPU code. It uses the shared local R858 source, profiles, graph and archives, and writes within this directory. Storage for new records is about 41 MB.

* study.py, multi.py, joint.py and trim.py estimate frequency shifts using direct spectral peaks, multichannel peaks, explicit sidebands and moving time windows. Results are in spectral.txt, multi.txt, joint.txt and trim.txt.
* harmonic.py, breath.py and leak.py test phase and amplitude decomposition, crossing-based estimates and synthetic modulation. harmonic.txt columns after the interval are trend variation, real and imaginary parts of δR/R and δC/C, clock oscillation amplitude, residual fractions using phase only and both, and phase-only contribution magnitude.
* finite.py, nonlinear_check.py, matching.py and quarter.py cover opposite finite pulses and the amplitude control. See nonlinear.txt, matching.txt and quarter.txt.
* shape.py, shaperun.py, cancel.py, rank.py, shapenl.py and shapetest.py implement the cancellation control. cancel.txt reports each input separately followed by the fixed linear combination. rank.txt and shapetest.txt give the independent row and nonlinear tests.
