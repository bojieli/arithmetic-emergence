# R1121 | Two carrier species on a scalar plateau

**A slower transition increased the peak rate difference between equal-width carriers from 26.5 to 46.9 ppm.** For launches with equal dimensionless width mW the corresponding values were 5.4 and 4.5 ppm. All three carriers stayed localized. The improvement seen for different widths of one carrier in [R1120](../../round1120/plateau/report.md) does not extend to every choice of carrier.

## Test

Use the [R1119 clocks](../../round1119/species/report.md) with the [R1120 plateau](../../round1120/plateau/protocol.md). The five-label graph K=(2I−Y−Y⁻¹)/8 and acceleration ΔX−X K(X²)/2 give mₖ²=(2−2 cos(2πk/5))/8. A Gaussian of peak .009208151015845567 multiplies the cosine displacement and mₖ times the sine velocity. Use the same W=70 for k1 and k2, then W=70/φ for k2, with φ=m₂/m₁. The launch energies in these three cases are 14.00, 36.63 and 8.65. The matched mW case changes the energy and the detector radius in mass units also differs between species.

Supply the free solution for f(t)=a Φ((t−2200)/σ), a=±.001, averaged over [t−r,t+r], and its derivative as initial data. Evolve freely with a fourth-order radial stencil on r(X−1), odd extension at zero and leapfrog time integration. Compare the unwrapped carrier phase at r=10 with a new quiet twin of that same carrier via monotone PCHIP inversion sampled every .1. Subtract elapsed time. Take the half-difference between signs as odd response and half-sum as even. Peak means the signed rate difference with largest magnitude across all integer intervals lasting at least 1000 within the stated window. Subtract clock ages before maximizing. [Protocol](protocol.md), [inputs](freeze.sha256), [scoring](score.py).

## Rates from 5000 to 8000

The analytic incident integral predicts 1000 ppm within .0001 ppm. Mean odd rates on the finest grid h=.5, dt=.05 were 999.64, 999.13 and 1002.13 for σ=200, and 998.51, 1014.64 and 999.71 for σ=600. The k1 values agree with R1120 within .013 ppm. The maximum signed residuals relative to the incident integral, in the same order, were −2.67, −27.53, +4.22 and −4.49, +46.26, +1.34 ppm on that fine grid. For comparison the coarse h1 dt.1 residuals were −2.59, −26.56, +4.46 and −4.41, +46.70, +1.57 ppm. The table subtracts k1. Rates are ppm.

| k2 width | σ | Fine mean | Peak h1 dt.1 | Peak h1 dt.05 | Peak h.5 dt.05 | Fine peak endpoints |
|---|---:|---:|---:|---:|---:|---:|
| 70 | 200 | −.515 | −25.64 | −27.22 | −26.53 | 6762–7848 |
| 70 | 600 | +16.129 | +47.29 | +45.50 | +46.94 | 6753–7810 |
| 70/φ | 200 | +2.486 | +5.55 | +5.40 | +5.40 | 6465–7465 |
| 70/φ | 600 | +1.206 | +4.66 | +4.49 | +4.49 | 6268–7268 |

The 50 ppm full-window prediction passes for all three mean rates. All four peak differences exceed 2 ppm by more than twice the coarse-to-fine change. The slower-transition prediction fails for equal W. On the fine grid the separate positive and negative peaks at equal W are −27.21 and +26.95 for σ=200, +48.65 and −49.02 for σ=600. Pair even components reach 5.26 and 7.74 ppm on their own intervals. At h1 dt.1 with one tenth amplitude the equal-width odd peaks are −2.62 and +4.91 ppm, even peaks below .082 ppm. The large differential survives amplitude reduction approximately proportionally. Rates (`rates.csv`), pairs (`pairs.csv`).

All phase traces increase monotonically. Minimum carrier amplitudes relative to launch in the scoring window exceed 2.46, 6.13 and 2.81. Sampled every 100, minimum energies inside R=100 divided by initial total energy are .782, .587 and .807. Minimum carrier fractions are .792, .619 and .816 using the integrated Fourier displacement squared plus velocity squared divided by m². For energy we subtract the analytic free field first and evaluate the isolated-field energy, a localization diagnostic with no conservation guarantee under interaction. Downsampling quiet inversion to integer times changes pair rates by under .082 ppm on all eligible intervals. Neutral-only wave errors stay below .000047 ppm in field units. Localization (`local.csv`), vacuum (`blank.csv`).

## Longer run

The [extension](late.md) at h1 dt.1 enlarged the radius from 9600 to 17600, recorded phases every .5 and reproduced the original pair peaks within .003 ppm. From 13000 to 16000 equal-width k2−k1 means were +5.12 and +9.45 ppm, with peaks +51.53 and +60.88. Matched mW peaks were +6.64 and −7.31. Over 5000–16000, equal-width means were +2.92 and +10.58 while peaks reached +62.35 and +81.99. The two predictions about peak size and reduced long averages hold. Minimum R100 energy fractions in the late window were .783, .554 and .834. The even component reaches 43.6 ppm for equal width. This one-grid extension shows persistent variation through finite times and substantial sign dependence. It cannot establish a linear susceptibility or an asymptotic rate. Late pairs (`late_pairs.csv`), long pairs (`total_pairs.csv`), late diagnostics (`late_local.csv`).

Replay from here with `sh replay.sh full` followed by `sh late.sh full`. Omit full for scoring existing traces. Each launcher uses three local CPU workers. The extension began after 61 of 63 primary jobs had finished. This briefly exceeded the requested three-worker cap, with four workers directly observed.
