# What remains in the receiver when the inputs are removed?

For five prepared launches with a=2 and b=0,…,4, the second counter harmonic R carries a readable imprint of 2b mod 5. A clock-only measurement works even after an intervention that deletes every other counter mode. It requires the sender phase convention and a shared axial reference. The surviving signal is intermittent and small. This finite experiment leaves autonomous recording with unknown phases and long-term storage open.

## Measurement

The R140/modal implementation evolves the neutral coefficient m and complex harmonics F and R directly. It uses undirected bond forces and a two-step recurrence. R140/imprint evolves all five real counter values with a different integrator representation. Both use d=8, q=1, γ=.001, L=120, pulse centers ±30 and receiver amplitude .15. We reproduce the stronger launch of amplitude 1.5 and 24 successive symmetric five-site averages of the receiver and its launch momentum. Smoothing extends receiver support by 1.2. The three initial supports remain disjoint. We run 501 frames every .1 through T=50.

Let P be the projection of R onto the known transverse clock template. For each radius r=1,2,4 choose the nearest axial site to the charge center. With integer w measured from the original axial origin and j the site offset from the window center, compute
\[
 I_r=.025\sum_{|j|<40r}\cos^{16}(\pi j/(80r)) |P_w|^2 e^{-2\pi i w/5}.
\]
Let E be the same sum without the complex exponential. Accept a window if E≥10⁻⁶ and |I|/E>10⁻¹². Report 3 round(arg(I²)/(2π/5)) modulo five when all windows agree for three consecutive frames. The projection and charge trajectory use R only. Neither the F reference samples nor the omission records enter this score. Origin-centered windows are a separate control. Code 5 means abstention.

## Outcomes

For b in order, the first completed readings are 28.3, 29.8, 30.0, 30.0 and 29.8. Every accepted individual moving window is correct. The earliest read for b=0 encloses .524 of total charge within ±4. The others enclose .494 to .497. Thus four fail the prior 50% enclosure condition. At T=50 all five read but each encloses only .281. Relative charge drift is below 5.3×10⁻¹⁵.

A only, B only for each b, the clock alone and γ=0 yield zero moving-window calls. Their maximum individual contrast is 2.13×10⁻¹³. Fixed origin radius 1 gives 98 spurious early calls per control with peak 1.145×10⁻¹². None survive radius agreement. Smooth preparation by itself does not guarantee that narrow windows eliminate leakage.

At fixed origin compare raw I to the joint part I_AB−I_A−I_B+I_empty, using the same windows for all runs before normalization. In every aperture at each accepted triple endpoint the joint part decodes identically. Across T=26…50 the largest additive background there is 14.2% of the raw magnitude. At b=2 halving both input amplitudes reduces peak simultaneous origin contrast over T=26…34 from 3.37×10⁻¹² to 8.40×10⁻¹³, consistent with a bilinear effect. Moving-window completion then waits until T=36.6.

Rotating only B by ±2π/5 moves the raw b=2 answer from 4 to 0 or 3. With these launches the absolute spatial phase contains both the product phase and the relative source phase. The F-referenced decoder cancels the rotation and returns 4 in both cases. A one-site error in the absolute axial origin would likewise shift the unreferenced answer. A clock-only claim must specify its reference.

## Two interventions after T=34

In normal evolution the first mode remains measurable in at least one window at late reads. Late success alone cannot identify what carries the answer. Two follow-up interventions replace both current and previous slices immediately after the T=34 observation and then resume the original equations.

1. Set m and F to zero, preserving R alone. The receiver can regenerate m, while F stays exactly zero. Over T=40…50, the counts of correct moving-window triple endpoints out of 101 are 87, 65, 24, 23 and 65. No wrong triples occur. Only b=0,1,4 remain readable at T=50. All eight controls stay quiet. The origin-only detector also recovers every case at least once.
2. Retain m and F but replace R by the separately evolved empty receiver. The first new three-frame moving-window successes occur at 34.5, 34.5, 35.4, 35.5 and 34.5. All remain readable at T=50. There are no wrong triples.

Thus R already carries information by T=34, and the other fields can also write that information into a fresh receiver. The interventions modify energy and initial conditions. We transfer the entire R field on the ring and make no inference that the signal resides in a compact particle. Counts of overlapping windows are descriptive samples of deterministic trajectories.

## Numerical checks and replay

All 13,299 common F-referenced aperture calls through T=34 match R140/imprint/power.json. The greatest contrast discrepancy is 1.54×10⁻¹⁴ and center discrepancy below 6.6×10⁻¹³. Increasing L from 120 to 180 for b=2 and the empty clock gives identical origin-window coefficients through T=50. The signed global charge centers differ by up to .00341, so the larger box matters for global trajectory precision. Neither control establishes a continuum limit or laboratory noise tolerance.

Run `sh replay.sh scores` to reproduce scores from compressed traces or `sh replay.sh` to regenerate all traces with Python 3 and C++17. Checksums are machine-specific. The source generator reads R140/modal and comparison reads R140/imprint/power.json. Job indices follow run.py. Each results.json band records individual count and wrong count, unanimous count and wrong count, triple count and wrong count, first and last completed frame with label, and peak simultaneous contrast. Time bands split at 26 and after 34. In out.log offsets 10 and 25 indicate moving and origin windows. First post-intervention completion and wrong counts start at frame 343. Counters cover frames 400…500.
