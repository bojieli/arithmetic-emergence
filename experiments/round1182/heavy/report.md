# R1182 · Matching the plane-wave temporal frequency does not restore timing

The wide k2 packet remains in motion after changing its initial temporal rotation from m₂ to √1.25 m₂. On the nominal path it fails every tested 500 ppm interval. Compared with R1174, correcting the central temporal frequency preserves monotone phase but increases the largest timing error and reduces the minimum amplitude. The change in velocity data also raises initial energy.

| Diagnostic | R1174 | R1182 |
|---|---:|---:|
| Initial energy | 41.2093 | 45.7868 |
| Late E100 at z=t/√5 | 65.54% | 64.50% |
| Late optimized E100 | 66.66% | 65.67% |
| Intensity centroid speed | .44959 | .45057 |
| E150 centroid speed | .44933 | .44975 |
| Minimum amplitude / launch | .04663 | .03440 |
| Nonpositive phase increments | 1 | 0 |
| Nonpositive unit-cadence currents | 8 | 15 |
| Matched slope ppm | +19118 | +49280 |
| Full inverse ppm | +22666 | +46862 |
| Worst inverse ppm, ≥1000 | +49504 | +89167 |
| Worst inverse ppm, ≥3000 | +29723 | +67411 |

The R1182 phase steps lie between .1715 and 1.2546 radians. Six consecutive samples fall below .05 times launch at 6553–6558. All 21 scheduled chirality reads pass despite 15 nonpositive current samples over the full record. These are independent diagnostics because the local current uses the field time derivative at a fixed point and the phase advance compares successive samples along the moving path. The maximum inverse discrepancy is on 5624–6743, and the minimum discrepancy across all 11,919,403 eligible intervals is +1507 ppm. The failure extends to windows clear of the amplitude dip.

The nominal output trajectory uses v=1/√5. The moving energy aperture follows its exact fractional grid position. Nearest-grid E100 gives 64.48%. The independent stencil launch energy differs by less than 4×10⁻¹¹ absolute. Sensor interpolation agrees within 4.3×10⁻¹⁵ and the nearest-grid E100 reduction within 3.2×10⁻¹³. The field intensity peak remains within the stored aperture. All results use the h=2/3 axisymmetric solver, finite time through 8000 and R1148 stationary reference. There is no scan over launch shapes or spatial resolutions in this arm.

Run bash replay.sh. The raw archive is cloudml /dev/shm/r1182/heavy.bin at the time of analysis. See plan.audit for its hash. Recentered timing tests are scored in the companion arm.
