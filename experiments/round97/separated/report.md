# A product at an unwritten receiver

To distinguish a product carried through the field from local superposition of both input writes at the receiver, we separated the two changes in space. The B pattern of amplitude .05 occupies only the plane w = −5. The A pattern of amplitude .50 occupies only w = +5 two ticks later. The receiver lies on w = 0, one five-site link from each input. The opposed law acts on the original tuned alternating background without a Gaussian drive.

This geometry avoids one source of contamination in earlier compact-input tests. The B input has period five in y and the background has period two. The combined initial state with B alone repeats every ten sites. Along y = 5j this gives period two in j. The receiver sums over ten consecutive j with weights exp(−2πij/5), canceling the even and odd subsequences separately. The A input by itself is counter-neutral, so it vanishes under the detector's counter projection. These symmetries survive the nonlinear rule but can be broken by a spatially varying source.

## What was measured

The 500-site detector uses the same fixed linear weights and two consecutive confirmations as in R95, with no multiplication of unknown measurements. We quantized every local amplitude at 30 bits over a nominal width of 256 and studied all eight checker phases. At the primary amplitude threshold 4 × 10⁻⁸, the detector recovered 120 of 200 products and abstained on the other 80. This missed the predeclared 95% target. The lower, prespecified secondary threshold 10⁻⁸ recovered all 200 at sample delays of 3–15 ticks after the second write. The stricter 2.5 × 10⁻⁷ threshold recovered 20 of 200. None of the 88 missing-input controls triggered at any threshold.

## What is local

The computational grid is a 10 × 50 × 150 tile with five counter values. The transverse patterns repeat exactly on this tile. Over 26 updates the same readings are possible from two finite rectangular plates on a sufficiently large even torus. Each dependency step changes either coordinate by at most five. A detector with |x| ≤ 5 and |y| ≤ 25 therefore needs inputs only within |x| ≤ 135 and |y| ≤ 155. The nearest image of either written plane in w is 145 sites away, beyond the 130-site propagation bound. This is a causal-domain argument for finite plates. It does not reduce either operand to a single site. The sample delays exclude collection time across the receiver.

Run `shasum -a 256 -c protocol.sha256`, `sh acquire.sh` and `python3 run.py` with a C++17 compiler. Each log records phase, input indices, lag relative to A, complex projection and largest displacement from a signed carrier value so far.
