# Test the held-out angular predictions

Sections 3, 6 and 7. R1369 found substantial differences in late peak charge drift between opposite injections. R1450 froze a signed history prediction using the two axial pairs before the diagonal runs. Interference that is linear in the injected field should give a sinusoidal angular dependence at each time, even when taking the largest absolute excursion distorts that dependence. Opposite phases cancel any even angular terms.

Keep R1369's two spatial directions from directions.json, case 3, .006 injection, normalization, central mode, width 1.25, probes, noise, seed 158, grids and all tests through 15000. Replace the four phases by 45°, 225°, 135° and 315° in that order. Check that each launch vector equals the axial mean plus the signed combination of the two axial half-differences divided by √2. Retain the entire original suite of observer and physical decisions. R1450 specifies the prediction, cutoffs, training records and signed history checks.

The unforced learned-direction .001 classification at 15000 could be trivial if every angle fails. At 7500 the two available unit grids predict one failure and three passes. Also report the exact failure pattern and whether it beats always predicting pass at 7500. No direction, amplitude, phase or grid will be dropped based on the result.
