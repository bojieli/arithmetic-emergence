# R982 · Slower spherical drive and age memory

**Stretching the pulses does not reliably suppress clock memory.** At fixed onset the corrected even RMS in microtime divided by stretch is 142, 235 and 147. Corrected odd RMS rises from 125 to 715 to 5145. Delaying the two shorter drives to the same clearance time changes the signs and amplitudes substantially. At matched clearance the even RMS divided by stretch becomes 93, 242 and 147. These data do not show a monotone trend toward the point-clock limit.

## Fixed onset

The [protocol](protocol.md) retains the R981 nonlinear shell. Stretch the waveform about 155 by s at unchanged peak ±.0031655. Its primitive scales by s and its signed area remains zero. The regular incoming shell and its velocity are supplied at launch, then the full coupled 65-orbit field evolves freely. All reported ages use the interval 285–365 beyond clearance at 155+552s, before the final eight samples. Tables show the mean in microtime relative to same-grid isolated trajectories. Odd and even denote the half difference and half sum of opposite polarities. Use R941 fixed coefficients throughout. No clock resynchronization follows launch.

| Stretch | Clock | Raw odd | Corrected odd | Raw even | Corrected even |
|---|---|---:|---:|---:|---:|
| 1 | W | −145 | −92 | 3.89 | 19.38 |
| 1 | M | −226 | 1 | 241.95 | 116.00 |
| 1 | P | −1499 | 196 | 200.54 | 216.66 |
| 2 | W | −2567 | −527 | 84.89 | 60.78 |
| 2 | M | 1576 | 1077 | 1163.38 | 361.48 |
| 2 | P | 5293 | 308 | 1185.90 | 726.75 |
| 3 | W | −3785 | −195 | 315.02 | 170.42 |
| 3 | M | 7388 | 2321 | 821.12 | 262.22 |
| 3 | P | 6225 | 8601 | 1082.08 | 694.42 |

Primary mesh h=.5 dt=.04. Moving to h=1 changes corrected even means by at most .066 and odd means by 2.93. The maximum empty-shell field mismatch is 1.06×10⁻⁷ at primary resolution and the integrated field is below 1.8×10⁻¹¹ in magnitude. Full scores (`measured.txt`), RMS (`summary.txt`).

Monopole tangent (`perturb.txt`) at h=1 dt=.0625 uses R976 with its analytic incident projection evaluated in stretched variables. Only ℓ=0 enters. The corrected even means at s=3 are 170.70, 261.92 and 690.28. R984's angular comparison (`../../round984/stretch/angular.log`) uses the identical grid through ℓ=6. The additional angular signal for M and P declines to 56 and 50 at s=3, while W gains 423. The spherical contribution itself varies strongly.

## Matched clearance and calibration

A follow-up delays the shorter pulses to onsets 1259 and 707. All cases use h=1 dt=.04, clearance 1811, window 2096–2176, and identical isolated histories. The larger initial shell radius is generated directly. The delayed empty shell has integrated field below 4.3×10⁻¹⁰. A pure time shift of the isolated state by the signed free primitive tests phase and quadrature errors with no internal response.

| Stretch | Clock | Raw odd | Corrected odd | Raw even | Corrected even |
|---|---|---:|---:|---:|---:|
| 1 | W | −78 | −58 | 1.96 | 19.13 |
| 1 | M | 3478 | 652 | 215.20 | 104.33 |
| 1 | P | 2784 | 2340 | 166.04 | 122.23 |
| 2 | W | −2356 | −435 | 81.94 | 59.57 |
| 2 | M | −9641 | −2178 | 1141.90 | 353.68 |
| 2 | P | −7636 | −8676 | 1163.25 | 758.05 |
| 3 | W | −3785 | −195 | 315.03 | 170.43 |
| 3 | M | 7390 | 2321 | 821.14 | 262.21 |
| 3 | P | 6227 | 8604 | 1082.10 | 694.48 |

The deployed calibration interpolates 16 isolated observations spaced one simulation unit apart. In P the full minus four times half-strength even signal is −3.38, −12.40 and −33.89. Pure playback using a degree-15 isolated spline yields −3.27, −12.63 and −33.56. Sampling the actual isolated dynamics five times as often for the phase and feature tables, with the same exposed observations and unit clock, reduces the three discrepancies to +.025, +.064 and −.065. Corrected even means then become 118.56, 745.39 and 672.52. The odd P means are +2339.66, −8675.24 and +8605.01, with full minus twice half residuals −.42, +.85, −2.65. Pure playback with that dense table leaves at most .0002 microtime rounded error. The late odd signal is primarily linear in drive strength. The apparent higher-order even response is particularly sensitive to calibration density. Half-strength and symmetric stencil tests (`matched.txt`), interpolated tables (`dense.txt`), direct high-rate calibration (`direct.txt`).

For s=3 the P correction changes odd age from +6227 to +8604. The contributions integrated with the actual common denominator and age inverse are −5635 neutral variation, −216 k2 norm, +1892 k1 norm, +8105 circularity and −1769 concentration. At clearance the correction was −4316. Subsequent accumulation contributes +6692 to the late mean. This is an additive accounting of the deployed readout, with no independent causal interpretation for individual correlated features. Decomposition (`decompose.txt`).

The drive duration changes the stage of the evolving receiver at successive edges. Matched clearance controls final age alone. Both protocols use isolated calibrations over the entire relevant age range and imposed pulse histories. No extrapolation to arbitrarily slow forcing or permanent residual is supported.

Run `sh round982/stretch/replay.sh` from project root. To rebuild local traces run bash on run.sh, delay.sh, tangent.sh and direct.sh in this folder. This uses the R858 nonlinear binary, R981 baseline and R976 radial code. The lowercase l, m, p labels denote W, M, P.
