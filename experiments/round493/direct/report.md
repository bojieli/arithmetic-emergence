# R493 — Matched speeds on two original-rule clocks

**Prepared boosts pass. Pure phase kicks fail speed matching at .3 and .5.** A slow kick at .04 meets the .001 speed-matching criterion and resolves time dilation within about 2% of the slowdown. The data distinguish how a clock is set moving from the covariance of an already moving solution.

## What was measured

Take the R466 four-harmonic cores with input frequencies .394591845 and .407, both under orig. They are two different profiles of the same 25-component family. Evolve the rest histories on h=.5 dt=.025. Use axisymmetric 3D physical space with the y and w labels suppressed. Launch at rest time 100 and evolve freely with no subsequent forcing for t=0…60. The measurement spans about three cycles and does not probe the slow transverse instability.

The primary speed comes from a line through the measured maximum of axial counter-2 intensity summed over the x-cell index. No phase or target speed enters this fit. Read the x=0 counter phase on that line. Normalize its fitted slope to a separately evolved unboosted axial reference. Compare to sqrt(1−v²) at that measured speed with common c=1 supplied by the gradient and kinetic coefficients. No speed coefficients were fitted to a clock. Control estimates use the full axial intensity centroid, t=15…60, or the reference history sampled at the measured proper time. The zero control is the denominator, so its rate ratio is unity by definition. Its fitted motion is negligible.

## Boost covariance

Each initial slice uses the entire evolving rest profile at z′=γz, t′=100−γvz and its chain-rule transformed time derivative. The subsequent simulation solves all fields independently. This builds in a Lorentz transformation of the initial data, and tests its compatibility with dynamics. Fine-grid h=.5 dt=.025 results follow. The .5 speed was withheld from any model adjustment.

| input ω | nominal v | measured v | clock ratio | prediction | residual |
|---|---:|---:|---:|---:|---:|
| .394591845 | .3 | .3001186 | .9539068 | .9539019 | +4.92e−6 |
| .407 | .3 | .2999813 | .9539469 | .9539451 | +1.83e−6 |
| .394591845 | .5 | .50001685 | .86602287 | .86601568 | +7.20e−6 |
| .407 | .5 | .49999301 | .86603241 | .86602944 | +2.97e−6 |

At .5 the raw speeds differ by .000024 and the residuals by .00000423. The centroid-based speeds agree within .000002 and the corresponding residuals change by less than 2e−9. Starting the peak fit at 15 instead gives +4.37e−6 and +3.06e−6. At h=1 changing dt from .1 through .05 to .025 changes the first profile's .5 residual from +3.69e−5 to +2.53e−6 to −6.08e−6. The step differences fall by about four. Holding dt=.025 and changing h from 1 through .75 to .5 gives −6.08e−6, +3.54e−6, +7.20e−6. The second profile gives −6.11e−6, +.49e−6, +2.97e−6. This resolves the .001 test with substantial margin. Remaining few-parts-per-million discrepancies are comparable to numerical and sampling sensitivity and cannot be identified with physical violations.

## Uncontracted phase kicks

Rotate the field and momentum by the same spatial phase pattern with common k/ω=γv, leaving the rest envelope and time quadratures untouched. Rotate counter harmonics 1 and 2 with signed weights −2 and 1 in the positive Fourier basis. This operation is not a continuous symmetry of orig. It creates an excited clock. There is no contraction, tilted rest slice or subsequent external field. The applied phase gradient is informed by the nominal speed. No separate tuning was used.

| nominal launch | measured speeds | ratio residuals | speed match |
|---|---|---|---|
| .3 | .290112, .294296 | +.000770, +.000485 | fail |
| .5 | .485056, .493271 | +.002308, +.001353 | fail |
| .04 | .038490, .039284 | +.0000128, +.0000131 | pass |
| .08 | .076723, .078271 | +.0000583, +.0000528 | fail |

The first two rows use h=.5 dt=.025. The last two use h=.75 dt=.025 and were added after the speed mismatch. At .04 changes from h=1 are below 3e−9 in residual. The slowdown is only .00074–.00077, so an absolute .001 screen alone would admit a clock that never slows. Errors relative to the predicted slowdown are 1.73% and 1.70% and remain below 2.4% under the later fit. This weak-kick follow-up tests a small signal and its speed tolerance is about 2.6% of the speed. It lacks the time-step ladder of the main runs.

## An informative failure at matched speeds

A further partially boost-informed control keeps the uncontracted envelope and phase gradient, and supplies a moving-envelope term −v∂z X and γ-scaled rest quadrature before the rotation. At nominal .3, h=.75 and dt=.025 it yields measured .300028 and .300210, **passing speed matching but failing timing**. The rate errors are −.003356 and −.001230 even though center amplitudes stay above .9999. This is a warning against interpreting any speed-matched object as an ideal clock. At .5 the measured speeds .499320 and .501131 also fail matching. These controls change the initial state at fixed measured motion and show that ideal timekeeping depends on preparation. They do not test a naturally relaxed clock or a self-generated collision.

## Replay

From this folder run `sh go.sh` to generate the two radial reference histories and 66 axial simulations, including the 16 exploratory runs. The archived score.csv has 264 rows, four estimators per trace. Run `OPENBLAS_NUM_THREADS=1 ../../round417/relational/.venv/bin/python score.py` for the primary table without evolution. The reference uses the same axial code as the moving profiles. The zero-start ratio therefore cannot establish unit accuracy independently. The continuum Lorentz form and common speed are supplied. No claim of universality for arbitrary observers, other forces or late saturated fields follows.

## Low-speed convergence after the original series

The time-step ladder initially missing for weak kicks is now complete. The primary peak estimator gives these differences in parts per million of rest rate between the moving rate ratio and sqrt(1−v²) at the measured speed. Same nominal .04 kick, h=.5, initial state age 100, score t=0–60.

| profile | dt=.1 | .05 | .025 | .0125 | second-order dt extrapolation |
|---|---:|---:|---:|---:|---:|
| .394591845 | 13.033 | 12.856 | 12.812 | 12.800 | 12.797 |
| .407 | 13.292 | 13.134 | 13.094 | 13.084 | 13.081 |

Consecutive differences shrink by 3.993–3.999 as dt halves. At dt=.025 the h=1,.75,.5 ladder is 12.808,12.810,12.812 and 13.092,13.094,13.094 ppm, respectively. Replacing the maximum with the centroid gives extrapolated 12.933 and 13.148 ppm. The positive offsets plainly survive refining the moving evolution. The initial radial history and finite sampling cadence are still common inputs.

Changing the readout window to 15–60 at h=.5 dt=.025 produces 11.09 and 17.88 ppm. More importantly, applying the identical kick at native age zero, avoiding all interpolation of an evolved rest history, produces 28.12 and 11.38 ppm. The calibration offsets depend on the state of the clock before the kick, even when numerical errors of its later evolution are small. These measurements are made with a free post-kick field that need not follow an exact Lorentz orbit.

A separate fresh-state series extended the boundary and duration. With h=2 dt=.05, peak-based residuals in the successive windows 0–60, 60–120 and 120–200 are 28.05,42.54,23.80 ppm for the first profile and 11.38,7.65,7.89 ppm for the second. The overall t=0–200 speeds .038978 and .039441 meet the .001 matching criterion. The corresponding overall residuals are 35.84 and 6.62 ppm. Using h=1.5 dt=.1 instead gives 36.06 and 6.80 ppm. Each fit uses its own position line, which is why the overall value need not average the shorter ones.

**Conclusion.** The preparation-specific discrepancy survives resolution changes, changes with elapsed time and differs between profiles. A phase kick is distinguishable from a boosted copy of the same clock. There is no evidence here of a universal violation of boost covariance. The additional convergence checks comprise 40 new common-kick/reference evolutions, eight age-zero tests and 12 longer runs. After go.sh use `sh convergence.sh` to replay. The scripts reuse existing axial traces when present. Summary tables are convergence.csv, summary.txt and longresults.txt.
