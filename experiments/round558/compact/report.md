# R558 · Two independently hidden source amplitudes

The even and odd wave patterns recovered both complex amplitudes with an absolute error below .00021. Timing alone recovered their half-sum accurately, but using that estimate for both sources missed the mean clock shift by **+.47236 ppm**. A signed spatial measurement supplied information about the difference of the amplitudes.

## Blind procedure

Each source received an independent exterior k=±1 complex multiplier drawn with uniform radius [.3,1.1] and uniform phase. A remote random draw and nonce were hashed before running the R554 D260 preparation at h2 dt=.05, with five common translations. Only blind.npz was initially retrieved. It held centered R88 timing from the centroid, plus the positive internal k=2 carrier's fixed-sphere complex spatial ratios d=W₁/W₀ and s=W₂/W₀ at r20/40 t400–1080. No source label or mean rate entered either inference.

Raw outputs and sealed.json were retrieved after checking the independent forecasts in frozen.sha256 and ../projection/forecast.sha256. The nonce commitment matched. Recomputing the blind measurements reproduced timing to 10⁻¹³ ppm and both ratios within 4×10⁻¹⁸. Run verify.py with the round417 relational Python environment for independent replay including the forecast hashes. See verification.txt.

## Hidden truth and measured errors

The left input was −.28885561−.73888904i and the right input .69258396+.27269494i. The measured R88 mean was −.23029362 ppm, a shift of −.58233100 ppm from the both-zero preparation. All approaches used prior calibrations.

| Frozen inference | Left error | Right error | Mean error ppm |
|---|---:|---:|---:|
| Empirical quadrupole and dipole | .000203 | .000142 | −.0000218 |
| Centered timing and empirical dipole | .000231 | .000116 | −.0000414 |
| Projected quadrupole and dipole | .003701 | .005804 | +.008779 |
| Empirical centered timing assuming equal sources | .704771 | .704671 | +.472362 |
| Projected centered timing assuming equal sources | .706200 | .703260 | +.476901 |

The three methods with a dipole pass both gates. The projected solver's mean error includes a shift of the zero-preparation baseline relative to the measured calibration. The direct timing and dipole method here and the fully empirical shape method share the same R547 dipole template, so their errors are correlated.

## Why the two observables matter

Let S=(R+L)/2 and D=(R−L)/2. Reflection preserves timing and the quadrupole and reverses the dipole. With no orientation, swapping L and R is indistinguishable from reflection. The two ordered inputs in this trial differ by 1.40944 in complex amplitude. Any method using only reflection-invariant observables incurs worst-case component error at least .70472 across these two assignments. The centered timing harmonic gave an estimate of S to .000065, yet the equal-input approximation dropped the contribution proportional to |D|².

In this directory the direct estimator fits S using two calibrated response columns on the five centered rates and estimates D from the dipole's translation harmonic 1. The latter is projected against the R547 opposite-sign template and conjugated to account for reversal before translation. The timing forecast is Z + F Re(S) + G Im(S) + QS |S|² + QD |D|². The odd template uses fixed spatial coordinates throughout. A velocity-derived boost would change the dipole, as R547 showed.

Under the radius prior, |S|²+|D|²≤1.21. Allowing .005 ppm RMS of unmodeled centered timing gives a conditional bound .01865 on the S error, including the small translation variations in QS and QD. The dipole harmonic template RMS is 2.76693×10⁻⁵. If the corresponding harmonic error has RMS ε, Cauchy–Schwarz bounds the D error by ε divided by that template RMS. Adding the S and D bounds gives the following sensitivity examples. Mean bounds additionally assume .005 ppm of unmodeled mean response.

| Dipole harmonic RMS error | Either amplitude bound | Mean bound ppm |
|---:|---:|---:|
| 10⁻⁷ | .02226 | .02387 |
| 10⁻⁶ | .05479 | .06871 |

These deterministic scenarios assume a known calibration. They are not confidence intervals. A posteriori the centered timing residual at the true amplitudes was .0000960 ppm RMS and the odd harmonic residual 4.88×10⁻⁹ RMS. The R80/R88/R96 means were −.19866/−.23029/−.26330 ppm. R88 quadrature or derivative control changes were below .000119 ppm. The displacement proxy peaked at .000679, with speed .0000945.

The test establishes transfer on one random pair with controlled geometry, repeatable common translations, known orientation and measured angular fields. It cannot identify two arbitrary radiation histories, a rate free of all source waves or a universal clock correction. A single scalar clock trace lacks the repeated measurements and directional data used here.
