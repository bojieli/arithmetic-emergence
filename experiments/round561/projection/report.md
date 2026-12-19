# R561 · Can a single preparation reveal the two source waves?

Yes, for these templates and geometry. Five hidden unequal pairs each supplied just one 681-time waveform at known common translation j0. No test timing data entered the forecast. All five passed. The worst oriented source error was .000465 in complex amplitude. The largest error in the actual single-preparation timing was .000309 ppm. The two additional ingredients beyond the earlier single-shift fit are a temporal frequency window and a dipole measurement.

## Why the time window helps

The earlier R554 single-j0 estimate missed a common amplitude by .025. Its unfiltered waveform contained several terms with different phase dependence. Looking at R540,544,547 templates, the internal-translation Fourier harmonic 1 of the quadrupole and dipole peaks near temporal angular frequency −.378. The opposite harmonic is centered around −1.58. Other strong components include the slow background and a band around −.8. This suggests that projection in time can replace physical cycling of the two sources against A. The success below depends on the spectral separation in this family. The amplitude measurement still needs a time reference and a known counter relationship.

We tested this idea on the already revealed R554,558 histories. Each case and shift was treated separately. With no time filter the maximum complex error was .502 under the simple conjugate-linear model. With a Hann window at t400…1080 and FFT bins satisfying −.50 < ω < −.25, the worst error fell to .000269. The R554 dipole was set to zero by exact symmetry in development. We then froze the method before receiving new data. The band, templates and scorer have hashes in method.sha256 and forecast.sha256.

## Frozen measurement and timing model

Use fixed spherical surfaces r20 and r40. At each integer time form spatial dipole and quadrupole ratios d=W₁/W₀ and s=W₂/W₀ in the k=2 internal channel. Apply the same time filter to each observed and calibration series. Estimate u=(L+R)/2 from s−s₀ by conjugate complex projection against the half difference of common +1 and −1 quadrupole templates. Estimate v=(R−L)/2 from d using the opposite (−1,1) dipole template. Thus L=u−v and R=u+v. Unlike R558, all calibration histories and the timing equation here use j0. Prior rates yield

    y₀ = .38282158 − .06795211 Re(u) − .41748158 Im(u)
         − 1.00373376 |u|² − .95117454 |v|².

The constant is the real j0 exterior-zero launch, distinct from the shift average +.35203738. Its subtraction by the model corresponds to changing a specified component of the initial exterior field and momentum. Self-radiation, core modes, and other preparation effects remain at that reference.

## New blind trials

The entries are maxima across five new hidden pairs. Timing and corrected errors are in ppm. Corrected error is the difference of the observed rate after removing predicted nuisance from the true j0 zero. The independent CPU model has a different zero, so the two timing errors can differ.

| Calibration and readout | L error | R error | Timing error | Corrected error |
|---|---:|---:|---:|---:|
| Empirical, both radii | .000464 | .000252 | .000309 | .000309 |
| Empirical, real part only | .000456 | .000252 | .000292 | .000292 |
| Empirical, r20 only | .000490 | .000256 | .000365 | .000365 |
| Empirical, r40 only | .000475 | .000250 | .000290 | .000290 |
| Projected CPU, both radii | .008256 | .007680 | .010775 | .004291 |

The primary timing RMS error was .000193 ppm and the independent CPU timing RMS error was .007881 ppm. The primary template noise gains for independent complex white noise were 1089 on u and 1395 on v. Actual errors with correlated fluctuations could be larger. The earlier direct first-difference estimator in ../compact provides a separate check using the same hidden data.

## Exploratory scalar readout

A real part of a complex ratio is still constructed from internal components. To address this limitation, we retrospectively formed the scalar intensity |W(k=2)|² using reconstructed spatial fields through ℓ=6, integrated its real angular moments, and used the same band and solver. Maxima over the five cases were .000504 in amplitude and .000293 ppm in timing. Truncating at ℓ=2 changed the former to .000502. The separate real k=2 field surrogate had errors exceeding unity at low frequency but reached .00196 and .00105 ppm in a selected band (−.78,−.56). This surrogate omits the other internal modes present at one counter. The computations were exploratory on these cases. Measurements of actual counter fields and invariants in fresh states are required. Nothing here yet derives a calibrated detector from the same dynamics or removes dependence on the geometry, timing standard, orientation and templates.

## Reproduction

Use ../../round408/clocks/.venv/bin/python. develop.py prints the spectral peaks, tune.py runs retrospective window tests, once.py reads only the hidden d,s arrays and older calibration templates, and score.py uses the revealed measurements and checks the commitment. intensity.py runs the retrospective controls, with their last eight rows stored in intensity.txt. The separate axial calculation and commitment are in ../compact. Earlier R554 and R558 readers are dependencies.

## Exploratory unknown offset

unknown_j.py takes reconstructed k2 intensity, compares the (−.9,−.7) quadrupole band to each earlier zero template and selects the nearest common translation before using the (−.50,−.25) band. This scored 10/10 on the individual shifts from R554 and R558, with complex error below .000264. Each best distance was below 2.11% of the next closest. unknown_time.py additionally searches possible integer starting indices within t400…1080. Using eight random contiguous windows from each of these ten records per length, the 240- and 400-frame tests identified all offsets and shifts, with worst complex errors .000760 and .000522. At 64 and 128 frames, 1.25% and 2.5% of trials respectively selected a wrong time, with worst amplitude errors above 1. The shared underlying trials and overlapping windows are correlated. These retrospective checks assume a known sampling interval and prior timing range.
