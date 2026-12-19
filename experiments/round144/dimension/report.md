# A clock can retain its phase while spreading beyond its receiver

The [R141 clock](../../round141/local/report.md) is focused along one spatial direction. Its other two spatial directions are periodic with a period of five sites. Repeating the initial field independently in each tile would reproduce the readout everywhere by translation symmetry. The receiver would have no evidence that the clock fits inside a finite three-dimensional neighborhood.

We gave the clock finite width along both transverse axes. **The moving clock and its rest reference showed similar phase shifts, yet in every test a transverse square of half-width four contained less than half the projected intensity at time 30.** This is a free-field test. It isolates the effect of transverse diffraction on the clock. The two operand waves and nonlinear decoding are outside its scope.

## Which width matters?

At d=8 one site and one tick each measure .025. A measurement at time 30 involves 1,200 ticks.

* **Exact reproduction of free fields.** The furthest link spans five sites per tick. Matching the tiled initial data out to transverse radius 150 from each measured site is sufficient for exact agreement. A single initial perturbation 6,000 sites away reaches that site via a unique fastest path with nonzero coefficient. Thus radius 150 is necessary for an exact guarantee against arbitrary exterior perturbations. The centered 5×5 tile adds .05 to the required half-width.
* **Exact reproduction of general interacting fields.** [R129](../../round129/active/report.md) has an outer five-link filter, a fourth link in the interaction and another five-link filter. Its sharp generic radius is 14 sites per tick, giving a sufficient half-width of 420.05. This statement concerns arbitrary fields and the complete state. Charged projections and special launches can cancel some paths. The bound says little about what reaches a specified detection threshold.
* **Free wave packets.** The maximum group speed is 1.0980831 at this resolution, corresponding to 32.9425 units of travel. We proved this for all linear bands and checked the polynomial inequality using exact rational arithmetic. It limits ray velocities. A monochromatic mode at the limit is spatially extended, and the discrete field has tails outside this distance.

At fixed physical time these widths stay finite as the spacing shrinks. Exact simulation by direct Cartesian arrays remains expensive. An axial period of 120, transverse half-width 420.05 and five counter states would require roughly 27 trillion real entries, about 217 TB at eight bytes each, for just one array. The state count grows cubically with inverse spacing. The tick count adds a fourth power to work. This estimate describes a direct implementation. Local propagation does not require that much independent information when the launch repeats.

## A finite three-dimensional preparation

We kept the R141 axial chirp, smoothing, moving wave number .10, and separate stationary calibration. The launch and its canonical momentum were multiplied by exp[−(X²+Y²)/(2σ²)] with no additional transverse phase. Cutting this profile off beyond a square of half-width 174.05 gives exactly the same free fields at every tested tile through time 30. The cut can be sharp since even the fastest stencil cannot propagate from beyond it to a measured site. The axial direction retains the original period of 120.

At the predicted moving position, compare the complex second-harmonic clock amplitude to the tiled amplitude at the same position. The phase change is in radians. The last column gives **upper bounds**, evaluated numerically, for the fraction of projected clock intensity collected by a transverse square of half-width four, allowing all axial positions.

| σ | Relative intensity at center | Phase change | Change after subtracting rest phase shift | Enclosed fraction at most, rounded up |
|---:|---:|---:|---:|---:|
| 6 | .2607 | −1.10909 | .01369 | .430 |
| 12 | .8248 | −.41477 | .01342 | .147 |
| 24 | .9825 | −.10914 | .00363 | .052 |
| 48 | .9980 | −.02745 | .00091 | .034 |
| 96 | .9997 | −.00687 | .00023 | .030 |

Only σ=96 among these launches reproduced the central complex amplitude within 1%. Width 24 already reproduces the central intensity to within 2%, while at most 5.2% of projected intensity fits inside the stated transverse aperture. The stationary tests also fail half enclosure. The small difference of the two phase shifts at the endpoint does not measure accumulated proper time or establish an accurate clock history.

A separate exact example makes this distinction independent of the numerical integration. Prepare a flat square matching the repeated launch to half-width 154.05 in the free case or 424.05 in R129. Every tile centered within ±4 along each transverse axis then has identical axial field history through time 30. The central tile contains at most 1/4225 of the total projected intensity whenever nonzero, since 65×65 disjoint copies are already present. This is a statement about a single-tile receiver.

## A more discriminating experiment

A three-dimensional clock should be assessed with finite launch energy, finite detector volume, and a prespecified readout interval. First use the exact inverse free transfer to prepare a compact target at time 30 with a transverse focus. Initialize two consecutive target slices with a smooth three-dimensional envelope and momentum approximating the positive-frequency branch. Fix the launch radius and energy budget before seeing any decoding results. Truncate the backward preparation to that budget, then evolve forward and measure the loss relative to the ideal target. Perfect reversal without truncation would test the integrator alone.

Require simultaneous half enclosure of projected intensity and signed charge inside a physical radius four, measure negative charge separately, and evaluate phase along the full causal receiver trajectory. Include launch-time offsets, oblique velocities and a matched rest packet. Only candidates passing the free controls should proceed to nonlinear senders, missing operands, detuned twist and noise. A focus maintained for a short time would still leave persistent matter unresolved.

See [derivations and numerical checks](methods.md), [initial protocol](protocol.md), [follow-up enclosure test](enclosure.md), center results (`response.json`) and enclosure bounds (`enclosure.txt`). Replay with `./replay.sh`.
