# R1213 | Accelerating later, and reversing direction

**Both coexisting clocks passed the original 500 ppm test after waiting 32 or 64 units before applying the pulse.** Delaying the drive reduced speed and late energy retention. The largest held-out error was 186.36 ppm for the first clock. For these even initial data, reversing the drive mirrors the path and leaves the readings unchanged to numerical precision.

## Fixed experiment

Use the [R1211](../../round1211/together/report.md) full-amplitude mixed k1+k2 Gaussian with W=12, both carrier signs positive, periodic length 768, B=.95 and Ωh=.8. Continue freely at rest from t=0 to delay D. Apply the identical 128-unit force pulse then inspect the same 80 units of free travel. The potential multiplier is 1−g or (1−g/2)², where g=σ (x/128) exp(−x²/(2·96²)) sin²(π(t−D)/128) inside the pulse with the same outer taper as R1211. Use σ=±1. No adjustment of launch, driver, path, phase or clock calibration. The source difference (`launch.diff`) changes pulse timing and record length only. [Frozen protocol](protocol.md).

Sample both phases at the one energy centroid. Invert each against the phase of the same two-mode unforced reference beginning at t=0, with no phase reset. Compare every integer-quarter endpoint pair from 128+D to 208+D separated by ≥32 polygonal proper time units. Report signed ppm at the maximum absolute discrepancies for each clock and their difference. Speed is fitted post-release in units of √B. E24 is the minimum fraction of contemporaneous total energy within radius 24 after release. Values below are h=1/8, dt=h/4, σ=+1. The zero-delay rows reproduce the previous experiment.

| Drive | Delay | Speed | First | Second | Difference | Min E24 |
|---|---:|---:|---:|---:|---:|---:|
| Linear | 0 | .22630 | −172.86 | −143.69 | −102.72 | .7463 |
| Linear | 32 | .22292 | +139.25 | +72.07 | +91.56 | .6928 |
| Linear | 64 | .21913 | +186.36 | +163.48 | +112.52 | .6448 |
| Squared | 0 | .22458 | +76.11 | −41.69 | −50.92 | .7623 |
| Squared | 32 | .22122 | +70.98 | +48.72 | +33.08 | .7118 |
| Squared | 64 | .21744 | +124.63 | +108.09 | +55.59 | .6663 |

With delay 64 and linear drive the first clock read 78.06277 and the second 78.06540 over an interval of measured proper duration 78.05560. The largest first-clock error occurred on 206–239. Waiting changes the signs and locations of the worst discrepancies. The prediction for delay 32 with the squared pulse passed. The signs of nearly tied positive and negative maxima can switch under refinement, as for its pair gap of −32.66 ppm on h=1/4 versus +33.08 on h=1/8.

## Checks

All 24 combinations of two drives, three delays, both directions and both meshes passed on all 17,955 overlapping intervals each. All speeds exceeded .14c in magnitude. Maximum instantaneous speed stayed below .240c. Relative amplitudes exceeded .521 and phase increments stayed between .092 and .174 radians. Replacing monotone phase inversion with a cubic spline changed interval residuals by under .77 ppm. Measured work agreed with total energy change within 2.8×10⁻⁸ of initial energy. Comparing against plain lab elapsed time missed by over 24,379 ppm of predicted proper duration on every interval. Scores (`scores.csv`).

Spatial reflection maps a positive drive into a negative one for both profiles. The measured paths satisfied this relation within 4.5×10⁻¹³ in position, and maximum interval discrepancies changed by less than 1.5×10⁻⁸ ppm. Reversal checks computational symmetry. It supplies no new evidence from a different shape. The positive zero-delay records matched the R1211 arrays within 2.3×10⁻¹³ absolute. Verification (`results.log`).

The integrator uses a symmetric fourth-order composition with one negative substep. It samples a small positive drive slightly beyond the start time during the step ending exactly at onset. All samples strictly before onset were identical to free propagation. At onset a displacement below 2×10⁻¹¹ changes one grid cell’s membership in the hard E24 aperture, hence a difference up to .000721 in the recorded energy fraction. A strict onset check (`check.log`) suppressing that substage force before launch restored exact pre-drive agreement at delay 64 and changed post-drive linear rates by under .000001 ppm on both grids.

The signals occupy one field and use a global energy centroid. The experiment assumes synchronized access to that centroid, a common speed scale, a prescribed external modulation, and stationary calibration. Passing after these delays does not guarantee persistent localization or observer independence. The lower E24 at later releases is relevant to longer extrapolations.

Run `bash replay.sh` to rescore and `bash replay.sh full` to regenerate the CPU runs. Use `bash check.sh` for the secondary onset sensitivity calculation.
