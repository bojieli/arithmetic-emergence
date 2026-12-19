# Is a stable gradient compatible with a readable product?

Local curvature controls two different observables. Varying the background changes the force slope, which can excite a resonance. Applying two inputs together introduces a mixed response proportional to the same second derivative. Can one reduce the former while retaining the latter?

We repeated the [localized drive study](../../round74/point/report.md) with one positive source on the full twisted 400³ graph with five counter labels. The input amplitude is .01. A counter-dependent cosine labeled b starts at tick zero. At tick two a second cosine labeled a changes sign with the alternating background. The detector projects a counter harmonic on ten transverse lines, squares complex readings and averages over 61 axial sites. At 20 ticks after the second input it returns a product modulo five from the phase, provided the square root of the magnitude exceeds 10⁻⁹. All launches used the same clock and threshold.

## Five laws on the same graph

Each force has the same tuned checkerboard trajectory and the same linearized response along that trajectory. In addition to the original logarithmic force, we tested [opposed curvatures](../../round89/opposed/report.md), the [order-2 and order-3 corrections](../../round86/curvature/report.md), and a locally affine law. The last uses the tangent line in the neighborhood of each signed sample. Every site stayed within two units of a sample throughout all updates.

* For the original and opposed laws every product was decoded correctly at exact tuning and at both .1% initial offsets. All 11 missing-input controls per group abstained. At exact tuning the median amplitude fell from 2.19 × 10⁻⁷ to 2.17 × 10⁻⁹ with opposed curvatures. Across the three initial conditions the weakest opposed signal was 1.80 × 10⁻⁹.
* When the quadratic term was removed, with or without additional cubic cancellation, all 25 pairs at each offset fell below the same threshold. At exact tuning the peak amplitude was below 7.4 × 10⁻¹³ in both cases. With detuning and order 2 the weaker threshold 10⁻¹² recovered all products.
* The affine response remained below 4.1 × 10⁻¹⁵. When every trajectory stays in the same sequence of affine segments, contributions superpose. The A input alone is counter-neutral. For B alone the y-frequency is a multiple of 1/5 in cycles per site, which the comb rejects. An additive external drive does not change these facts in the common affine sequence.

These are failures or successes of a specific detector. The graph still implements the same counter transport under all five laws. The field response depends on the local force. A separate test is required to observe an accurate gradient and product simultaneously.

## Replay

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py`. Files 0 through 4 are the original, opposed, order 2, order 3 and affine law in order. Each contains the launch offsets 0, −1000, +1000 ppm, then a and b from −1 to 4 with −1 for omission, 22 ticks, 61 axial positions and three little-endian doubles per position. The log includes the out-of-window flag. CUDA repetition uses `sh launch.sh i` on cloudml GPU 2 with i replaced by the law index.
