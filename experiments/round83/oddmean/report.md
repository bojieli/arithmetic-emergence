# The spatial mean depends on the shape of a balanced drive

A source with zero integrated strength can excite a mean through nonlinear interactions. We observed a cubic dependence on drive strength and a reversal of the response when the negative companion changed from slightly wider than the positive source to slightly narrower.

In N = 400 we used the +.1% detuning from R81/symmetrybreak. The positive and negative sources were placed at (0,0,0) and (199,200,200). Each was a truncated Gaussian of unit integrated magnitude, the first with width 1.60 and the second with width 1.52, 1.60 or 1.68. We used the same 816-tick ramp and recorded spatial mean M every 32 ticks. For signed drive multiplier q, define the odd response O(q) = [M(q) − M(−q)]/2 and the even response E(q) = [M(q) + M(−q)]/2.

The finite-time odd response should start at cubic order if its linear coefficient vanishes. Here the linearized equation has the same time-dependent coefficient at every site. Spatial averaging removes the lattice term and the first-order external drive. Zero initial mean perturbation thus gives zero linear response. Signed subtraction removes all even powers. The companion test below checks that the cubic coefficient is detectable.

## Measurements

Across ticks 7,168–10,240 the relative RMS error of the prediction O(2q) = 8 O(q) was .136% or less for both q = 1 and q = 2 at both unequal widths. At q = 4 the odd series exceeded the even series by more than two million in RMS. The two unequal-width odd series had a normalized inner product below −.9999999. Their signs reverse with the direction of mismatch.

The matched case showed a residual odd response at q = 4 of 2.22 × 10⁻⁹ in RMS, over 45,000 times smaller than either unmatched response. Its relative doubling errors exceeded 600%. Exact symmetry predicts zero in this case. Gain near the critical background makes numerical residuals important when interpreting small signals.

These observations concern a paired response to imposed sources in a specific finite time window. Such subtraction requires access to both trajectories. The [third-order solver](../thirdorder/report.md) derives a quantitative forecast for this response.

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py` with 400.log present. A new CUDA trajectory uses `sh launch.sh` on cloudml GPU 2. The log records width times 100, signed multiplier, ramp, tick, spatial mean.
