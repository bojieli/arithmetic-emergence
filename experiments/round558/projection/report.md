# R558 · Recovering two unequal incident waves

A hidden pair of complex source multipliers was recovered using the odd dipole and even quadrupole of a local field together. The calibrated mean shift agreed within .000022 ppm. A timing estimator imposing equal multipliers missed by .47236 ppm. This gives a way to remove a specific preparation effect in the matched geometry. The inversion assumes known propagation and calibration, and requires five repeatable source preparations.

## Method

R554 defines the simulated clock A between two B sources at distance 260, shift order j=0,1,2,−2,−1, matched timing y at R88 and complex angular ratios. R558 draws independent complex multipliers L,R on the left and right before reversal of the same exterior internal k1 sector. Write u=(R+L)/2 and v=(R−L)/2. Reversing the axis leaves u unchanged and negates v. Timing cannot determine orientation on its own by reflection.

For all five j measure s=W₂/W₀ and d=W₁/W₀ in the positive k2 channel at fixed r=20,40 and t=400…1080. Take translation Fourier harmonic 1 across j. As in R554 the even template is half the difference between s at common +1 and −1, and its zero reference is the measured common taper. For the odd template use d for the R547 opposite pair (−1,1), with zero reference by reflection. The conjugate of the complex least-squares projection against each template yields u,v. Then L=u−v and R=u+v. Thus direction comes from the sign of a spatial observable and the choice of spatial axis. No timing information enters the primary shape projections.

Adopt the approximate model for mean timing

    y = c + Bx Re(u) + By Im(u) + Q |u|² + D |v|².

For the empirical model c=+.35203738 ppm, Bx=−.10894721, By=−.03217125 and Q=−1.00380307 from R554, D=−.95119580 from R547 opposite minus zero. The cross coefficient (Q−D)/2=−.02630364 agrees with the equivalent real contrast there by construction. Reflection forbids terms odd in v. Isotropic phase dependence of the quadratic terms is an extra hypothesis. One hidden draw gives a test at a new point, insufficient to establish the full function.

## Blind outcome

The committed actual left and right multipliers were −.288856−.738889i and +.692584+.272695i. The hidden measured mean was −.23029362 ppm, with +.35203738 as the independently measured exterior-zero reference. The columns give complex errors for oriented amplitudes, and measured mean minus predicted nuisance in the last column. Neither the raw mean nor any source value was supplied before freeze.

| Calibration and observable | L error | R error | Mean error, ppm | Corrected mean, ppm |
|---|---:|---:|---:|---:|
| Empirical shape | .000203 | .000142 | −.000022 | +.352059 |
| CPU shape | .003701 | .005804 | +.008779 | +.349669 |
| Empirical timing, v=0 | .704771 | .704671 | +.472362 | −.120325 |
| CPU timing, v=0 | .706200 | .703260 | +.476901 | −.118453 |

Both shape estimators meet the protocol thresholds. The independent r140 CPU template has c=+.358449, so mean error and corrected-baseline error differ. With the revealed exact amplitudes the empirical model predicts the mean to .00000125 ppm, while the CPU surrogate misses by .01555 ppm. Partial cancellation of timing and waveform errors improves this trial's CPU prediction. In earlier internal CPU checks at (1,0),(.5,−1),(i,1), mean errors were all below .00008 ppm.

For independent isotropic complex noise of RMS σ per shape observation, RMS gains are 360σ on u and 438σ on v. With independent noise across angular orders this yields 567σ per side. Correlations, uncertain internal phase, uncertain center and template mismatch may give substantially different errors. These data only show that the specified incident components can be estimated using fields and a known frame. They leave open whether a single preparation, a material detector, or altered profiles would suffice. The inferred exterior-zero preparation retains core waves and other emitted fields, as in R554.

## Reproduction

Use ../../round408/clocks/.venv/bin/python. Verify method.sha256 and forecast.sha256 with shasum -a 256 -c. Run dual.py for prediction.txt and replay.py for replay.txt. R554/projection/invert.py and earlier axial and projected calibration data are dependencies. ../compact/verify.py checks the source commitment, original raw data and forecasts.
