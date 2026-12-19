# Input strength changes the required detector precision

The two input responses use different fractions of the available amplitude range. The linear coefficient calculation on the R91 tile gave peak displacement per unit strength 1.5495 for the A input and 17.1174 for B, rounding upward. Instead of the original .01 for each, we used .50 and .05. The sum of the two linear peak bounds is 1.631. This excludes the background error, source and higher-order corrections. We separately verified that all inputs to the local updates stayed within the two-unit correction neighborhoods.

The mixed coefficient depends on the product of the write strengths. This predicts a factor 250 in the detected amplitude. Before observing these trajectories we multiplied the detector threshold by the same factor, from 10⁻⁹ to 2.5 × 10⁻⁷. All other detector weights and times remained as in R93. The field evolution stayed at double precision. Uniform rounding was applied before any observation averaging.

## Measurements

Across 225 product trials, unrounded projected amplitudes grew by factors between 249.624 and 249.802. The largest departure from the predicted factor was .151%. With 24-bit resolution over a width of 256, every product, gradient and missing-input test passed at all four quantizer offsets. The largest spatial RMS gradient error was below .64%. At 23 bits the product and gradient measurements still passed but 21 to 29 of the 99 omitted-input controls gave false detections depending on the bin offset. At 22 bits all 225 products and gradient measurements passed but there were 45 false controls.

The conservative sufficient bounds for these trajectories were 28 bits for product and gradient and 29 bits for missing-input controls. These follow from the arbitrary additive reading-error calculation in R93. They are distinct from observed performance for specific rounding rules.

The stronger inputs require greater field disturbances. The result does not establish that a physical source could prepare those inputs, tolerate comparable internal noise or sustain repeated operations.

## Replay

Run `shasum -a 256 -c protocol.sha256`, `python3 run.py` and `python3 compare.py`. The comparison compiles budget.cpp with C++17 and requires R92/filtered results.json. The binary layout matches R93 with the bit depths in protocol.md. New CUDA trajectories use `sh launch.sh N` on cloudml GPU 2 for each tested size.
