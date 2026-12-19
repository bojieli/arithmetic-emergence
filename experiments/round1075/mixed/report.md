# R1075 · Center smoothing preserves opposite rate signs in M

**Both tests fail.** At arithmetic site B the past-only center changes the R36 odd projected residual from +8.986 to +8.845 ppm. It remains above the 2 ppm criterion. The projected age fluctuation increases from 1108 to 1282 microtime. Matched replay gives exact equality with the original [R1046](../../round1046/mixed/report.md) fixed-site and R36 vectors and R36 text records for rest and both signs.

## Matched sampling results

M at h=.04, dt=.02 over 480–680 inclusive. The odd and even columns give laboratory-rate residuals in ppm. The last column gives the RMS age fluctuation in millionths of a simulation time unit after fitting an independent line for each sign, pooled across both signs. Within cells the order is overlap, projection, then the +.046 carrier correction.

| Detector | Odd residual | Even residual | Detrended RMS |
|---|---:|---:|---:|
| Original R36 | −19.215 / +8.986 / +5.368 | +2.655 / +3.372 / +1.843 | 1055 / 1108 / 1099 |
| Offline smooth | −19.332 / +8.883 / +5.254 | +2.986 / +3.570 / +2.066 | 1234 / 1281 / 1273 |
| Past-only fit | −19.365 / +8.845 / +5.218 | +3.004 / +3.581 / +2.077 | 1234 / 1282 / 1273 |
| Offline plus .04 | −19.426 / +8.797 / +5.154 | +3.520 / +3.759 / +2.201 | 1226 / 1275 / 1267 |

The gap between the odd overlap and projected residuals is −28.201 ppm originally and −28.210 with past-only sampling. This difference survives center smoothing, consistent with the earlier R1046 internal-rotation control. The +.046 correction reduces the projected slope error without reaching 2 ppm. Removing only the expected laboratory rate and a fitted intercept gives projected RMS 1240 → 1396 → 1396. The past-only projected residual in the two half windows is +6.501 and +11.194 ppm holding the full-window velocity fixed. The past-only positive detrended RMS falls from 1011 to 885, while the negative increases from 1197 to 1582.

## What the center changes

Moving from the original center to the offline center changes projected age by 390 microtime RMS. The R1072 velocity-times-displacement estimate has correlation .9898 and RMS miss 56. The phase gradient inferred from the offline +.04 offset reduces the miss to 40. The measured odd slope change is −.103 ppm, with −.057 predicted by velocity and −.044 by the offset gradient. The sampling contribution is too small in slope to explain the site B residual.

The rest, plus and minus speeds used in every row are −.00057089, +.00725880 and −.00836896 in wave units. As in R1025, subtract 10⁶ times [√((1−v²)/(1−v_rest²))−1] from the slopes of age minus t in ppm. Odd is the half difference and even the half sum. The adjacent k2 overlap and launch-vector projection use a cubic inverse on detector-matched isolation. The R1038 correction integrates the scalar-normalized k2 norm change at matched phase against isolated age, using its own 16-knot inverse. The fourth column in the scores (`score.txt`) shows the uncorrected 16-knot readout. It differs by under .001 ppm from the cubic slopes for the moving rows.

[Center paths](paths.py) came from R1046. The smooth offline estimate uses 65 frames. The past-only endpoint fit uses 33 frames up to the reading. Both paths and the offset path sample simultaneous fields from the production grid via six-point interpolation. The replay assumes the archived center paths and a separately evolved rest lookup. The gradient diagnostic compares new against original positions using a 45-frame fourth-degree velocity filter and subtracts the rest contribution. Jitter conventions, split windows and explanatory controls were added during analysis.

Run `sh replay.sh` locally. [Snapshot](snapshot.sh) retrieves completed 720-frame-plus-launch production pairs from cloudml3. See the original [protocol](protocol.md) and the [corresponding P replay](../../round1074/direct/report.md).
