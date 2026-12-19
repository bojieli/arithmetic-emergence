# A local detector can read both coexisting phases without the energy centroid

Both [frozen detectors](protocol.md) passed the two force profiles of [R1211](../../round1211/together/report.md). The phase tracker steers with delayed readings from the same two waves that it times. It needs no external potential, mass, imposed target speed or full spatial profile. A single detector here has a local spatial stencil, synchronized observations of all five labels and a clock for scheduling. A nearest-gridpoint readout alone was insufficient.

## How it works

Use the [independent RK4 evolution](../../round1212/independent/report.md) of the width-12 mixed field with both modes launched at rest, equal positive amplitudes, B=.95 and Ωh=.8. Box length 1280, dt=.03125, h=.25 or .125. Both drives act up to time 128. The observer samples at quarter-unit intervals. All path updates start at the origin at rest.

* **Local potential.** Predict a detector path from H=√(a+Bp²), with x′=Bp/H and p′=−∂ₓa/(2H). Apply the known multiplier a and its derivative locally. This imposes an effective point-mass law on the detector. The wave readings test how well that predicted path works for the actual fields. A second path reduces the momentum response by 10%.
* **Local phase.** For each complex mode q count phase turns using the convention q ∝ exp(i(kx−ωt)). At event t use the stored detector position at t−.25. Measure k from the phase difference between positions ±.5 about that point at t−.25. Estimate ω from t−.5 and t at that one position. Average Bk/ω for both modes. This uses the group velocity approximation for a locally monochromatic wave with quadratic dispersion. No mass is needed.
* Receive this estimate four time units later. Clip to ±.5 and exponentially smooth with time constant 6. Set the next velocity to the smoothed value plus 10.25 times its backward difference derivative to compensate for the delay, with the same cap. Compare a controller omitting the derivative and a detector that remains fixed.

The numerical detector reads each internal mode by projecting five labels at the chosen location with eight-site spatial interpolation. Inputs to steering lie within .5+4h of the stored position. At communication speed √B the smallest steering distance margin, 4√B−|x(t+4)−x(t−.25)|−.5−4h, exceeded 1.42. No clipping occurred. Delivering the phase readout four units later is also sufficient, since 4√B−4×.5−4h is positive. The implementation [records](local.inc) the samples when generated and uses them only after the specified delay for steering. It assumes local buffering and synchronized channels. The [independent path replay](check.py) reproduces the trajectory to within 10⁻¹⁰ from delayed phase velocities alone. This geometric check assumes communication at √B. It does not prove a lattice front speed.

## Results

Calibrate each phase against its mixed stationary record by monotone cubic inversion. Compare indicated durations with the polygonal path increment summed from √(Δt²−Δx²/B). The following peak absolute errors in ppm include every interval with at least 32 path units from 128 through 360 at h=.125. Energy fraction within radius 24 is only an evaluation statistic. Global quantities do not enter the controller.

| Drive | Tracker | Speed / √B | First | Second | Pair | Min. energy fraction |
|---|---|---:|---:|---:|---:|---:|
| Linear | Potential | .23573 | 200.82 | 174.13 | 102.44 | .578 |
| Linear | Phase | .23349 | 199.15 | 170.77 | 102.33 | .577 |
| Linear | Phase without derivative | .22126 | 207.54 | 155.14 | 155.15 | .562 |
| Linear | Fixed | 0 | 17979 | 15637 | 4250 | .060 |
| Squared | Potential | .23392 | 136.15 | 141.86 | 70.83 | .597 |
| Squared | Phase | .23134 | 147.54 | 153.35 | 68.58 | .597 |
| Squared | Phase without derivative | .21988 | 111.30 | 100.84 | 108.27 | .581 |
| Squared | Fixed | 0 | 17899 | 15300 | 4333 | .056 |

Both primary trackers pass all 17,955 intervals through 208 and all 318,003 through 360 for both drives at each resolution. The coarser h=.25 phase tracker reached at worst 200.55 ppm. Even the 10% weaker momentum response passed both drives. The fixed detector failed every eligible interval. The nonuniqueness of successful tracks matters. The test establishes a range of usable sampling paths and provides no unique operational definition of an object's position. All gates and controls (`scores.csv`).

## Can the detector read a single site?

A [secondary check](compact.md) kept the steering stencil unchanged while reducing the number of clock readout sites. Two nearest sites with linear interpolation passed all windows through 360 for both forces and spacings, with worst individual error 201 ppm. At a single nearest grid point the individual maxima reached 2044 ppm at h=.25 and 1082 ppm at h=.125 for the linear pulse. The pair gap was still below 106 ppm. In the squared case the individual maxima reached 1892 and 1015 ppm. All counts (`check.log`). These comparisons use the intended smooth detector path to score the discretely sampled fields. Jumps in the nearest-site readout limit that approximation. The result supports a spatially local apparatus with interpolation, not a single isolated counter.

## Replay

Run sh replay.sh with the project R408 environment for the saved records, or sh replay.sh full to rebuild the six primary integrations and six reduced-stencil repeats using C++17. The [hashes](freeze.sha256) cover the primary design, detector and launcher before inspection. The [solver generator](launch.py) retains total energy for independent scoring and removes centroid-based sampling. The primary and reduced-stencil analyses replayed from saved records.
