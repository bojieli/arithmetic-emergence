# R1136 · Temporal convergence of the rotating k=2 cloud

At v=.3 the signed inverse clock errors converge at order **2.0273 in maximum norm and 2.0016 in RMS**, consistent with the registered interval 1.7–2.3. This is a temporal result at h=1 for the matched mW, axially contracted launch. The detector is fixed at ρ=10, z=vt and the entire 2000…8000 segment is used.

| dt | Matched-age slope ppm | Whole inverse ppm | Signed worst ppm for ≥1000 | Worst endpoints | Absolute worst ≥3000 |
|---|---:|---:|---:|---|---:|
| .1 | +32.547 | +33.563 | +51.687 | 4383–5861 | 39.510 |
| .05 | +6.251 | +7.031 | +18.793 | 4333–5382 | 10.674 |
| .025 forecast | −.324 | +.389 | −12.881 | 4591–5640 | 3.934 |
| .025 measured | −.319 | +.388 | −13.058 | 4591–5640 | 4.000 |
| Richardson .1/.05 | −2.516 | −1.826 | −14.385 | 4591–5640 | 5.924 |
| Richardson .05/.025 | −2.509 | −1.828 | −14.616 | 4591–5640 | 6.013 |

## Why the convergence statistic uses complete curves

The worst interval changes location and sign. For each of the 12,263,628 eligible integer endpoint pairs we measured the difference of signed inverse elapsed errors at successive dt values. The first difference has maximum 34.9021 and RMS 26.3702 ppm. The next has 8.5617 and 6.5852 ppm. The order estimates above are base-two logarithms of the corresponding ratios. Unwrapped phase increments relative to t=2000 give max-norm orders 1.99888 at rest and 2.00140 in motion. The same-lab slope gives order 2.00110.

The frozen supplementary forecast used (5 fine − coarse)/4 independently on the two phase streams, then inverted the forecast. On all eligible intervals the discrepancy between forecast and measured inverse errors has maximum .614 and RMS .088 ppm. Forecasting the inverse ages directly gives .717 and .102 ppm. The adjacent Richardson phase extrapolations differ by up to .817 ppm on a common interval. Extrapolating ages gives .956 ppm instead. These residuals are consistency checks on smooth temporal extrapolation. They cannot justify sub-ppm continuum accuracy.

At .025, 81.24% and 81.36% of launch energy remain inside radius 100 at rest and in motion (late median). All 21 current samples pass in each case. The phases remain monotone with minimum scored amplitudes above 2.16 times launch. The discrete R1140 energy check matches launch to 3×10⁻¹³ relative.

## Higher speed at v=.5

At fixed h1 the worst signed inverse discrepancy grows from −31.407 to −51.981 ppm when reducing dt=.05 to .025. The new maximum occurs on 3739–4895. Windows ≥3000 reach 45.703 ppm. The matched-age slope changes from −17.674 to −42.375 ppm and the endpoint from −17.101 to −42.174 ppm. Across all 11,744,281 windows the change has maximum 28.848 and RMS 24.719 ppm. The .025 data pass the forecast 150 ppm limit, chirality 21/21 and energy gate (82.79% inside radius 100). Carrier amplitude stays above 2.16 times launch. The same discrete launch energy as R1132 agrees to 2×10⁻¹³ relative with R1140, although the continuum integral exceeds it by 147.82 ppm of that integral.

There are only two time steps here. Assuming quadratic time error gives −58.909 ppm worst, −50.609 ppm matched slope and −50.531 ppm endpoint as dt tends to zero at h1. Numerical errors in time and space may partially cancel. R1142 measures the spatial effect separately.

Run bash replay.sh to reconstruct results.log from compact measurements. forecast.sha256 records the supplementary prediction generated during the launches before retrieval. No phase trace from the .025 experiment entered that prediction.
