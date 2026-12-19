# The inner sign reversal persists on the larger grid

With 1800³ spatial sites at physical side 120 the innermost sampled timing angle is positive at distance 8 and negative farther out. The sign reversal observed at side 104 survives. The earlier 35% prediction discrepancy at distance 16 falls to 4.10% on this larger volume. Even here the measured slope depends strongly on which part of the waveform the receiver fits.

## Matched physical volume

At the one-third spacing the fitted central delay is +.325063×10⁻⁶. The X-axis angles at distances 8, 16 and 24 are +.005416, −.002243 and −.011022 microradians. The corresponding Y-axis values are +.005414, −.002243 and −.011016. At half spacing on the same volume, the X values were −.000482, −.012276 and −.021731. Center delay remains positive while the inner slope reverses and the axial excess slowness at the center is negative.

R202's frozen prediction gives +.328528×10⁻⁶ for the center and +.005283, −.002335 and −.011149 microradians for both axes. Every reported center and tilt agrees in sign and within 4.10% relative to the observation. Changes from half spacing agree within 4.56%. The predeclared 30% tests pass. The center is shared by the axes.

Shrinking the box to 104 shifts the center by .654%, the inner tilt by 1.56% and the outer tilt magnitude by 13.5%. The change at distance 16 reaches 23.1% of the larger-box value. This resolves a significant volume dependence but cannot establish convergence in volume from two sizes.

## Which measurement is robust?

On the larger volume narrowing the timing fit from ±5 to ±4 changes X tilt at distance 8 from +.005416 to +.003542, and at distance 16 from −.002243 to −.003708 microradians. The sign survives, while the magnitudes change by 34.6% and 65.3%. A fit by gain and time shift leaves 25.6% of the waveform difference in residual norm at distance 24. The timing angle is a property of the measured finite pulse under a specific readout. It cannot by itself identify a front velocity or gravitational deflection of a massless ray.

## Implementation and validation

Only the two temporary arrays were partitioned into slabs. A width-50 interior used five layers of source halo and nine layers of filtered-field halo. Each slab overwrote only its own predecessor values. The current slices remained available until every interior was complete. The six state arrays and temporary fields required 141.79 GB of 149.56 GB free on the GPU. The code uses the same exact counter reduction as R200. The N=600 validation reproduced all seven R200 detector histories bit for bit. CPU checks sampled 76,982,400 neighbor and halo mappings, including 20,341,440 above the signed 32-bit range.

Run `sh replay.sh` with Python 3 for validation and scoring. Use `CHECK_INDICES=1` with Clang for the index checks.
