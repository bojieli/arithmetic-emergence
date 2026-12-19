# R989 · One drive can cancel a chosen clock statistic

The frozen five-pulse design (`forecast.txt`) reduced the corrected odd mean across W, M and P to **5.42 microtime RMS**, versus 3079 raw and 4287 on the adversarial drive. Both relative criteria passed. Moving the same waveform 150 units later raised corrected odd RMS to 2202. For the original cancellation waveform, each polarity separately still missed the absolute tolerance for M and P.

## Construction

The [protocol](protocol.md) fixes five disjoint slots. Quintic edges have width 80, rising midpoints 220, 535, 850, 1165, 1480 and falling midpoints 120 units later. Peak field is .0031655. Equal slot areas make zero total weight equivalent to zero integrated center field. The R987 discrete adjoint gives three corrected sensitivities for each slot, using the same target interval 2096–2176. Append the sum constraint, take the null vector and normalize its largest absolute entry to one. The four nonzero singular values of the row-centered and sum-augmented system were 3770, 2236, 418 and 163 in the design's units.

- Cancellation weights were [1, −.59219785, −.45013177, .22962188, −.18729226].
- The delayed case uses the same weights.
- Maximum separation weights were [0, −1, 1, −1, 1]. The objective is the largest predicted pairwise corrected odd gap, with each weight in [−1,1]. A maximum of this convex function on the constrained box occurs at a vertex. Every vertex has four saturated entries and a fifth zero, so enumerating the 30 permutations suffices. This optimality concerns the linear response within the specified slots at fixed peak. The two designs do not match incident energy.

## Independent nonlinear evolution

Use R982's compact spherical shell initial data, h=1, dt=.04, matched isolated clocks, unchanged R941 accumulator, and both polarities. The design used the first variation at dt=.0625. Measurements below are means from launch relative to isolation in millionths of a simulation time unit. Odd denotes half the difference of reversed launches and even their average.

| Wave | Clock | Predicted corrected odd | Measured corrected odd | Measured raw odd | Corrected even |
|---|---|---:|---:|---:|---:|
| Cancellation | W | 0 | 1.49 | 1007 | 43 |
| | M | 0 | 8.34 | −3169 | 231 |
| | P | 0 | −4.05 | −4169 | 234 |
| Delayed | W | −.12 | −1.82 | 1736 | 42 |
| | M | −1685 | −1686 | −7315 | 184 |
| | P | −3430 | −3421 | −8406 | 285 |
| Maximum gap | W | 108 | 108 | −1017 | 69 |
| | M | 2647 | 2656 | 10796 | 601 |
| | P | 6822 | 6934 | 7317 | 1178 |

The cancellation RMS is .126% of the maximum-gap RMS and .176% of raw. The measured maximum gap was 6826 versus forecast 6714. Even in the cancellation case, the maximum absolute corrected odd readings *within* the window were 34 W, 252 M, 768 P. The corresponding slopes were +.477, +2.668 and −.394 ppm. The single-polarity corrected means W +44.66/+41.69, M +238.87/+222.18 and P +230.43/+238.53 pass the 100-microtime threshold for W only. Averaging across a window and subtracting a second launch are material parts of the apparent cancellation.

## Checks

- Direct fivefold isolated calibration gives cancellation RMS 7.16 and delayed RMS 2204 with the same qualitative failures. Results (`results.txt`)
- The largest forecast error is the P maximum-gap case. Repeating at the design step gives corrected odd 6816.93 versus the prediction 6822.40. At dt=.04 full minus twice half amplitude is −4.26, or −5.34 with denser calibration. Thus discretization of the long orbit matters more here than the measured higher-order signal. Neither step gives a continuum error bound.
- The maximum-gap empty-shell peak discrepancy is 3.11×10⁻⁷, and integrated free center field 2.48×10⁻¹⁰. Controls (`audit.txt`)

Run `sh round989/adversarial/replay.sh` from project root. The freeze (`freeze.sha256`) covers the design and launch, before inspecting measured ages. To regenerate trajectories use bash on run.sh and control.sh. These read R982 isolated and R987 adjoint data, using CPU only. The result concerns the specified launch, spatial symmetry and calibrated detector.
