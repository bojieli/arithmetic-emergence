# Predicting a missing wave arrival from a measured cycle

The short scan identifies a counter cycle of length d. Can it predict a different wave measurement? The test input is a pair of opposite label pulses on neighboring vertices of that cycle. Label the pulse vector v. If the local loop permutation is P, then v has zero sum on the cycle. Separate the detector from the source by d−1 steps along x and one along y.

**Prediction.** When all shortest routes use unit edges and neighboring oriented squares are consistent, the d routes differ only in where the y step occurs. They act by consecutive powers of the same P, up to common transport. At first arrival the free charged amplitude is proportional to

    (I + P + … + P^(d−1))v = 0.

One site closer, only d−1 terms occur. The missing term has the same norm as v. These predictions use equal path weights. They do not apply to the entire later waveform. The scalar readout discards the counter mean.

**Test.** The initial exploratory calculation used ideal local distances. We repeated it with 414 measured pair distances from the direct nonlinear update, at .1 amplitude and .032 coupling. The decoder gets only a scrambled matrix, the source label and an unknown common gain. It picks a neighboring counter label and d from that matrix. This uses the known translation family with no fixed points or swaps. The subsequent direct field evolution uses those choices, including both signs of the label difference across the panel. The local square alone cannot determine whether the other squares agree.

Five equal-weight comparisons used (counter size, shift, long length) = (5,1,10), (6,2,6), (9,3,9), (10,2,10), (14,2,14). In the free case the largest residual was below 10⁻¹⁶ in units √2 A (.04K)^d with K=.20890894205034952. The one-site-closer controls gave one in their own first-arrival units. With alternating shifts the normalized squared norm was (d²+3)/4. Indeed the path weights on two distinct permutations are (d+1)/2 and (d−1)/2, and their pulse images have normalized inner product −1/2. The alternating signal is √3, √7 or √13 for cycles of three, five or seven. The alternating formula is a follow-up calculation.

**Interaction.** With coupling .032 and amplitude .1, the normalized residual ranged from 9.72 × 10⁻¹⁰ to 2.73 × 10⁻⁹. Halving the launch amplitude reduced this normalized residual by a factor of four within .000003. The leading charged correction involves the neutral field sourced at second order, consistent with a cubic absolute response. These absolute norms range from about 4 × 10⁻²⁵ to 2 × 10⁻¹⁶. Detectability at ordinary precision is not established.

**Long links matter.** With five labels and long length five, displacement (4,1) can be reached in three ticks via +5, −1 and a y step. Three paths give each of two permutations. The free norm was 3 in units √2 A (.04)³K²J with J=1, or 1.185 × 10⁻⁶ at A=.1. Restoring length ten eliminated this shortcut and exposed the five-step cancellation. The two rules have identical unit-square arithmetic and different propagation.

Run sh replay.sh. The protocol fixes the expected zeros, faster routes and amplitude scaling. ideal.py records the initial ideal calibration. Its last two outputs are discarded in replay. infer.py uses the numerical scans to select the actual inputs.
