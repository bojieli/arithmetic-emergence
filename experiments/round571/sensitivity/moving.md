## Moving charged test

The R567 launch speeds changed measurably when the charged stiffness changed. I used the measured speed in the frozen formula. Peak results for t=200…2050 are paired shifts in ppm as above.

| Charged speed | v | Observed | Frozen model | Charged kinematics only | Gradient fraction |
|---|---:|---:|---:|---:|---:|
| .98 | .419812 | −4073 | −4134 | −4421 | −1306 |
| 1.02 | .450099 | +4536 | +4621 | +4921 | +1670 |

The static formula is within 89 ppm across starts and detectors, about 2% of the measured change. Charged kinematics alone misses by 347 and 385 ppm, so the small neutral share is detectable at this scale. The remaining error has the same sign as the corresponding R557 error. For both single-sector experiments the sign of the residual reverses between the negative and positive changes.

**Exploratory difference between perturbations.** Write y = log[(moving/rest rate)/sqrt(1−v²/c_ch²)], k = (c₀/c_ch−1)v²/(c_ch²−v²), and Δ for half the signed difference at ±2%. With the equal-speed bias removed, Δy/Δk gives .047537 in R557 and .078455 in R567. Their opposite errors motivate a diagnostic that cancels any equal additive shift in Δy across the two families.

    (Δy_neutral − Δy_charged) / (Δk_neutral − Δk_charged) = .062998

Across both tracks and both starts this lies between .062968 and .063237, within .64% of the static .062835. The common residual in Δy is −72 to −74 ppm. This diagnostic was chosen after seeing both data sets. It assumes equality of the residual and gives one fitted nuisance term. No symmetry of the launch forces this equality. A fresh ±1% pair in each sector could check whether the cancellation persists. If the residual is locally linear in both changes then perturbing both speeds by ±2% at the same fixed preparation should give about −144 ppm in the half-difference, even though a properly prepared moving equilibrium has zero common-speed residual. That separate prediction includes the empirically inferred bias.

The R578 contracted boost supplies an independent preparation check. Taking the direct R571 neutral tangent at comoving times and multiplying its instantaneous response by 1+γ²v²/3 predicts effective weights .06027 and .05812 at starts 200 and 400. See boost.txt. This supplementary approximation neglects the tilted initial slice and assumes v=.5. These predictions were communicated before reading R578 results.

