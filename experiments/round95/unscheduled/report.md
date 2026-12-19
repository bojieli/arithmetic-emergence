# Reading the product without the write time

**The observer recovered all 600 products without a trigger signal.** Each announcement coincided with both gradient readings within 2% spatial RMS error. All 264 omitted-input records remained silent. A fixed reading 40 ticks after A gave only 580 of the 600 products, with 20 abstentions when A encoded zero.

## Record construction

After the usual R89 shell preparation, we started each 81-tick record at tick 26,976. The first input B was added at a delay of 8 to 31 ticks from this point. This delay combined one of eight starting phases with a pseudorandom multiple of eight. A followed B by two ticks. The three boxes of 400, 500 and 600 sites per side used launch gains of 1, 1.001 and .999 respectively. These conditions vary both preparation and size, so the test cannot distinguish their individual effects. The same delay sequence was used across the three conditions.

We used input amplitudes .20 and .02 for A and B. Each observed scalar was rounded to the nearest 30-bit level over a width of 256 before averaging or combining it with any other reading. The field simulation itself retained double precision. The spatially distributed writes, checkerboard background, opposed-curvature variant and external source were prepared deliberately.

## First qualifying measurement

The primary detector sees the stream in order. It does not use input labels, the hidden delay, spatial coordinates of the source, or an externally supplied read instant to choose the product time. It does know the comb geometry, relative axes, sample interval and thresholds.

After at least eight observations, compute the usual complex product statistic from the 61 combs. A candidate requires square-root magnitude above 4 × 10⁻⁸ and phase within π/10 of one fifth root of unity. Convert the root index to a product by multiplying by three modulo five. Announce once when the same class qualifies on two consecutive ticks. At that instant evaluate the tensor-averaged gradient on the preceding eight readings including the current one. We compared the announcement and its time to the hidden input data only after detection.

Detection occurred 2–19 ticks after A. The worst normalized gradient RMS error in either band was below .415%. These times identify the recorded samples. They exclude signal transport to a central observer and the cost of processing observations. The receiver still assumes synchronized measurements over many sites.

## Does the arithmetic readout itself need to multiply unknown fields?

A second detector uses five fixed axes in the complex plane. It first averages the 61 projections directly. For each integer j from 0 to 4, rotate that complex average by −2πj/5. Accept j if the absolute real component is above the same cutoff and the absolute imaginary component is less than tan(π/20) times the absolute real component. The unoriented axes are separated by π/5, making the acceptance regions disjoint. Retain the same two-tick confirmation. The detector uses weighted sums, comparisons and a one-tick memory. It never multiplies two unknown readings. The RMS evaluation of the separate gradient test still uses squares.

Both this readout and a further reduction to just one 500-site comb at w = 50 reproduced all 600 correct products and simultaneous gradient tests. All 264 controls remained silent with either readout. Their announcement times were sometimes different. They reused the same underlying observations and do not constitute independent physical experiments.

## Replay

Run `shasum -a 256 -c protocol.sha256`, `shasum -a 256 -c linear.sha256`, `python3 run.py` and `python3 linear.py`. For fresh CUDA acquisition run `sh launch.sh N` on cloudml GPU 2 for N = 400, 500 and 600. Each binary contains eight phases, six possible values of each input including omission, 81 updates and 488 little-endian doubles per update. These are 366 spatially averaged readings followed by 61 complex comb projections. The log stores launch ppm, labels, start tick and the cumulative force-window flag.
