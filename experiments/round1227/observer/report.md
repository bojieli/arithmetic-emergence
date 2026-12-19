# The detector can recover the pulse offset without an assigned trajectory

A local phase tracker recovered both weak [R1221 clock offsets](../../round1221/memory/report.md) within .00233 time units and the predicted displacement within .141 spatial units. It passed the 500 ppm timing test against the analytic incident scalar along its own path. Against a rest-normalized integral of the measured scalar it failed on the negative quintic pulse. A second, shorter-delay detector passed both versions on every tested window. Both detectors fail at full clock amplitude.

## What is supplied

The [frozen test](protocol.md) uses the same freely evolving width-12 mixed launch as R1221. The incoming neutral field is ρ=1+bF(ct−x−96), c=√.95, with a quintic rise and fall of spatial length 32 each. Compare b=−.2 and +.25 with sine-squared pulses chosen to give equal ∫(ρ²−1)du, u=t−x/c. Both signs and shapes were specified before testing. Use h=.25 and .125, dt=h/4, amplitude A/16 with A=.009208151015845567. Test A as a stress case at h=.25.

The observer knows the wave speed, label basis, interpolation spacing and quarter-unit sampling times. Subtract the five-label mean at each input site, then project the local deviations onto the two complex harmonics. The mean is separately available as the scalar readout. Both phases use the same detector location and an eight-point interpolation. Convert each unwrapped phase into age by inverting its undisturbed stationary calibration. Neither the prescribed incoming field nor a global position, force, target speed or clock rate enters steering.

* **Phase tracker.** Keep [R1216](../../round1216/field/report.md) unchanged. Estimate each local Bk/ω, B=.95, from phase slopes between x±.5 and temporal samples ±.25 about the same event. Average the two. Receive the result four units after the latest reading. Smooth with time constant 6, add 10.25 times the last derivative of the smoothed estimate, and cap speed at ±.5. The lag control omits the derivative. Another control stays fixed.
* **Short tracker.** Measure field velocity as well as displacement. Estimate k across ±h and ω=−Im(qₜ/q) directly for each complex projection q. Use four-site interpolation for steering. Extrapolate the two-unit delayed mean velocity estimate to the midpoint of the upcoming step from its preceding one-unit change. Keep the same cap without filtering. This is a stronger apparatus than the phase-only tracker.

The [solver generator](launch.py) removes R1221's trajectory integrator. The [sensors](sensors.inc) record the delayed inputs at acquisition and update the path only after the stated delays. Recorded estimates replay every trajectory to within 10⁻¹⁰. At assumed signal speed c, the minimum distance available for sending the steering inputs after accounting for motion and interpolation radii is 1.32 for the primary and .74 for the short tracker. A four-unit reporting delay also suffices for clock readout. No steering command reached the cap. The geometric margin assumes locally buffered data and synchronized channels. It does not establish a new front-speed theorem.

## Measurements

For a trajectory x, sum the trapezoidal average of the scalar times √(Δt²−Δx²/B) over quarter-unit steps. The analytic test uses the incident wave evaluated at the measured path. The measured test uses local mean X, matching the resulting integral to the integrated mean of the resting simulation to recover equivalent rest time. This step accounts for the fact that a stationary nonlinear clock already measures an evolving background. A third diagnostic uses the unnormalized moving mean. Each compares the indicated changes and their pair gap on the same endpoints, determined by analytic duration ≥32. The complete table (`scores.csv`) includes the whole record 0–256 and the post-pulse segment 200–256.

The theoretical offset after passage is D=32[b+b² mean(F²)]/c, giving −6.05176 or +9.01173 for the two normalized shapes. The predicted displacement is cD. The table gives offsets at t=240 relative to laboratory time, signed displacement error there and the maximum absolute individual or pair rate discrepancy in ppm over the entire record at h=.125.

| Weak clock | Tracker | First | Second | Position error | Analytic | Measured |
|---|---|---:|---:|---:|---:|---:|
| Negative quintic | Phase | −6.05279 | −6.05320 | +.1264 | 494.4 | 516.7 |
| Negative sine | Phase | −6.05279 | −6.05315 | +.1160 | 392.3 | 412.8 |
| Positive quintic | Phase | +9.01399 | +9.01406 | +.1388 | 217.7 | 200.4 |
| Positive sine | Phase | +9.01394 | +9.01400 | +.1245 | 186.2 | 151.1 |
| Negative quintic | Short | −6.05276 | −6.05317 | +.0236 | 37.9 | 43.8 |
| Negative sine | Short | −6.05276 | −6.05312 | +.0206 | 37.8 | 40.0 |
| Positive quintic | Short | +9.01403 | +9.01409 | +.0219 | 54.2 | 29.8 |
| Positive sine | Short | +9.01397 | +9.01403 | +.0188 | 54.9 | 30.4 |

At h=.25 the maximum analytic discrepancy was 495.73 ppm for the primary and 67.77 for the short tracker. For the negative quintic the normalized measured test failed on 104 coarse and 107 fine intervals for the primary. Across weak cases the measured test on the short tracker stayed below 44 ppm. The unnormalized moving mean reached 260 ppm there. The two trackers maintained more than .633 of current nonneutral energy within radius 24 and more than .421 of launch signal amplitude, with positive phase increments below .207 radians. They both passed all post-pulse tests against the analytic and normalized measured predictions.

## Endpoint recovery and path accuracy differ

A [post-test diagnostic](geometry.py) used the [R1219 analytic transformation](../../round1219/wave/report.md). Set Λ(u)=∫(ρ²−1)du from ahead of the pulse, T=t+Λ/2 and X=x/c−Λ/2. In these units the analytic path increment is √(dT²−dX²). Once the pulse has passed T=t+D for any detector that remains behind it. The time lost by moving in X coordinates accumulates throughout the pulse even when the final X is small.

For the negative quintic at h=.125, the primary loses .02073 time units by t=240 relative to T. The peak interval contribution is 515.55 ppm. The short detector reduces these to .00033 and 7.84 ppm. The transformed polygon versus trapezoid comparison (`geometry.log`) changes rates by less than 3.3 ppm in this case. The uncompensated detector obtains an excellent endpoint offset while missing the whole-record analytic timing by 3,639 ppm. The fixed detector misses the endpoint target for both pulse signs. At full amplitude even the short tracker has offset errors up to .6654 and normalized measured errors up to 773 ppm. These tests remove a supplied detector trajectory for weak pulses. They retain a preexisting time coordinate, a calibrated stationary reference and a one-directional pulse geometry.

Run sh replay.sh here to verify [hashes](freeze.sha256) and reproduce both logs from saved records. Run sh replay.sh full for fresh integration with the R408 Python environment and a C++17 compiler. Saved-record replay passed locally.
