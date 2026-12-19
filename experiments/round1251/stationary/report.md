# Stationary preparation passes the original cycle in the reduced model

The [R1249 profile](../../round1249/exact/report.md) solves the two-frequency equilibrium of the feedback-only equations with the integrated squared amplitudes of R1240. It changes the spatial profiles, common field and frequencies together. No cycle measurements entered that equilibrium calculation.

Repeat the [R1248 cycle](../../round1248/feedbackclock/report.md) from these initial data. The incident central scalar changes by ±2% over times 112–208 and returns over 368–464. Compare with the integral of the empty central scalar using a matched rest reference. The projected forward detector combines the local field and velocity at the first radial site. The raw detector reads only the field. Use all sampled intervals of predicted duration at least 32 through 768. Test both signs at spacings 1, .5 and .25 with step h/4 and separately at h=1 with step .125.

| Equations | Readout | Worst individual ppm | Pair ppm | Maximum final age error | Lowest combined retention |
|---|---|---:|---:|---:|---:|
| Mean feedback | Forward | 474.97 | 175.45 | .03644 | .70406 |
| Mean feedback | Raw | 478.32 | 174.29 | .03667 | .70406 |
| Complete | Forward | 602.72 | 323.09 | .03915 | .64942 |
| Complete | Raw | 750.01 | 835.94 | .04365 | .64942 |

The reduced model passes every timing, age, signal and concentration check on this horizon. Transferring the profile to the original 25-component nonlinear equations fails the 500 ppm timing requirement for both signs at every resolution. The equilibrium is specific to the reduction. The two launches differ in more than their initial stationarity, so this comparison does not isolate a single cause.

The [reduced solver](five.cpp) evolves the mean and four real quadratures, weighted by the half norms of the internal sine and cosine vectors. On the older R1240 launch, six direct comparisons (`verify.log`) with R1248 agree within 6.1×10⁻¹³ for timing channels, energy totals and nonneutral apertures. We omit the earlier solver's unused all-field core column, which included an inert copy of the mean. The maximum relative amplitude change of the undriven ordinary projection decreases from .00653 to .00164 to .00041 with spatial refinement. It is .417 in the full model on the fine grid. See the audit (`audit.csv`).

The endpoint age criterion applies at 768. A trajectory may exceed that tolerance earlier. See [duration transfer](../../round1252/ramps/report.md) and [later times](../../round1253/late/report.md).

[Protocol](protocol.md) · Scores (`scores.csv`) · [Replay](replay.sh) with argument full regenerates the simulations.
