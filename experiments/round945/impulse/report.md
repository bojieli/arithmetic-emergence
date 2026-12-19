# Clock rates pass, axial speed spread fails

All six runs reached 720. Over 480–680 every individual axial speed is within 1% of the point prediction. The across-species range is 1.290% of the applied impulse at both strengths, failing the [frozen](protocol.md) 1% criterion. At measured speed the predicted rate is √(1−v²) relative to the isolated reference. The largest absolute error is .404 ppm, and the largest spread in these errors is .260 ppm. Both rate criteria pass. These outcomes hold at R28 and R42 as well as the primary R36.

| Impulse | Clock | Speed / impulse | Rate shift ppm | Rate error ppm | R946 finite-body shift ppm |
|---|---|---:|---:|---:|---:|
|.004|W|1.007579|−8.065|+.057|−8.066|
|.004|M|.995251|−7.888|+.036|−7.891|
|.004|P|.994677|−7.814|+.101|−7.818|
|.008|W|1.007571|−32.260|+.227|−32.266|
|.008|M|.995241|−31.552|+.144|−31.562|
|.008|P|.994668|−31.256|+.404|−31.270|

Primary scores (`latest.log`). The strong-to-weak speed ratios are 1.99998 and the rate ratios 3.99988–3.99989. The largest difference between the high-strength shift and four times the low one is .00095 ppm at R36. Scaling (`scaling.log`). At these speeds even the largest quartic term in the square-root expansion is about .00053 ppm. These records test quadratic slowing and cannot resolve the full relativistic law.

The [R946 finite-body forecast](../../round946/impulse/report.md) anticipated the failed velocity spread. At the larger impulse, adding angular degree three to the dipole calculation reduces normalized speed RMS error from .00487 to .00019. The rate shift RMS error drops from .523 ppm for the nominal point impulse to .0104 ppm for the finite calculation. Forecast comparison (`forecast.log`). The finite calculation uses the same field law and supplied propagation speed. Its agreement identifies a finite-body contribution to the measurement.

R941 (`intrinsic.log`) tracked corrections reduce RMS errors against the measured-speed prediction from .070 to .026 ppm at low strength and .280 to .106 ppm at high strength. Fixed-site corrected errors instead reach 202 ppm as the clock departs. These corrections are calibrated and do not enter the primary score.

[R971](../../round971/gradient/report.md) estimates velocity independently of the centroid slope but uses the same two probe locations. Its smaller velocity spread motivates the [volume](../../round957/volume/protocol.md) and [longer flight](../../round970/coast/protocol.md) checks. This experiment uses uniform propagation coefficients, prearranged neutral waves and calibrated W, M and P clocks. [R969](../../round969/walk/protocol.md) changes the axial coefficients. Run sh replay.sh with the local environments to verify and rescore.
