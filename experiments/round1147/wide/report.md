# R1147 · The wide v=.5 clock still fails after spatial refinement

With h=.5, dt=.05 the maximum inverse clock discrepancy reaches **+1503.78 ppm** on 2391–3600. The R1132 h1 discrepancy was +855.60 ppm. The timing failure persists and reaches longer durations. All chirality and localization gates pass.

| h | Matched slope ppm | Whole inverse ppm | Worst ppm at ≥1000 | Worst ppm at ≥3000 | Intervals over 500 ppm at ≥1000 |
|---|---:|---:|---:|---:|---:|
| 1 | +86.19 | +79.37 | +855.60 | +442.63 | 67,703 |
| .5 free forecast | +130.49 | +123.52 | +888.94 | +487.94 | 104,511 |
| .5 measured | +81.99 | +73.81 | +1503.78 | +534.61 | 88,406 |

Of 11,744,281 nominal proper-time intervals spanning at least 1000, 2610 err low and 85,796 high. Of 3,216,916 intervals spanning at least 3000, 435 exceed +500 ppm. The new worst long window is 2391–6161. These overlapping windows are strongly correlated.

The measured phase changes exceed the free-wave forecast. The maximum signed-error change on matched endpoints is 784.16 ppm and its RMS is 113.33 ppm. Applying the free shift leaves a maximum discrepancy of 745.45 ppm, RMS 122.87 ppm. A shift dominated by free dispersion would move the endpoint upward by about 44 ppm, but here the endpoint falls by 5.56. The late moving amplitude CV doubles from .0802 to .1615. This comparison gives no evidence that free dispersion alone accounts for the changes. The nominal detector is sensitive to changes of the evolving core and the phase calibration. Neither spatial convergence nor impossibility of other joint calibrations follows from this scan.

At rest and in motion, the median late E100 fractions are 59.97% and 62.56%. The moving E70 and E100/φ fractions are 59.43% and 58.55%. Each current passes all 21 readings and the minimum scored amplitude exceeds 1.32 times launch. The independent raw sensor check reproduces every Fourier sample exactly and E100 to 4.6×10⁻¹³. The rest detector at ±7000 equals the R1138 ±6000 reference in all ten channels at every integer sample, giving identical inverse timing scores.

Run bash replay.sh. [Forecast and checks](methods.md), measurements (`results.log`), domain sensitivity (`domain.log`) and raw file hashes (`plan.audit`) are retained. The interval test uses the rest trace as the calibration. It does not fit the moving trace.
