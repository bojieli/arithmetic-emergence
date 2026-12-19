# Sensitivity to initial amplitude

In the 800³ neutral sector with each of the two tuned laws, we changed the initial amplitude by ±0.1% or ±1%, holding all coefficients fixed. We retained the same spatial profile and constant source ramp. At ticks 281–320, radii 8–24 on three rays, the tuned runs gave about .10% RMS fractional field error and .26% gradient error. A .1% amplitude change produced 4.61–4.86% field error and 1.92–2.23% gradient error. A 1% change produced 38.2–57.9% field and 15.5–27.1% gradient error. The later interval gave different deviations. There is no basis for extrapolating the apparent range indefinitely.

The maximum deviation of the undriven orbit from exact eight-tick repetition through 320 ticks was about .16% of peak for the .1% offsets. A small change in the background can substantially alter the field produced by the drive.

Run python3 run.py with 0.bin, 1.bin and the corresponding logs. Each file uses amplitude multipliers .99,.999,1,1.001,1.01 in that order. The remaining dimensions are two drive signs, 480 ticks, three rays and 401 positions per ray. The spatial mean is recorded at 40-tick intervals.
