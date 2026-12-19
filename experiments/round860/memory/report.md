# M loses its accumulated lead after the incident wave has passed

At R36 the M−W rate reverses even though the incoming wave cleared the receiver center by 450. All three apertures agree to .0001 ppm and the enlarged-domain prefix agrees with R850 and R791 position and phase to within 9×10⁻¹³.

| Time interval | Measured ppm | Frozen radial prediction |
|---|---:|---:|
| 540–720 | +17.201 | +16.626 |
| 720–900 | −24.650 | −25.385 |
| 900–1080 | −17.193 | −17.772 |

The accumulated M−W age difference falls from +4886 microtime at 720 to +599 at 900, changes sign three times between 916 and 922, and stays negative to 1080. For 720–1080 the radial forecast has RMS error 313 microtime. Holding the age difference constant gives 4801 and extrapolating the earlier rate gives 8371. The first number concerns an unadjusted linear prediction in a finite-amplitude experiment. Scores (`latest.log`).

The last age sample is sensitive to phase interpolation. Truncating the isolated calibration at interior times can change the terminal age by over 1000 microtime. Restricting to 900–1072, eight samples before the boundary, gives −18.217 vs −18.698 ppm. Endpoint audit (`edge.log`). The reversal is robust. Neither the exact terminal offset nor an asymptotic differential rate follows from this run.
