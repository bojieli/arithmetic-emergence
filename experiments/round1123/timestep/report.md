# R1123 · Speed-.3 axial timing at half the time step

**The maximum inverse clock error fell from 29.44 to 17.71 ppm.** The worst interval changed location and sign, as anticipated by the free dispersion model. Over all 12,263,628 eligible intervals the maximum change in signed error was 13.92 ppm. The [protocol](protocol.md) targets were all met.

This repeats [R1114](../../round1114/transfer/report.md)'s unforced, isolated axial launch and reference at the same h=1 in the same geometry. The shared R1114 CUDA solver uses dt=.05 here. All measurements on the nominal trajectory use ρ=10, z=vt with v=.3 or zero. We sampled every unit and compared every pair of integer endpoints from 2,000 through 8,000 with nominal proper duration ≥1,000. The clock maps unwrapped phase back to time using the corresponding measured rest curve.

| Case | Lab slope ppm | Age-matched slope ppm | Whole inverse ppm | Signed worst inverse ppm | Worst interval |
|---|---:|---:|---:|---:|---|
| dt=.1 | +47.865 | +13.375 | +14.267 | +29.439 | 5,306–6,699 |
| dt=.05 free-model forecast | +36.435 | +1.943 | +2.973 | −24.165 | 6,399–7,457 |
| dt=.05 measured | +38.077 | +3.241 | +3.626 | −17.710 | 6,399–7,449 |
| Extrapolated phases | +34.814 | −.137 | +.080 | −19.758 | 6,440–7,490 |

The lab slope compares linear regressions at the same lab times. The age slope uses the rest phase at corresponding proper age. The original coarse worst window measures +17.088 ppm at the fine step. The fine worst interval had been −11.697 ppm on the coarse grid. The new maximum is 7.683 ppm at a 3,000-unit minimum duration. The fine simulations retained 82.48% of launch energy locally at rest and 82.98% in motion. Both passed 21 of 21 current reads. Full second harmonic reconstruction changed RMS field magnitude by at most 3.5 × 10⁻⁶.

## Accuracy and limits

The [R1116 free model](../../round1116/timestep/free_methods.md) predicts the discrete phase changes separately at rest and in motion. We added those free phase differences to the coarse interacting traces. The worst discrepancy in interval error between the forecast (`forecast.log`) and observation is 7.82 ppm. The measured lab slope dropped by 9.788 ppm against the predicted 11.430 ppm. Even when phase errors largely cancel, the maximum over short intervals remains more sensitive than a single endpoint measurement.

Pointwise Richardson extrapolation assumes leading quadratic time error. Extrapolating inverse ages directly instead changes any interval by at most .030 ppm. A naive extrapolation of maximum magnitudes alone gives 13.80 ppm and loses the switch in maximizing intervals. Two steps leave the actual order uncertain and do not test spatial convergence. The extrapolated whole-interval .080 ppm estimate is especially sensitive to those unresolved effects.

The first scoring script inherited the .2 pass labels in its summary. [The original](prescore.py) and [corrected version](score.py) differ only in the printed Boolean thresholds, now matching the already frozen speed-.3 criteria of 8–14 ppm slope decrease, worst under 50 ppm and interval changes under 35 ppm. None of the error estimates changed.

## Reproduction

Run bash replay.sh here with NumPy and SciPy. [R1114 methods](../../round1114/transfer/methods.md) give the trajectory procedure. The deployment's original GPU list was cloudml2 devices 1 and 2. The replay reads the R1114 coarse samples and R1116 free spectral arrays. The two full modes files contain both displacement and velocity coefficients for reconstructing the five local fields.

Measurements (`results.log`) · Forecast discrepancy (`error.log`) · Validation (`validation.log`) · Data (`compact`)
