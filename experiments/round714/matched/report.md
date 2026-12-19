# R714 • Direct growth after matching the timestep

**The two bound amplitudes grow at rates that exchange order near nominal ω=.413314 at dt=.05.** This is a direct time-domain amplitude measurement, independent of the emitted current. The initially continuum-time carrier in [R707](../../round707/bracket/report.md) produced large spurious slopes. Matching that carrier to the actual timestep made a change of just 12–27 parts per million over 200k measurable.

|Nominal ω|Predicted γ₁|Measured γ₁|Predicted γ₂|Measured γ₂|
|---|---:|---:|---:|---:|
|.413285|132.734|132.705|125.952|125.812|
|.41335446|104.951|104.678|112.793|112.640|
|.41350446|60.865|60.416|88.936|88.783|

Rates are in 10⁻¹² inverse time units. The largest absolute relative error is .74%. The direct b–c log-ratio interpolation (`compare.txt`) gives .413314253 versus .413314257 from the discrete pole calculation. The agreement of the last digits is fortuitous. Varying the window from 160k to 320k gives .41331316–.41331510. At 120k this shifts to .41332688. A linear complex envelope fit to the full 400k interval gives .41331498, with all six rates within .172% of prediction. Higher-order envelope fits in short windows are ill-conditioned. The flux ratios (`verify.txt`) independently agree within .010% with the projected-action forecasts. They use a different denominator and their crossing should occur about .0000047 higher.

## How it was measured

The three R707 tangents remain byte-identical, including their zero outgoing-wave initialization. On the integer radial grid solve the N4 periodic carrier at the starting action with the leapfrog frequency 2 sin(jωdt/2)/dt replacing jω. Impose regularity of rX at the origin. Initialize velocities with sin(jωdt)/dt. The interior balance residuals (`prepare.txt`) are below 5×10⁻¹⁴ with the phase fixing and approximate outer boundary. Continue the mean as 1/r and apply the same radial taper as R707. This is still an approximate carrier owing to omitted harmonics, outgoing radiation and the taper. Matching changes the background and its first time derivative simultaneously. This test does not identify which of those changes contributes most.

Evolve the same unforced 125-field radial model and its tangent to 500k on h=1, dt=.05. Independently identify the three frequencies maximizing the Hann-weighted central amplitude along each weak orientation. In the two intervals 100–300k and 300–500k fit the three complex tones together. For each of modes 1 and 2 take the norm of its radial projection at its own frequency, sampled every five sites from radius 3 to 238. Divide the change in log norm by 200k. The third line matters because a little leakage can overwhelm these tiny slopes. Raw two- and three-line estimates (`drift.txt`) and envelope checks (`fit.txt`) document that sensitivity.

For example, at .41350446 the unmatched launch gave slopes 426.224 and 948.019 in these same units. Both discrepancies fall by over two orders of magnitude with the change of carrier. That passes the [registered factor-two criterion](protocol.md). The small amplification and limited duration leave open the long-time nonlinear evolution. Other radial modes and nonspherical perturbations could grow faster.

Use `bash replay.sh` to rescore the compact stored projections. PREPARE=1 rebuilds the inputs from R707. The original GPU run used `bash dispatch.sh cloudml4 5` once. REMOTE=1 repeats the remote raw-trace reduction if the traces still exist.
