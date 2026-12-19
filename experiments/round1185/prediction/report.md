# Motion alone did not calibrate the two clocks

At k=m/2 the predicted forward speed is 1/√5 for both carriers. At h=2/3 and dt=.05 the contracted and advected pair agreed within 310.05 ppm on the shared observer, while phase alone gave at least 9436.64 ppm disagreement. Matching the initial invariant energy closely did not close the gap. All four comparisons used the same [controller](../../round1174/prediction/controller.md), stationary calibrations and shared decision rules.

| Preparation | Mean detector speed | Signed pair range in ppm | Whole in ppm | Worst ≥3000 |
|---|---:|---:|---:|---:|
| Phase alone (`replay1174.log`) | .448708 | +9437 to +19877 | +15867 | +18125 |
| Rate corrected (`1182.log`) | .449360 | Invalid signal | — | — |
| Rate and amplitude (`1187.log`) | .448379 | +9765 to +19665 | +16015 | +17727 |
| Contracted and advected (`1185.log`) | .447773 | −201 to +310 | −9 | +147 |

Mean detector speeds refer to net displacement divided by 8000. Reading intervals use every pair of integer endpoints from 2000 to 7986 with polygonal path age ≥1000. All 11,854,869 intervals passed the 500 ppm pair and individual criteria for the contracted pair. Its largest absolute individual errors were 48.76 and 300.95 ppm. On the straight trajectory the same pair peaked at 1068.88 ppm and failed 25,472 of 11,851,146 intervals. Overlapping intervals are dependent. All other straight pairs failed signal eligibility.

The [rate-only prediction](../../round1182/prediction/protocol.md) of a smaller peak was unscorable. At time 6597 the heavier wave reached just 2.03% of its initial amplitude on the shared path, below the 5% minimum. Both launch velocity estimates were within .005. For the [contracted forecast](protocol.md), the peak and long interval predictions passed. The local heavier estimate at t=480 was .46575, missing the .005 target despite the later successful timing. The [amplitude test](../../round1187/prediction/protocol.md) confirmed the prediction of positive whole and peak errors above 5000 ppm. The paired detector stayed within the recorded region throughout.

The [launch calculation](budget.md) explains why integrated initial quantities are insufficient. The contracted and amplitude-corrected launches each approximate their original stationary invariant energy within .4 ppm. Their axial profile, peak, envelope velocity and momentum differ. The measured comparison cannot isolate a unique cause. An independent [shape forecast](../../round1189/anisotropy/report.md) predicted the light clock's large rate-only error to within 3 ppm at its worst interval on the straight path. The same approximation is sensitive to angular resolution for the heavier wave.

Run the R408 Python environment on score.py 1174 1182 1185 1187 and amplitudes.py with the same arguments. The assertion traces are retained for every unscorable path. Signal checks (`amplitudes.log`) · frozen hashes (`frozen.sha256`). The article rounds absolute discrepancies as percentages.
