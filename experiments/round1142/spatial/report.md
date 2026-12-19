# R1142 · Spatial refinement changes the sign of the timing bias

At speed .5 the W=70/φ k=2 cloud retains 82.78% of launch energy inside radius 100. Halving h at fixed dt=.05 reverses the full inverse elapsed error from −17.10 to +32.52 ppm. All 11,744,281 windows pass the 150 ppm forecast and the broader 500 ppm criterion. The change on a common interval reaches 80.49 ppm. The spatial and temporal shifts have opposite signs.

| Mesh | Lab slope ppm | Age slope ppm | Full inverse ppm | Worst signed ppm | Endpoints | Max ≥3000 ppm |
|---|---:|---:|---:|---:|---|---:|
| h=1 | −39.913 | −17.674 | −17.101 | −31.407 | 3722–4878 | 22.050 |
| h=.5 free transfer | −.325 | +21.915 | +22.483 | +32.227 | 3173–4328 | 25.640 |
| h=.5 measured | +7.573 | +29.814 | +32.522 | +67.883 | 4767–5922 | 39.216 |
| Conditional fourth-order extrapolation | +10.739 | +32.980 | +35.830 | +73.203 | 4767–5922 | 42.836 |

The frozen [free-wave transfer](method.md) got the endpoint sign and underestimated the shift by 10.04 ppm. It missed the worst interval. The RMS change is 47.88 ppm across common intervals, with a remaining RMS discrepancy of 10.15 ppm and maximum discrepancy of 40.36 ppm after applying the forecast. The real residual includes interaction effects and shifts in phase modulation. Two spacings cannot demonstrate an order or establish a continuum bound. At the fixed nominal detector h=.5 also removes the need to interpolate the moving receiver between adjacent nodes. A larger rest domain accompanies the finer mesh.

Both rest and moving phases remain monotone, with scored amplitudes above 2.15 times launch and 21/21 successful late currents. At rest the late E100 fraction is 81.22%. In motion the E70 and E100/φ fractions are 79.64% and 78.74%. The raw sensor audit reproduces all ten channels at 8001 integer times exactly and the E100 reduction within 1.3×10⁻¹³. The moving launch energy 9.99022230 agrees with the independent discrete sum to 6×10⁻¹³ relative. The continuum discrepancy drops from −147.82 ppm at h1 to −1.07 ppm at h=.5.

Run bash replay.sh. See R1136 for the time-step response at h=1 and R1149 for the joint refinement experiment.
