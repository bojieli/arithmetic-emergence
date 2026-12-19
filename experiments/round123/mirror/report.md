# Comparing two clock rates within one trajectory

**A synchronized set of prepared waves measured the predicted near–far phase difference without subtracting a second simulation.** The shift agreed with the finite-probe forecast to within 2.34% for all three laws. Suppressing direct contamination from the source was critical in the two logarithmic laws.

## Observable

At tick 320 we introduced four harmonic-2 waves at radius √1060 and four at radius √2484 in one N800 box. Each group began with phases 0, π/2, π, 3π/2. Spatial sites were chosen to be related by exact symmetries of the resting source. The simulation retained every spatial position and all five counters. At each aperture we used counter differences to remove the common field.

A common additive contribution C can enter the complex aperture amplitude Z even without a probe. A real-linear response can also contain a conjugate term. In the model Z(θ) = C + A exp(iθ) + B exp(−iθ), averaging exp(−iθ) Z(θ) over the four phases yields A exactly. This procedure can still alias higher nonlinear responses. Denote its results by N and F at the near and far radii. Our measured phase difference was

−arg [N(t) F(0) / (F(t) N(0))],

averaged over updates 33–40 after injection. Each ratio uses both radii from a single realization. The precomputed Gaussian response at width 5 and distance 48 from R122, multiplied by 48(1/√1060−1/√2484), gave −2.08644 × 10⁻⁷ radians.

## Measurements

In units of 10⁻⁷ radians the measured differences were −2.13429 for cubic, −2.12923 for edge-log and −2.13516 for edge-affine. Signal magnitude throughout the averaging window stayed above 76% of its starting value. One aperture per radius, or setting all phases to zero, gave about 1.46 times the prediction in the two log laws. With coupling disabled that single-aperture configuration still gave 43.52% of the prediction. Two complementary phase pairs reduced this contribution to −2.15% and +2.14%, and four phases reduced it to −0.00310%. In the affine law one aperture per radius gave the same relative response as the complete group within 5 × 10⁻¹⁰ of the predicted difference. This agrees with the exact harmonic separation derived in R121.

## Controls

We ran eight separate trajectories per law containing one probe each. For all three laws, every complex recording at the active probe agreed exactly at stored precision with its counterpart in the simultaneous run. This covers 41 samples for each of eight apertures and four numerical precisions. This bounds overlap at the detectors in this window. It cannot exclude interactions elsewhere or at later times.

Without the source the relative residual was below 3 × 10⁻¹¹ of the prediction. Keeping only the neutral part of the prepared source retained at least 99.9968% of the signal. Keeping only the charged part gave below 0.0032% of the forecast. Reducing the side length from 800 to 720 changed the result by less than 1.2 × 10⁻¹⁰ relative. Rotating the phases together by π/4 or halving the probe amplitude changed it by less than 7 × 10⁻⁹ relative. No control was subtracted from the measured shift.

Rounding the full scalar readings, including the carrier, over a fixed range of width 256 changed the results by at most 0.23% at 40 bits, 3.74% at 36 bits and 37.33% at 32 bits. These are stress tests on deterministic synthetic readings. Noise and signal-delivery delays were absent.

The comparison required known magnetic cells, counter labels, spatial positions, simultaneous injection and a common sampling schedule. It does not supply a self-assembled clock, demonstrate synchronization by exchanged signals or imply universal relativistic time.

## Replay

Run `sh replay.sh` here with Python 3. The archived inputs include raw and quantized aperture recordings. The forecast comes from R122 and the launch parameters from R119. To reacquire with the configured full-memory CUDA host, use `sh launch.sh RULE ARM` for cubic, edge and affine, each with main, off and small. The full box used about 129,463 MiB of GPU memory.
