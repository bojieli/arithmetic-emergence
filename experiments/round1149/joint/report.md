# R1149 · Space and time errors partially cancel

At v=.5 the jointly refined k2 cloud with W=70/φ has a worst calibrated error of **+37.094 ppm**, a full inverse elapsed error of +7.174 ppm and a matched-age slope of +5.110 ppm. All 11,744,281 integer endpoint pairs with at least 1000 nominal proper units pass 100 ppm. The worst over ≥3000 is +12.949 ppm. Both preparations retain energy in radius 100 (81.22% at rest and 82.79% in motion), advance monotonically and pass 21/21 current checks. Minimum scored amplitudes exceed 2.15 times launch.

| h | dt | Matched slope ppm | Full inverse ppm | Worst signed ppm | Endpoints |
|---|---|---:|---:|---:|---|
| 1 | .05 | −17.674 | −17.101 | −31.407 | 3722–4878 |
| 1 | .025 | −42.375 | −42.174 | −51.981 | 3739–4895 |
| .5 | .05 | +29.814 | +32.522 | +67.883 | 4767–5922 |
| .5 | .025 | +5.110 | +7.174 | +37.094 | 4773–5928 |

At h=.5 halving dt changes the signed error on individual intervals by up to 32.024 ppm (RMS 24.759). At dt=.025 halving h changes it by up to 76.581 ppm (RMS 47.776). The mixed change over the four grids reaches 4.412 ppm (RMS .833). The smaller error on the finest pair alone conceals sizable discretization effects of opposing signs.

## Two predictions

The early free-wave forecast predicted a −2.597 ppm endpoint and −11.600 ppm worst. It missed both signs, leaving a maximum discrepancy of 36.362 ppm on matched windows. The later forecast formed by adding the measured temporal and spatial phase shifts independently predicted +7.442 ppm and +41.140 ppm, including the correct worst interval. It differs from observed inverse errors by at most 4.260 ppm (RMS .832). Both were archived before the joint moving record arrived. The [methods](methods.md) describe the difference between the two tests.

## Sensitivity and limits

Substituting the spherical CPU stationary reference for the matched cylinder changes any window by less than .00369 ppm. This small discrepancy does not constrain a bias common to both methods. The on-grid audit exactly reproduces all ten nominal detector channels for both launches and E100 within 1.3×10⁻¹³. The R1140 launch energy calculation agrees within 8×10⁻¹³ relative.

Assuming second-order time and fourth-order space error, extrapolation of complete phases gives +.041 ppm matched slope and +2.008 ppm endpoint, but a worst error of −32.602 ppm. Reducing the assumed spatial order to two gives +12.703 ppm matched slope, +15.149 ppm endpoint and +51.739 ppm worst. These are conditional estimates. The data cannot determine spatial order or imply sub-ppm continuum timing.

Run bash replay.sh. See results.log for matched-cylinder measurements, interim.log for the CPU substitution and plan.audit and rest.plan.audit for raw hashes.
