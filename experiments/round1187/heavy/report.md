# R1187 · Lowering peak amplitude restores neither a usable clock nor its nominal rate

The k2 W70 moving cloud retains **65.68%** of its launch energy near the nominal path and passes the 21 scheduled chirality checks. Its phase reverses on 7810–7811, and its amplitude falls below .05 times launch at both endpoints. All 11,919,403 eligible windows exceed 500 ppm when evaluated diagnostically against the stationary phase inverse. The smallest discrepancy is +10,426 ppm after rounding. The largest is +30,388 ppm on 6691–7810. There are 3,501,981 windows of duration ≥3000, all failing, with the maximum +22,035 ppm.

## Same spatial carrier, different preparations

| Launch | Initial grid energy | E100 % | Minimum amplitude / launch | Whole ppm | Worst ≥1000 ppm |
|---|---:|---:|---:|---:|---:|
| R1174 spherical, original rotation | 41.20926 | 65.54 | .0466 | +22666 | +49504 |
| R1182 spherical, corrected rotation | 45.78678 | 64.50 | .0344 | +46862 | +89167 |
| R1187 spherical, corrected rotation and reduced amplitude | 40.95294 | 65.68 | .0151 | +18374 | +30388 |
| R1185 contracted, corrected rotation and advection | 40.95478 | 61.17 | 1.9057 | +.353 | +1076 |

The R1187 amplitude multiplier 1.25^(−1/4) changes the peak and the velocity together, reducing the leading energy excess. The measured grid launch energies in R1187 and R1185 differ by about 45 ppm. Despite similar launch energies the nominal timings differ by far more, and R1185 retains less energy in the fixed aperture while giving the best nominal timing. The preparation differences include contraction, advection and peak, so this comparison cannot assign the improvement to one change.

## Checks

R1187 has a +18,041 ppm matched-age slope. The intensity centroid and E150 centroid slopes are .44859 and .44873, versus nominal .44721. The stored mode peak never hits the aperture edge. Three nonpositive current readings at 7811–7813 occur between scheduled checks. The minimum phase step is −2.430 radians. Thus these inverse-age scores are diagnostics on an unusable nominal signal. No attempt is made to repair the excursion by branch reassignment or replacement of the detector.

The fully centered E100 fraction is .65678, compared with nearest-grid .65662 and optimized-center .66264. Raw sensor interpolation agrees within 7.8×10⁻¹⁵ and E100 within 2.9×10⁻¹³. Launch energy matches the independent stencil integral to 4×10⁻¹¹ absolute. These measurements are at h=2/3, dt=.05 over a finite horizon with no extrapolation. The raw file is cloudml2 /dev/shm/r1187/heavy.bin at the time of analysis. Run bash replay.sh for the nominal score and dense checks.
