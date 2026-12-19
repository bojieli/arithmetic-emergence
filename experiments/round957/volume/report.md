# Volume measurement resolves most of the apparent speed difference

All six nonlinear repeats reproduce the R945 axial text records and fixed/tracked field arrays byte for byte. A synthetic displaced Gaussian passes the position check. The R36 volume criterion passes at both strengths. The speed range as a fraction of impulse drops by 87–88%. The original axial failure remains reproducible.

| Impulse | W volume | M volume | P volume | Axial range | Volume range |
|---|---:|---:|---:|---:|---:|
|.004|1.000954|1.000420|.999379|1.290%|.158%|
|.008|1.001016|1.000415|.999375|1.290%|.164%|

The three speed columns divide the fitted wave-unit speed by the nominal impulse. R28 volume range is .213% and .200%, R42 gives .116% and .111%. A wider edge and omission of the axial cell both retain the pass. These measurements integrate the cylindrical simulation over a sphere under axial symmetry. They weight the k2 intensity, which need not follow the energy center. [Protocol](protocol.md) and scores (`latest.log`).

Changing only the velocity in the clock benchmark while retaining the original axial tracked phase increases the largest absolute discrepancy from .404 to .704 ppm. At high strength the W/M/P residuals are −.194, +.475 and +.704 ppm. The common 2 ppm tolerance still holds. This secondary comparison does not measure phase at the new volume center. Rates (`rates.log`).

Run score.py and rates.py in the R408 environment. The [R980 forecast](../../round980/sphere/report.md) reproduces the smaller range from the dipole of the finite body.
