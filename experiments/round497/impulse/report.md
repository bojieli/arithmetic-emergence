# R497 • What happens to a clock after a kick?

## Setup and validation

All runs use orig in the 25-component y,w-independent sector with axially symmetric physical space. Clocks A and B are the R466 four-harmonic preparations at ω=.394591845 and .407. Their common transformation algebra, field equations and approximate profile construction are held fixed. These are two states in the same family.

I ported the R493 fourth-order cylindrical spatial stencil and leapfrog evolution to double-precision CUDA. The first validation used a shorter axial domain and fixed outer cells. The .407 difference reached 4.0×10⁻⁸ and failed. Matching R493's axial length and free outer-cell drift, the new and CPU on-axis complex fields differ by at most 8.5×10⁻¹⁵ over |z|<35 through t=60. This tests stationary and .04 phase-gradient launches. All base runs use the corrected boundary algorithm. The nominal domain radius exceeds the observation horizon, and L=340 checks the L=280 boundary for T=240.

The new force comes from adding −λ f(t) z χ(r) ⟨δX²⟩/2 to the energy density, where δX removes the counter mean. The physical z coordinate lies along the motion. χ is unity to r=50 then tapers to zero over 30 units. Smooth f(t)=2 sin²(πt/D)/D on [0,D] integrates to one. At D=0 the same integrated strength changes P instantaneously. Either impulse is external and can do work. The object then propagates freely. No moving solution, contraction or given phase advance is imposed.

The phase is the argument of the k=2 counter Fourier coefficient at x index zero, cubic-interpolated to the measured trajectory. Compare with the phase of an identical freely evolved clock at rest, evaluated at the trajectory's cumulative proper time ∫√(1−v²)dt. For the reported error I use the slope of the phase difference divided by the rest phase slope. Fraction of slowdown means this error divided by 1−√(1−v_fit²), with v_fit the position slope on that same window. Velocity for the integral comes from a 41-sample cubic Savitzky–Golay derivative (sample interval .5). This does not assume a fitted speed during acceleration. All quoted post-release windows begin at the end of the specified drive. The amplitude disturbance is RMS fractional deviation of central modulus from the rest control at equal coordinate age. It includes changes in rest state and in tracking.

## Equal integrated strengths

The original peak and line-intensity centroid detectors were unreliable after abrupt kicks. In several cases the fitted local derivative even exceeded one, which invalidates this clock path. That is an apparent pattern speed. Smooth cases also show readout sensitivity. At λ=.0064, D=120, h=1 dt=.025, the peak detector gives apparent speed .02367 and .02133. The on-axis centroid gives .02147 and .02125. The better speed match from the latter does not establish that either follows the physical object.

I added a third, independent track, the center of I=N₂−4N₁ using cylindrical volume weighting through radius and |z|=150. This approximate internal action strongly suppresses interference between the dominant modes. It is not a conserved energy center. I evaluate it using the leapfrog momentum before the kick, staggered by half a step after t=0. All 28 detector reruns preserve the corresponding axis traces exactly. This is a follow-up diagnostic, chosen after seeing disagreement in the initial detectors.

At h=.5, dt=.025, λ=.0064, and the first 120 post-release time units:

| Clock | Duration | I speed | Error in ppm of rest rate | Error / slowdown | RMS disturbance |
|---|---:|---:|---:|---:|---:|
| A | 0 | .018960 | −1163 | −647% | .849% |
| A | 40 | .018861 | +30.7 | +17.3% | .114% |
| A | 120 | .018834 | −8.97 | −5.06% | .073% |
| B | 0 | .017506 | −938 | −612% | .623% |
| B | 40 | .017470 | +59.1 | +38.7% | .168% |
| B | 120 | .017446 | −37.8 | −24.8% | .207% |

The smooth D=120 drive reduces the absolute timing residual by factors of 130 and 25 respectively, with comparable post-release speed within each profile. Clock B is less disturbed at D=40 than 120. Neither equal-impulse comparison matches A and B within the .001 speed criterion. At λ=.0128 the D=120 errors are −5.01% and −26.3% of slowdown. With h=1, dt=.05 at λ=.0064 the corresponding result is −5.01% and −24.81%. Changing the velocity derivative width from 21 to 81 samples shifts the smooth cases by at most .029 percentage point of slowdown. Abrupt cases shift by up to 19.5 percentage points, far below the >600% residual itself.

## Matched speeds from stationary calibration

After the equal-impulse mismatch, use the linear momentum response calculated solely from the unperturbed initial data. Set λ=γv E / A, with A=−∫ zχ ⟨δX∂zδX⟩ d³r. This uses the relativistic target momentum as launch calibration. The actual trajectory still comes from field measurements. The initial radial integrals give E/A=.339004 and .366583 for A and B respectively. A wider force uniform through r=90 then tapering through 120 gives .338270 and .342158. The narrower drive acts less uniformly on the larger clock.

At target .02, h=1 dt=.05 the wide D=120 kicks give I speeds .019959 and .020006. The first 120 post-release timing errors are −.042% and +9.43% of slowdown, passing the nominal criterion in that window. But A changes from +22.9% to −24.0% in consecutive 60-unit windows. This cancellation prevents a claim of accurate instantaneous timekeeping. The narrower D=120 kicks give .019956 and .019989 yet the corresponding residuals are −4.98% and −24.97%. Matching speeds does not match the internal states.

## Interpretation

Applying a force to the same two physical clocks in a different way strongly affects the reading after release. The ideal inertial-clock theorem in a Lorentz-covariant continuum remains distinct from the response of an accelerated composite object with internal excitations. These experiments do not establish a universal bound on accuracy under arbitrary acceleration. They do show that excitation and the measured motion must both be controlled before comparing clocks.

## Longer free evolution and what its errors mean

For target .02, release at D=120, broad taper, h=1 dt=.05, the two clocks have I-center speeds .019966 and .020001 through **600 time units after release**. Integrating the measured path, the predicted slowdown over this interval corresponds to about .048 radians. For the 600-unit test I subtract the phase at release and normalize by the slowdown from the integrated measured path.

| Drive | Target speed | A slope error / slowdown | B slope error / slowdown | A maximum excursion / final slowdown | B maximum excursion / final slowdown |
|---|---:|---:|---:|---:|---:|
| Abrupt wide | .02 | −941% | −739% | 913% | 790% |
| D120 narrow | .02 | −1.44% | +18.73% | 2.38% | 13.60% |
| D120 wide | .02 | −2.41% | +.37% | 2.30% | 3.26% |
| D120 narrow | .04 | −1.54% | +17.42% | 2.32% | 12.44% |
| D120 wide | .04 | −2.45% | −.003% | 2.29% | 3.14% |

The fractional slope residual uses the ratio of phase-error slope to predicted slowdown slope, with both estimated from the same window. The maximum excursion uses the maximum absolute phase error between release and the end, divided by the endpoint slowdown. An error at an intermediate time can exceed 10% of the slowdown accrued at that moment. The broad taper supports good cumulative performance with limited short-interval accuracy. For example, B's successive 120-unit slope residuals at .02 are +9.43%, −3.88%, −11.12%, +21.27%, −2.71%. The abrupt controls at .04 no longer maintain matched speeds over the full 600 units. No claim that ramp duration alone guarantees accuracy is supported.

### Reproduction and stored traces

The run directory is cloudml:/public-tools/r497. No full-field time histories are saved. Scripts compile with TMPDIR set on the data mount. Use sh compile.sh, sh launch.sh for validation and sh go.sh for the base runs. run.py supplies the launch and on-axis diagnostics. long.py uses the same executable on a larger domain. meas.cu and meas.py are generated by prepare.py and include the volume I center. Compile with sh measure.sh. mtest.py runs those extra diagnostics at the two base resolutions. cal.py gives held-out impulse calibration. mkcal.py generates wide.cu and calrun.py, then ecal.py generates ec.cu and ec.py for energy diagnostics. Compile with /usr/local/cuda/bin/nvcc -O3 -arch=native on the GPU machine with the output named after each source. The production runners take one ω argument per job. Set CUDA_VISIBLE_DEVICES and OPENBLAS_NUM_THREADS=1. The filenames encode the profile, duration, impulse label, spacings, domain radius and observation time. D and v are zero in the corresponding rest run.

read.py provides the short-window CSV, with NaN for superluminal apparent track readouts. archive.py stores compact NumPy traces keyed by base filename. Rows are t, width, then four rows per detector (position, real and imaginary interpolated amplitude, mean field), then any available moment integrals. The compact files preserve all history needed to reproduce measured path diagnostics with history.py, compare_history.py and verify.py. The local interpreter is ../../round408/clocks/.venv/bin/python. For example use history.py cal wide >history.csv then compare_history.py. Earlier long.csv includes the uncalibrated detector series only.

### Independent paths and convergence

For the calibrated broad-taper v=.02 comparison I also computed volume energy centers through spherical radii 150 and 100. The stored energy uses synchronized canonical momentum, fourth-order spatial derivatives and the original field potential. The external interaction energy is excluded. The following results use D=120 and 600 units after release.

| Grid h, dt | Track | Speeds A/B | Slope errors A/B | Maximum excursions A/B |
|---|---|---|---|---|
| 1, .05 | E150 | .019929 / .019982 | −2.403% / +.360% | 2.254% / 3.252% |
| .75, .025 | E150 | .019929 / .019981 | −2.375% / +.387% | 2.252% / 3.237% |
| .75, .025 | E100 | .019913 / .019929 | −2.362% / +.355% | 2.267% / 3.233% |
| .75, .025 | I | .019966 / .020000 | −2.382% / +.401% | 2.300% / 3.245% |

All meet the follow-up integrated criterion. Abrupt wide forcing at the same target gives E150 slope errors −959% / −825% at the finer resolution. Its I and E speeds differ by nearly .001 for B. The smooth result is robust against the measured path choice among the three volume detectors and this refinement. The energy centers are computed inside fixed finite spheres to exclude remote radiation. They include the near-field halo. No representative center of a radiating body is exact.

Phase history plot (`phase.svg`) compares abrupt forcing with smooth narrow and broad forcing on separate vertical scales. The longer D=240 and 480 pulses leave only 480 and 240 free time units respectively, detailed in hist_summary.txt. For the narrower taper B shows slope errors +23.5% and +36.0% in those windows compared with +.09% and +.59% for the wider taper at h=1 dt=.05 target .02. Drive duration by itself is a poor predictor of performance.
