# A finite probe predicts which width gives the largest phase shift

**At the same distance and in the same field, narrowing the probe increased its phase shift until width 4. A still narrower packet gave a smaller response. The measured intensity displacement instead increased with width.** The two measurements therefore cannot be treated as equivalent readings of a local clock.

![Phase and intensity displacement versus width](width.svg)

## Predicting the response

A resting spatially extended packet contains multiple momenta. Although all have the same launch phase relation, their frequencies are different. Let s be the envelope width, m the resting frequency of the lower harmonic-2 carrier, and c² = .04(25+K). Under the continuum approximation the Fourier wave is proportional to

exp(−s²p²/2) [cos(ωt) − i m sin(ωt)/ω],   ω²=m²+c²p².

For a constant small scalar perturbation δ, replace ω by (1−δ)ω while keeping the launch fixed. We differentiated this solution and integrated over the detector aperture. For the spatial slope and intensity displacement we also differentiated the wave with respect to a linear gradient. The formulas and source calibration are in protocol.md. Width 5 was previously measured and informed this calculation. The other five widths were predicted before acquisition. None was used for parameter estimation. These are deterministic tests across related initial conditions.

## Results

The reference phase at width 5 reproduced exactly in the archived summaries. For each observable we scored measured value divided by predicted value minus one. The RMS values exclude width 5. The phase error was below 2.90% at every fresh width for all three laws, well below the 10% threshold. Across the cubic, edge-log and edge-affine laws the phase RMS errors were 1.88%, 1.88% and 2.11%. Plane-wave errors were 21.79%, 21.76% and 22.28%. The new calculation explains most of the absolute phase discrepancy in the earlier delayed-probe test at this separation.

The slope RMS errors were 9.94%, 11.66% and 4.98%. All passed the 15% target. The corresponding intensity centroid errors were 15.43%, 16.14% and 7.72%. Both laws with logarithmic residuals failed that criterion. Each law nonetheless reproduced the two qualitative predictions, a phase magnitude peak at width 4 and monotonically increasing centroid magnitude.

## Controls and interpretation

At width 10 the two log laws produced a zero-coupling centroid shift equal to 19.24% of the predicted physical signal. Retaining just the source's neutral component at injection reduced centroid RMS errors to 7.02% and 7.72%. This supports direct contamination from the charged source. The affine law's zero-coupling contribution was below 8 × 10⁻⁹ of each prediction in magnitude. Its positive-probe and opposite-sign paired phase RMS errors both rounded to 2.11%.

This test establishes a quantitative finite-time packet response. A broad probe is particularly sensitive to the nonuniformity and time dependence of the generated field. R125 separates the launch taper, discrete update and travel time in a new test. The centroid here uses intensity inside radius 15. R124 tests a globally conserved signed density instead.

## Replay

Run `sh replay.sh` from this directory. It verifies the archived records, rebuilds the continuum forecasts, checks all trial labels and produces summary.json and width.svg. Run `python3 review.py` for compact diagnostics. Reacquire via `sh launch.sh RULE ARM` on the CUDA host, using cubic, edge or affine and main or off. Earlier R119 and R121 files are needed for identical controls. GPU data cover 180 trials on N800. Repeated trials from a common prepared source are dependent.
