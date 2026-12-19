# R528 — The high-speed discrepancy survives longer observation

Both .65 launches at h=1.5, dt=.05 now span over 2.57 cycles in all four analysis settings. Relative period spreads are .174% mixed and .483% uniform. Peak tracking from 200–2800 gives the following results.

| Profile | Speed | Rest period | Moving period | Slow rate | Fast rate | Prediction |
|---|---:|---:|---:|---:|---:|---:|
| Mixed | .648114 | 708.97 | 917.41 | .772797 | .761173 | .761543 |
| Uniform | .646117 | 732.56 | 928.01 | .789389 | .762900 | .763238 |

Slow errors are +1.478% and +3.426%, changing to +1.574% and +3.197% at start 400. Carrier offsets are −370 and −338 ppm of rest at start 200. The two detectors agree on the presence of the effect. Increasing the duration alone does not solve it. R536 motivates a separate width preparation before interpreting this as a difference in physical clock rates.

The enlarged domain gives exact agreement with R518 peak, amplitude and phase at rest throughout the original duration. Moving .65 overlap differences for both families are under 5×10⁻¹² in peak position and 1.4×10⁻¹⁴ in amplitude. See overlap (`overlap.txt`) and measurements (`qualification.csv`). Run overlap.py and score.py with the R408 environment. The mixed finer grid and .5 control are separate follow-ups.

The extended uniform .5 control now has 2.835 or more cycles. Peak slow rate .868355 versus .866317 predicted, giving +.235% at start 200. The fast rate .866222 differs by −95 ppm of rest. The short record's −.755% slow discrepancy changes sign, highlighting sensitivity to the fit interval.

The final mixed .65 run gives slow error +.636% and fast offset −176 ppm at h=1.25 instead of +1.478% and −370 ppm at h=1.5. It spans at least 2.60 cycles. Motion on the finer grid changes the measured speed from .64811 to .64915. These two resolutions alone cannot establish the asymptotic error. The fine overlap differs by at most 5.1×10⁻¹² in peak position.
