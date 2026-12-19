# R563 · A real scalar can identify two hidden exterior waves

**The registered two-frame variance test failed on all five pairs.** At the same start time, adding one frame made all five pass. The full-record frequency-band method also passed all five with maximum amplitude error .000425 and timing error .000190 ppm. A retrospective check found that the three-frame success depends strongly on start time. Sixteen frames using variance at radius 20 were much more reliable in this sample.

![Sliding-window performance on five blind pairs](windows.svg)

## What the observer receives

Each hidden source amplitude was drawn independently from uniform modulus .3 to 1.1 and uniform phase. Five fresh unequal pairs each yielded one j=0 record at known spatial orientation. The primary scalar is the sum of squared deviations across the five internal z counters at a designated row. Permuting these counters leaves the scalar unchanged. The secondary fields are the k=2 carrier intensity and one labeled real counter. We interpolated all five real components to each measurement point before forming the scalar. For variance and intensity we supplied spatial Legendre degrees 1 and 2 divided by the monopole. For the labeled counter we supplied unnormalized degrees 1 and 2. All are real. A single radius still requires angular measurements over a sphere.

The prelaunch nonce commitment and both agents' forecast hashes were checked before reveal. Only the six identically measured template arrays and blind scalar arrays were retrieved before forecast freeze. The first calibration launch was stopped before inspection to correct a missing spline prefilter on the time axis. The replacement outputs use the same prefilter on every axis and no measurements from the discarded launch. Compact archives reproduce both sets of blind and calibration observables exactly. Templates and target use the R550 taper in the D260 BAB geometry at h2 dt=.05. The timing target is the j0 matched R88 residual, unavailable at inference.

## Frozen scores

The direct estimator infers the half-sum and half-difference using real two-column templates, four iterations of even-power correction, and prior j0 timing coefficients. A pass requires both complex amplitudes to have errors below .02 and timing error below .025 ppm. The short windows start at t400. Values are maxima over five pairs.

| Signal and method | Amplitude | Timing ppm | Passes |
|---|---:|---:|---:|
| Variance, two frames differenced | .174010 | .160670 | 0/5 |
| Variance, three frames differenced | .013131 | .010959 | 5/5 |
| Variance, three frames at r20 alone | .008302 | .006764 | 5/5 |
| Variance, sixteen frames at r20 alone | .000900 | .000733 | 5/5 |
| Variance, full frequency band analysis | .000425 | .000190 | 5/5 |
| Carrier intensity, two frames | .113040 | .066589 | 1/5 |
| Carrier intensity, three frames | .004584 | .004489 | 5/5 |
| Carrier intensity, full frequency band analysis | .000462 | .000164 | 5/5 |
| One counter, sixteen frames | .013042 | .014447 | 5/5 |
| One counter, full frequency band analysis | 1.693691 | .561926 | 0/5 |

Full-record frequency bands were specified independently by geometry. The second estimator uses the same calibration runs and measures the same pairs. Scores are correlated. The direct unbounded iteration may diverge on poorly constrained snapshots. Its failure does not imply a general information-theoretic lower bound.

## Why two frames are fragile

Two real moments per radius measured at two times give four first differences across the two radii, just enough for four real unknowns if the response is accurate and full rank. At t400 the variance half-difference condition number was 39.71. With three frames it fell to 1.20. The half-sum condition number fell from 9.55 to 1.09. The other six frozen two-frame starts between 500 and 1000 yielded only 0 to 2 passes each. A linearized sensitivity model using independent errors of SD 10⁻⁸ per scalar input gave worst per-side RMS amplitude perturbations .00539 at two frames and .000306 at three. This scenario does not estimate actual numerical noise. The measured two-frame failures are larger. Calibration error also matters.

## Retrospective start-time audit

windows.py tests all possible contiguous intervals of several lengths inside the original 681-time record, holding templates, timing coefficients and labels fixed. The overlap between intervals means that the counts below measure sensitivity within these five trajectories. They are not independent replications.

* Both-radii variance first differences passed all cases at 0 of 680 two-frame starts and 9.28% of 679 three-frame starts. Sixteen frames yielded 99.55%, and 32 frames passed every start.
* Radius-20 variance alone passed every sixteen-frame start, with worst amplitude .00554 and timing .00510 ppm. At three frames this radius alone passed all cases for 65.7% of starts. The unweighted estimator can be degraded by adding the outer sphere.
* Both-radii carrier intensity passed all starts at four frames and 99.26% of starts at three.
* The single labeled counter passed all cases for 53.0% of sixteen-frame starts. A 256-frame interval was sufficient here for all starts.

Known time alignment, a fixed spatial center, the designated internal row and access to angular measurements remain assumptions. The high accuracy is specific to these calibrated sources, operator, separation and aperture. A source-independent observer protocol would require tests with new geometries and unaligned time origins.

Use the round417 relational Python environment for verify.py, calibrate.py, noise.py, windows.py and plot.py. See verification.txt, scores.csv, calibrate.txt, noise.txt and windows.csv. Raw observations are retained in data/. Frequency-based inference and controls are in ../projection.
