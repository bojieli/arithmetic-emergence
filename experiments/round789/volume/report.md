# Volume and axial acceleration of the rotating W field

All six full records at axial spacing .04 and radial spacing 2 pass both [R789 criteria](protocol.md). At the primary volume aperture R40, the position-only acceleration is **1.65–2.47% lower** than the recentered axial R36 value on 560–760. Adding velocity power changes acceleration by at most **1.25%**. Across both time windows the respective maxima are 2.69% and 1.31%, below the 5% and 3% limits.

For clarity, adding the velocity term raises the XY acceleration by **.92% at D200 and 1.24% at D320** on 560–760. The combined estimates of K exceed the nominal point prediction by **5.22% and 6.51%**. Those latter percentages compare with the point prediction. The earlier summary conflated these two comparisons.

## Primary results

Fit closure on 560–760 with a quadratic trend plus sine and cosine of twice the archived mean pair phase, each with a quadratic envelope. The axial center uses a recentered line segment. The two volume centers use the projected counter intensity in a tapered sphere with the cylindrical volume measure. P uses the squared projected field. B adds the squared projected backward-difference velocity divided by .407². The unit of all three accelerations is 10⁻⁶. K divides the measured acceleration by the result of applying the same fit to a double integral of 2c³Q/(D−closure)² with c=.71276819 and Q=.88796364. Position changes affect the denominator slightly.

| Layout | D | Axial | Volume P | Volume B | K from P | K from B | Final P power | Final RMS radius |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Tour |200|17.01254|16.71442|16.71086|1.00942|1.00927|.9862|1.0018|
| Tour |320|6.52521|6.38564|6.38532|1.01202|1.01198|.9754|1.0007|
| Rotor |200|16.73825|16.45484|16.44973|.99382|.99357|.9811|1.0042|
| Rotor |320|6.36037|6.25541|6.25281|.99141|.99101|.9730|1.0030|
| XY |200|17.73679|17.29940|17.45804|1.04254|1.05219|.9414|1.0353|
| XY |320|6.76366|6.64146|6.72402|1.05198|1.06508|.9943|1.0365|

Final P power and RMS radius are ratios to launch within the P window. The projected power can oscillate and leave the aperture. The terminal power alone cannot measure radiative loss. Each instrument follows a selected component of the evolving field. The simulation did not measure a conserved center of energy.

## Sensitivity

Without the sinusoidal terms, XY D200 P gives 16.198 on 560–760 and 20.285 on 600–760. B gives 17.452 and 17.459 in those same bare fits. The [independent R797 audit](../../round797/centers/report.md) finds that combining the two powers strongly suppresses carrier leakage. For B, varying the aperture among 32, 40 and 44 units gives a maximum peak-to-peak spread of 2.74% relative to R40 across the six cases and both intervals. The velocity effect is smaller than the aperture sensitivity in several comparisons.

Initial power and width match the independent launch-profile calculation to 6×10⁻¹⁵. See all fits (`results.log`), including bare accelerations, later windows and apertures. Replay from this directory with `../../round408/clocks/.venv/bin/python score.py`. For the common fixed-frequency estimator across radial grids use [R790](../../round790/volume/report.md).
