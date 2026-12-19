# R1208 | Nonlinear preparation at each point

The local nonlinear preparation rescues the strong heavy clock at W=12. At four times the original amplitude, its worst interval falls from 1266 ppm to 180 ppm in absolute value. The worst difference between the light and heavy readings falls from 932 ppm to 478 ppm. All 45,753 sampled intervals then meet the 500 ppm benchmark for both clocks and their difference. The margin for the pair is only 22 ppm. **The narrow packet still fails.**

## What was supplied

Use the same stationary calibration as the [R1206 moving-slice expansion](../../round1206/local/report.md). The rule requires the initial envelope and its first three spatial derivatives, the launch coordinate, the prescribed speed, graph carrier and the nonlinear five-label site force. Each point solves a small initial-value problem up to its assigned transformed time. No neighboring point's evolved field or measured moving history enters that solve. The calculation prescribes a tilted launch, including simultaneity. It does not implement acceleration or establish that the state forms by itself. [Frozen protocol](protocol.md) · [Method](methods.md)

## Signed worst errors

The prescribed center travels at v=√(.95/5). Invert each measured phase with the corresponding stationary clock, then compare elapsed ages over all pairs of timestamps with laboratory spacing .125 and proper separation ≥20 through T=60. The gap is the heavy elapsed age minus the light elapsed age, divided by the same reference duration. Each maximum retains its own sign and endpoints. The table uses h=1/16, Ωh=.8, dt=h/8 and A=.009208151015845567.

|W|Amplitude|Light ppm|Heavy ppm|Gap ppm|R1206 linear gap ppm|Pairs failing any test|
|---:|---:|---:|---:|---:|---:|---:|
|8|A|−1144.44|+210.76|+1155.30|+1152.97|12,967|
|12|A/64|+353.79|+52.04|−349.98|−349.99|0|
|12|A|+352.00|+51.24|−357.63|−373.33|0|
|12|4A|+325.74|−180.22|−477.63|−932.46|0|
|18|A|+62.14|−38.54|−94.49|−152.88|0|
|24|A|−28.54|−46.72|−40.41|−249.49|0|

At W=8 the pair test alone catches 1,275 intervals missed by both individual tests. At W=12 and A the finest h=1/32 gives peaks +354.28, +55.75 and −355.07 ppm. The light maximum is slightly worse than the linear expansion's +349.86. The heavy maximum improves from −94.82. At A/64 the two preparations agree to within .004 ppm in the gap. At 4A the gap is −487.24 on the coarser h=1/8 grid. The strong launch was not tested on the finest grid.

Evolving the nonlinear site without the spatial correction fails on every case tested at h=1/16. Its gap at W=12 and A reaches −2068.99 ppm. Neither site nonlinearity alone nor the earlier linear dispersion correction alone suffices across this panel. The strongest transfer benefit comes from including both where the assumptions of slow spatial variation are reasonable.

Individual rates (`rates.csv`) · Pair gaps (`pairs.csv`) · Combined decisions (`checks.csv`)

## Diagnostics and verification

Across 62 moving integrations the minimum relative amplitude exceeds .672, the minimum relative energy within ±2W of the nominal center exceeds .866, and every sampled phase step is positive and below .078 rad. Relative total-energy drift is below 6.84×10⁻¹⁰. At the finest nominal launch the correction changes light and heavy energies by −.413% and −.156% compared with rigid motion.

At h=1/8, W=12 and A, linearizing the preparation ODE reproduces the R1206 linear moving-slice signal within 2×10⁻¹⁰ radians. Halving the laboratory step changes the three peaks by less than .0008 ppm. Halving the local ODE step changes the peaks by less than .000009 ppm at A and .000036 ppm at 4A. Removing completed edges changes the three peaks by less than .0018 ppm at A. Verification (`verify.log`) · [Replay](replay.sh)
