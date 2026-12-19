# Canceling the leading resonance while keeping both local curvatures

The two alternating sample magnitudes contribute to the same parametric excitation. Their projections have the same complex phase to numerical accuracy. This permits a cancellation that retains nonzero second derivatives. It is an engineered test of the mechanism.

Use the [harmonic projection](../../round88/hierarchy/report.md) with n = 1 and l = 1. Keep the original second derivative at magnitude A only to compute the first complex coupling, then at magnitude B only for the second. The values were .0539034 − 4.567769 i and .0542703 − 4.598862 i. The negative ratio is −.9932388495541742 with imaginary residual below 10⁻¹⁵. Thus we multiply the second derivative at B by this real ratio. In a neighborhood of either signed B sample, subtract 1.9932388495541742 times the original quadratic Taylor term .1 e²/a, where a is the signed sample and e is displacement. Preserve the R86 taper, force values, first derivatives and higher derivatives at both samples. The original logarithmic extension property is lost.

## Two tests

At the original resonance phase Θ/2 and launch offsets ±3, ±10, ±30 and ±100 ppm, follow the tangent for eight predicted growth times of the original rule. The forecast log gains are 8 without correction, 4 at half correction and 0 with the opposed curvatures. The largest absolute log-gain discrepancies were .00042, .00111, .00540 and .02152, respectively. The largest observed log gain with full correction was .000042. This is specific to that band and duration.

In the six shell runs from R84, including both .1% offset signs, the largest spatial mean was below 2.54 × 10⁻⁶ and the worst normalized gradient RMS in any measured window was below .448%. No sites left the Taylor patches. These results resemble the order-2 correction despite sizable local curvatures. A test of nonlinear arithmetic transfer can distinguish the two laws.

## Replay

Run `shasum -a 256 -c protocol.sha256`, `python3 mode.py` and `python3 run.py`. The first analysis compiles the C++17 tangent solver. The second replays local logs and binaries with the layout in R86/curvature, restricted to one law. Full CUDA reconstruction uses `sh launch.sh 400` and `sh launch.sh 600` on cloudml GPU 2.
