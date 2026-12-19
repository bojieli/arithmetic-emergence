# Which local observer can recover the product?

A local measurement can recover the product encoded by the two waves in [the third-order experiment](../../round80/cubic/report.md). The answer depends on what the observer knows. For some periods, if both the spatial origin and the reference are hidden, there is an exact ambiguity even when the observer records the entire time history.

With a second zero-product observation, a detector using neither the position nor the wave numbers made 455 correct decisions in 455 deterministic cases on seven new periods. It used eight consecutive confident readings. Each local measurement combined 550 scalar samples per trajectory per tick. This remains a substantial preparation and information requirement.

## What is observable?

Keep the tuned alternating background with time step .2 and κ = .20890894205034952. Prepare traveling waves with counter indices 1 and 2, axial momenta m q and (2m−1)q, q = 2π/N and amplitude parameter .01. Traverse the rectangle of sides a,b on the first wave. The five possible phases are 2πp/5, p = ab modulo five. The second wave stays fixed. We use elementary paths (1,p) after checking all 25 paths induce the same site permutations as their representatives. The simulations retain the full nonlinear force. They use double precision for the deviation from the alternating background, reconstruct the full field as a double and supply only spatial averages to the estimator. No prescribed phase corrections or external drives enter the evolution.

At one fixed x and w, average all five counter values and two adjacent y locations. The y pair covers both parities. Denote this local mean by P(w). It cancels the checkerboard and the perturbations through second order. At cubic order there are two possible waves after this averaging. The indices 1+1−2 give the desired frequency q and input phase 4πp/5. The indices 1+2+2 give the unwanted frequency Q = (5m−2)q and input phase 2πp/5. Their respective gains and phase offsets depend on position x and time.

If N is divisible by five, the p-launch is exactly the zero-launch translated by 2Np/5 axial sites and (1−2m)p counter sites. The axial shift is even. The dynamics commute with these translations. Consequently, placing the local detector at −2Np/5 in the p experiment gives the same neutral time series as placing it at zero for the zero launch. This also holds for every offset in the sensor array. The code verified exact equality of all corresponding neutral samples at N = 370, 620 and 730, over all five phases at every tick tested. The special shifted observations are used solely for this identity and excluded from the decoder. An observer learning just these neutral records cannot determine the absolute phase without an origin or another reference. An unknown orientation can add a sign ambiguity.

## Four adjacent columns

For known wave numbers apply

    G(w) = [P(w−1) − 2 cos(Q) P(w) + P(w+1)] / [2(cos(q)−cos(Q))],
    Z(w) = G(w) + i [cos(q) G(w) − G(w+1)] / sin(q).

This removes the second cubic wave and extracts the first complex wave from four axial columns. A single-x detector uses 40 scalars at one tick. The five-x version averages five consecutive x positions, using 200 scalars. The informed detector reads the phase of −Z(w) exp(−iqw). The blind version assumes w = 0. The relative detector reads the phase of Z(w) divided by the corresponding Z(w) in a synchronized zero-product trajectory. Both signals must have magnitude above 10⁻¹¹ before division. We classify by the nearest 4πp/5. For comparison the plain detector uses P in place of G.

The scheduled time T is the nearest complete four-step block to the first slow half-cycle, calculated from the linear dispersion. We recorded all ticks 1 through 2T. We repeated previous periods 228 and 838 and held out periods 194, 298, 370, 512, 620 and 730. These and subsequent holdouts were selected for near resonance using only the linear model. At each length we tested w = floor(jN/5) for j = 0,...,4.

* **The informed single-x prediction failed.** Across x = 0,1,2, the six held-out lengths, five positions and five phases, 350 of 450 scheduled readings were correct. At N = 194 the detector with x = 0 passed 25/25 and detectors at x = 1 or 2 each gave 0/25. A negative gain near the scheduled time cannot be assumed locally. The plain reading gave 172/450 and the blind one 90/450. The relative reading got 450/450. Its largest phase discrepancy .111 radians exceeded the secondary .05 limit.
* **The five-x average worked with known position.** All 150 scheduled readings were correct with worst phase error .031 radians or less. The first reading above threshold also worked in all 150 cases at ticks 37 through 41. The complete time series contained 55,908 correct, 1,730 wrong and 10,162 silent readings. Success at first detection does not imply a persistent memory.
* **Precision mattered.** Quantizing each reconstructed field to steps of 10⁻¹³ left all 150 scheduled classifications correct. At 10⁻¹² this fell to 142, with five wrong and three silent. At 10⁻¹¹ only 70 passed and at 10⁻¹⁰ only 34 passed. This tests deterministic rounding, not general measurement noise. At N = 228 neither omitted wave produced a false detection. A shared loop and removal of the twist each left the observed neutral signal independent of p.

## Hiding the wave numbers

The second test uses 11 sampled columns at offsets −25,−20,...,25 around the observer. Each covers five adjacent x values, two y values and five counters. The detector thus sees a fixed aperture 50 axial steps wide, still a substantial fraction of the shortest period. Smooth the columns with the nine order-eight binomial weights divided by 256. Call the three consecutive smoothed values L,E,R. This filter multiplies a wave at momentum k by cos⁸(5k/2) at its center. Its width was chosen from the range of unwanted frequencies seen earlier.

For one or two records compute

    C = Σ E(L+R) / (2 Σ E²),        s = sqrt(1−C²),
    Z = E + i (L−R)/(2s).

For a single surviving wave, C = cos(5q). We use s = .08 if the estimate is undefined or outside [.01,.3]. Neither the wavelength nor the exact time enters this estimator. It still assumes a range of frequencies and the positive orientation. The paired version reads the phase of Z divided by the zero-product estimate. The single version uses the known origin and reads the phase of −Z.

On seven new periods 158, 262, 404, 548, 694, 802 and 946, the paired detector passed 175/175 at T. A fixed .08 denominator gave 165/175. At the first above-threshold observation the paired estimate passed 168/175. These seven early errors motivated the third test. Across all ticks the same rule had 81,176 correct, 631 wrong and 13,193 silent readings. With the sensor fixed at the known origin the single detector passed all 35 cases at T and all 35 at first detection. Its worst first phase error was .610 radians, close to the classification boundary π/5. Neither omission triggered the detector, and the untwisted rule gave only 5/25 correct with the paired measurement.

## An observer without the scheduled time

Freeze the paired estimator and require eight consecutive above-threshold readings with the same class, each within π/10 of that class. Decide at the first such run. The observer need only count consecutive updates. With the delay control the reference uses data from four ticks earlier. The observation horizon is 2T, which is used to score abstentions.

We held out periods 196, 334, 476, 584, 766, 910 and 1054 and tested 13 locations per period, including positions near the two spatial nodes of the reference. Five phases at each site give 455 decisions. Immediate classification gave 440 correct and 15 wrong. The confirmation rule gave 455 correct by ticks 41 through 236, always before the corresponding T. A reference delayed four ticks gave 445 correct at immediate detection and 455 with confirmation. Either omitted wave at N = 584 yielded zero detections against the intact reference, 65 cases per omission for each delay.

This endpoint tests the first accepted reading only. The monitor begins with launch and may acquire multiple observations. The reference is external, the waves extend throughout the box and the sensor combines local columns without a modeled communication delay. The deterministic cases share field trajectories and are not independent trials. These results demonstrate local relative readout in a deliberately prepared model. They do not show an observer autonomously creating the reference, receiving operands sent from a distant location, or observing the response at ordinary experimental precision.

## Files and replay

Run `sh replay.sh` here with Python 3 and a C++17 compiler. The three protocols are protocol.md, masked.md and causal.md in order. Scripts run.py, masked.py and causal.py compile their corresponding local.cpp, masked.cpp and causal.cpp. Each uses the same launch.py. The first two JSON files store counts as [correct, wrong, silent, worst phase error among non-silent readings]. Keys 0,1,2 denote individual x coordinates, 3 the five-x average. The final causal.json includes every immediate and confirmed decision. Summary counts are in summary.txt. Byte-identical replay depends on floating-point and compiler details.

