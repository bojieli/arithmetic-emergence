# Local steering and two focused oscillations in a single 25-component field

The short-delay detector from [R1227](../../round1227/observer/report.md) passed all timing, offset, amplitude, position and 50% localization gates on both signs of the pulse at both resolutions. The worst timing error was **48.64 ppm** using the analytic scalar along the measured path or **21.54 ppm** using the rest-normalized measured scalar. The slower detector that uses phase alone missed the 500 ppm criterion on the negative pulse. Both detectors kept over 81% of the **current** nonneutral energy inside radius 24. The negative pulse dipped below 80% relative to the initial nonneutral energy.

## Frozen transfer

The [protocol](protocol.md) and [hashes](freeze.sha256) fix the focused launch and trackers. Use the [R1229 evolution](../../round1229/focus/focus.cpp) unchanged. The two projectors in [graph.h](../../round1229/focus/graph.h) are the mass .415627 mode and the twisted mass .359436 mode. Each starts with amplitude scale A/16 including the original width normalization, W²=.95×256/m and inward phase −x²/(2W²). Uniform background pulses reach .8 or 1.25 with the quintic rise and fall from R1221. The movement and oscillations belong to the same 25-label realization. Each mesh has one stationary mixed reference.

Change the sampler by subtracting the local mean of all 25 fields and projecting onto those two known mode shapes. Both clock readings use eight-site interpolation at one shared detector location. The [R1227 steering rule](../../round1227/observer/sensors.inc) receives only local projected fields. The primary detector measures phase gradients over ±.5 and phase turns over ±.25 time, averaging Bk/ω across the two signals and compensating four units of delay and six units of smoothing. The short detector uses local field velocity to determine frequency, spatial slopes across ±h, four-site steering interpolation, and a two-unit delay with one-unit backward slope extrapolation. No gains, delays or velocity laws were adjusted. The predicted R1229 path, analytic pulse and energy diagnostics were computed in parallel solely for validation. The local trajectories can each be replayed using only their recorded estimates, with maximum position discrepancy below 10⁻¹⁰.

Invert each stationary phase to infer elapsed age. For analytic timing use the incident scalar evaluated along each detector path. Integrate its endpoint mean times √(Δt²−Δx²/.95). For measured timing use the local mean field and invert the corresponding scalar integral in the unforced reference. Use the same eligible endpoints for both comparisons, analytic duration at least 32 at quarter-unit sampling on 0–256. The [scorer](score.py) retains the post-pulse comparison over 200–256, the raw mean without calibration, and both lag-only and stationary controls.

## Timing and offset

Table entries are peak absolute ppm over all eligible intervals. The measured column takes the largest of both individual and pair errors against the rest-normalized measured scalar. The last two columns are both readings minus laboratory time at t=240. The expected offsets are −6.051762 and +9.011732.

| h | Pulse | Tracker | First | Second | Pair | Measured | Offset 1 | Offset 2 |
|---:|---|---|---:|---:|---:|---:|---:|---:|
| .25 | − | Phase | 509.92 | 512.06 | 9.45 | 520.57 | −6.05240 | −6.05239 |
| .25 | + | Phase | 210.87 | 217.35 | 10.39 | 187.79 | 9.01268 | 9.01270 |
| .25 | − | Short | 21.06 | 26.19 | 9.75 | 21.21 | −6.05238 | −6.05238 |
| .25 | + | Short | 42.46 | 48.64 | 10.06 | 20.68 | 9.01275 | 9.01277 |
| .125 | − | Phase | 509.45 | 510.73 | 9.41 | 521.31 | −6.05239 | −6.05239 |
| .125 | + | Phase | 194.95 | 201.17 | 9.96 | 191.43 | 9.01278 | 9.01278 |
| .125 | − | Short | 11.62 | 20.93 | 9.70 | 21.53 | −6.05238 | −6.05237 |
| .125 | + | Short | 27.30 | 36.77 | 9.61 | 19.66 | 9.01284 | 9.01285 |

For the short detector, each resolution gave 398,881 eligible intervals on the negative pulse and 406,444 on the positive pulse, with zero violations. The phase-only version failed on 56/398,867 coarse and 55/398,868 fine negative intervals. Both phases drift together there. The [post-test transformed geometry calculation](checks.py) finds 523.61 ppm peak path loss relative to transformed coordinate time in the fine negative run, falling to 7.85 ppm on the short detector. The corresponding positive peaks are 191.33 and 3.07 ppm. Without lag compensation the worst analytic discrepancy exceeded 3,900 ppm. The fixed detector exceeded 20,000 ppm even while retaining a substantial signal.

## Position, survival and validation

At 240 the predicted displacements are −5.898528 and +8.783550. The short detector misses by at most .02388 and the phase detector by .184. The nonneutral energy centroid misses by less than .00186. The maximum short detector distance from the predicted R1229 path at any time is .051. No cap engages and the minimum steering margin at assumed communication speed √.95 exceeds .762 in spatial units. Both trackers preserve at least .840 of the initial projected signal amplitude across the measured phases and references. Phase steps are positive and below .129 radians.

At h=.125 the smallest short-detector fractions in radius 24 were .82274 and .81510 of current nonneutral energy. The fractions relative to launch were .78262 and .81500. The rest reference retained .82274 on both metrics through 256. The same 50% and 80% decisions hold on h=.25. See all gates (`scores.csv`). A decline relative to launch includes energy exchange with the neutral field and need not all represent outward radiation.

The [initial generator](launch.py) reused a density array for the neutral-subtracted aperture calculation. This also changed two unused total-aperture diagnostics in the simultaneous reference output. A [separate-array replay](validation.py) restored both diagnostic columns, confirmed unchanged local trajectories and readouts within 10⁻⁹ and produced the saved records. Every reference column matches [R1229](../../round1229/focus/protocol.md) within 5.4×10⁻¹². Its prescribed-path clock peaks at h=.125 are 26.53 and 31.98 ppm across the two signs. The validation output (`checks.log`) shows the trajectory and phase comparisons. This reuse checks the readout change. It does not independently validate the evolution algorithm.

Run sh replay.sh to check frozen inputs and reproduce the score and validation logs. Run sh replay.sh full for both sets of six evolutions. Saved-record replay passed locally. This result needs calibrated modal access, field velocity for the more accurate detector, measurement timing and a separate rest reference. The focused preparation was chosen for a finite observation duration. The experiment does not establish persistent matter or autonomy of the measurement process.
