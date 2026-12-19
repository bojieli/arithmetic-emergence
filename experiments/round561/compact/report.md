# R561 · One waveform per hidden pair

Five independently hidden unequal pairs each provided just one preparation at j=0. **All five were recovered using a fixed frequency band**, including the signs and the held-out timing at that preparation. Our separate direct fit on the unfiltered waveforms failed on all five. Taking one temporal difference before the direct fit restored five passes.

## What was supplied

Each unknown pair used independent OS-random amplitudes with uniform radius .3–1.1 and uniform angle. The input was committed with a 256-bit nonce before the run. Blind measurements contained only the fixed-origin complex dipole and quadrupole divided by the monopole of the internal k=2 component. Each waveform spans 681 times from 400 through 1080, at radii 20 and 40. Neither the inputs, timing, nor centroid was delivered before forecasts. Each of five independent cases had one known translation j=0. One waveform here supplies far more data than one scalar clock reading.

The geometry agent froze the temporal band and calibration before measured waveforms were available. A second method in this directory used a direct unfiltered linear dipole estimator, iterated quadratic correction for the quadrupole, and preregistered variants. Both independent forecast hashes were verified before retrieving the sealed data. Local replay reproduces both complex ratio arrays within 6×10⁻¹⁸.

## Frozen scores

A pass requires both complex amplitudes within .02 each and the actual j0 R88 residual within .025 ppm. Timing is scored over 900–1100. Its zero-preparation baseline comes from the corresponding j0 R540 case.

| Estimator | Max amplitude error | Max timing error ppm | Passes |
|---|---:|---:|---:|
| Empirical band −.50 to −.25 | .000464 | .000309 | 5/5 |
| Same band, real part only | .000456 | .000292 | 5/5 |
| Same band, radius 20 only | .000490 | .000365 | 5/5 |
| Same band, radius 40 only | .000475 | .000290 | 5/5 |
| CPU projected templates, both radii | .008256 | .010775 | 5/5 |
| Direct full waveform | 2.2824 | 4.5993 | 0/5 |
| Direct first temporal differences | .000622 | .000203 | 5/5 |
| Direct single time, both radii | 1.5769 | 1.9546 | 0/5 |

The real-part control uses one quadrature of normalized complex ratios. It still presumes the internal k=2 projection and normalization. The scalar target is the particular preparation's rate. No five-translation mean can be independently measured from this trial.

## Failure mechanism and ambiguity

Reflection swaps the two sources and reverses the dipole. The half-difference D=(R−L)/2 is inferred from that odd observable. Raw direct fits for D failed despite singular values of 3.96×10⁻⁵ and 3.32×10⁻⁵, a condition number of only 1.20. After revealing labels, we found 99.999957% of the unmodeled dipole power at |ω|<.1 using a Hann window. Regressing that error on the imbalance |R|²−|L|² across the five trials reduced its RMS from 7.62×10⁻⁵ to 1.85×10⁻⁷. This diagnosis used the test labels and is not a blind fit. The frequency band avoids that slow response. Differencing suppresses it.

For first differences the smaller singular values for S=(R+L)/2 and D were 1.646×10⁻⁵ and 2.837×10⁻⁵ per unit amplitude. In the linearized inverse a 10⁻⁷ RMS waveform error in each channel could allow about .0096 of combined error per complex input, before template uncertainties and nonlinear feedback. The single-time outer-radius unbounded iteration diverged on one or more cases. This failure cannot establish a fundamental impossibility from one time sample. Retrospective first differences using t400,401 and both radii reduced maximum amplitude error to .00822, with .000365 over 16 frames. Those short-window variants need prospective validation.

See verification.txt and scores.csv for the full results and labels, diagnose.txt for post hoc checks, and ../projection for bandpass details. Run verify.py and diagnose.py with the round417 relational Python environment. The timing fit remains specific to D260, the known species and orientation, chord taper, shell radius, centroid convention and j=0. A single uncalibrated clock history would not provide the same observables.
