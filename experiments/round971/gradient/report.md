# The velocity spread depends on how motion is read

Apply the earlier R943 two-probe velocity estimate to R945 after inspecting its primary results. At each time over 480–680 calculate the overlap angle between the tracked and launch-site k2 vectors. Subtract the isolated radial phase at their separation and current phase age. Divide by the product of separation in wave units and isolated angular frequency, then average. The radial solution uses spacing .5 and step .02. The phase age comes from the matched isolated axial history.

| Impulse | W speed / impulse | M | P | Spread |
|---|---:|---:|---:|---:|
|.004|1.001425|.999464|.999930|.196%|
|.008|1.001452|.999499|.999955|.195%|

Without the radial phase subtraction the spreads exceed 2%. With subtraction the largest rate residual at inferred speed is .741 ppm, larger than with the axial centroid slope. Replacing the matched isolated clock by the radial orbit changes speed ratios by less than .000012 but shifts some inferred rates by about 19 ppm. Retain matched references for rate comparisons. Matched (`latest.log`) and radial diagnostic (`radial.log`).

This estimate assumes a local boost relation for the phase gradient, shares the measured centroid position, and uses species-specific phase curvature. It cannot independently establish relativistic slowing. The discrepancy with R945 shows why the axial centroid alone cannot establish a violation of universal acceleration. Apply the same estimator at 900–1072 on R970 when available. Run sh launch.sh followed by measure.py with the R408 environment. The optional --radial changes the phase-to-age table.
