# A smooth neutralizing shell still seeds a spatial mean

A source can have exactly zero net drive yet generate a spatial mean in a nonlinear field. We tested whether the cubic response measured for two separated Gaussians predicts the onset of drift for a source with a different geometry. The central Gaussian has width 1.6, cutoff radius 8 and unit integral. The compensating shell has density proportional to minus sin⁴(π(r−28)/8) for radii 28 to 36 and zero elsewhere. It integrates to −1. The imposed density rises over 2,448 ticks and is held for another 24,576.

## What was predicted

Using the [third-order coefficient equations](../../round83/thirdorder/report.md), approximate the spatial mean by average(σ b) + Z. These terms are respectively quadratic and cubic in the unit drive. The linear contribution vanishes exactly. At each box size we computed the coefficient trajectories for checkerboard launch offsets −.1%, 0 and +.1%. The initial forecasts were saved and hashed before collecting the comparison runs. Each nonlinear trial used one source sign alone.

For both N = 400 and N = 600 we compared spatial means every 32 ticks, the time-series RMS discrepancy over ticks 8,192–12,288 from launch and the first crossing of .001 in absolute mean through tick 20,000. We also tested the normalized inverse-square gradient using each eight-tick average on the axis, face diagonal and body diagonal. We pooled radii 8–12 and 16–24 separately, taking the worst spatial RMS error in the last 2,048 ticks of each successive 8,192-tick interval after the ramp.

## The prediction survived a change in source geometry

All four first crossings occurred at exactly the predicted sample. This is a timing result at 32-tick resolution.

* N = 400, −.1% and +.1% offsets. Forecast and measurement both crossed at ticks 14,112 and 16,736, respectively. Early relative waveform errors were .068% and .224%.
* N = 600, same order. Both crossed at ticks 14,624 and 17,088. Relative waveform errors were .154% and .747%.
* Both tuned means remained below .000006 in absolute value. Their early absolute RMS discrepancies were below 1.5 × 10⁻¹⁰. The initial 8,192 post-ramp samples of both tuned gradient runs matched the R82 measurements byte for byte.

In all four detuned trajectories, the time-series RMS of the quadratic contribution to the forecast was below 10⁻¹¹ times the RMS of the cubic contribution during the forecast window. The pattern is explained by nonlinear excitation of the uniform mode despite linear cancellation. The critical background amplifies this small contribution. We used the same discrete model and source specification for both calculations. The comparison is an internal test of a perturbative approximation.

## Local field and mean are distinct

In the outer band, the worst cycle RMS errors for the first measurement interval were between 2.29% and 2.59% for all four detuned cases. In the last interval the N = 400 errors were 56.50% and 41.09% in order of increasing initial amplitude. The N = 600 errors were 52.38% and 11.06%. The matching tuned errors were .298% and .330%. The inner-band late errors ranged from 4.08% to 19.14% with detuning and stayed below .45% at exact tuning. This is a late failure of a gradient prediction. It is distinct from predicting the spatial mean. Uniform shifts cancel from a centered gradient, so nonlinear feedback during the intervening evolution matters.

## Replay

Run `shasum -a 256 -c protocol.sha256`, `shasum -a 256 -c forecast.sha256` and `python3 run.py`. The analysis recomputes the forecasts from both moment files and compares the saved forecasts byte for byte. The optional `python3 prefix.py` uses the R82/shell binaries.

For fresh CUDA execution on cloudml GPU 2, run `sh launch.sh 400 predict` and `sh launch.sh 600 predict`, then `python3 forecast.py`. Store these forecasts before launching `sh launch.sh 400 test` and `sh launch.sh 600 test`. Each moment line records launch offset in ppm, tick, U, c, average(v b), average(v³), average(σ b). Nonlinear binary files store the three gains .999, 1, 1.001, 3,072 eight-tick averages, three rays and 122 positions as little-endian doubles. Logs record means every 32 ticks.
