# R547 · Opposite exterior waves retain most of the clock shift

With one B clock's exterior k=±1 amplitude reversed and the other's intact, the late shift on A averaged **−.59916 ppm** over five common internal translations. Exact cancellation of the two inputs at the midpoint would suggest using the both-zero comparison, +.35204 ppm. Adding the separate powers using the average of R544/R540 equal-sign shifts gives −.65177 ppm. The independent projected calculation including odd spatial modes gave −.57544 ppm. The observed shift lies much closer to the latter two predictions.

## Timing

All rows use the original h2 dt=.05 D260 BAB preparation with inner A and two identically oriented reversed B sources, except for the exterior k1 intervention. Residuals subtract the incoming neutral wave on R88, kinematic contribution and uniform calibration between t900 and t1100. The timing spread is an SD across five settings.

| Readout | Mean ppm | SD ppm | Mean error vs projection | Centered RMS error |
|---|---:|---:|---:|---:|
| Intensity centroid | −.599158 | .021991 | −.023720 | .001252 |
| Fixed origin | −.599424 | .022000 | −.023985 | .001256 |

Both comparisons pass. The projection uses the fixed origin. At the centroid the centered RMS difference from the both-zero pattern is .000089 ppm. The much larger linear translation response seen with equal signs in R544 cancels. Reversing the spatial assignment at j=0 preserved the scalar score within 2×10⁻⁹ ppm and negated the displacement within 2×10⁻¹². The zero control repeated within 3×10⁻¹² ppm. Shell differentiation and angular quadrature controls move the estimate by at most .000119 ppm.

## Interaction between the two waves

Let L,R be the two exterior amplitudes. Exchange symmetry motivates a quadratic response Z + F(L+R)/2 + P(L²+R²)/2 + C LR. The both-zero, equal signs ±1 and opposite signs determine the four coefficients exactly. This decomposition requires further tests to establish transfer to unequal magnitudes. It uses common internal translations, identical source shapes, matched separation and launch time, and reflection-symmetric source placement in the axisymmetric solver. The independent CPU projection propagates the B emitters separately and solves a nonlinear receiver response with the incoming fields superposed, finite overlap radius 140 and harmonics through degree 8. Its approximation assumes that feedback from A and the other B is captured sufficiently by the chosen source histories.

| R88 orbit mean in ppm | Z | F | P | C |
|---|---:|---:|---:|---:|
| Fixed | .352037 | −.108947 | −.977632 | −.026171 |
| Centroid | .352037 | −.108947 | −.977499 | −.026304 |
| Projection, fixed | .358449 | −.111506 | −.960199 | −.026312 |

The fixed comparison gives C/P = 2.68%, versus the projected 2.74%. The preregistered contrast, opposite-minus-equal even shift divided by the equal even shift magnitude, is 5.24% at the centroid, ranging 4.79–5.24% over shells 80, 88 and 96. This contrast counts the sign flip twice. The projection's good orbit-mean cross coefficient hides excess dependence on j, with SD .000577 vs measured .000062 ppm at the fixed origin.

## Motion and angular shape

The 40-unit intensity centroid reaches .001254 in displacement and .000131 in estimated speed, both at the time boundary for the largest cases. The projected displacement and speed have relative RMS errors 6.14% and .54% over all times. The centroid has a prominent oscillation near angular frequency .378. Extra smoothing reduces apparent velocity strongly. This makes a rigid-body recoil interpretation unreliable. Centroid timing differs from fixed timing by at most .000300 ppm including kinetic and shell changes.

On fixed spheres r20,40 across t400…1080, the projected complex angular ratios have RMS errors 3.58%, .690% and .981% relative to prediction for degrees 1, 2 and 3. The quadrupole passes its 2% target. A velocity-based boost of the observation sphere alters the dipole by 6.49 times its fixed RMS, so the agreement is specific to the fixed frame. The quadrupole changes by only .00071%. Under spatial reflection, the odd degrees reverse and even degrees agree within 2×10⁻¹².

See protocol.md, predictions.csv, score.py, summary.txt, split.py, split.txt and centroid.txt. The angular replay saves both fixed and centroid readouts. A separate fixed.py replay records the incoming shell around the origin. Initial source data and executables match R544, with compact output retained here. Geometry's independent forecast files are under ../tide.

## Unequal-amplitude validation

The follow-up in transfer/ used the measured Z,F,P,C at each j to forecast two unseen amplitude pairs. Predictions and thresholds were saved before launch. No coefficient changed. Orbit-mean shifts and RMS errors below use the centroid at R88.

| (L,R) | Measured ppm | Empirical ppm | Empirical RMS error | Projection ppm | Projection centered error |
|---|---:|---:|---:|---:|---:|
| (1,0) | −.191194 | −.191186 | .000055 | −.177279 | .002009 |
| (.5,−1) | −.218513 | −.218511 | .000019 | −.200554 | .000926 |

Both empirical errors are far below the registered .005 ppm threshold. Removing C while holding P fixed increases the unequal prediction error to .013150 ppm. For (1,0), LR vanishes. The independent projection forecasts fixed-center timing. Movement was measured in both new cases, with a centroid shell only, so the comparison is approximate. The numerical difference from changing shell derivative step alone can reach .000021 ppm. The tiny empirical residuals describe transfer on this grid.

The first-order trajectory rule **failed** its 10% test. The prediction x_opp(R−L)/2 gave 94.6% and 112.1% relative position errors and 35.0% and 18.6% speed errors. The independent projected solution gave .99% and 2.67% position errors and .58% and .71% speed errors. The missing empirical term is consistent with antisymmetry at second order. Subtracting the first-order prediction gives the unequal-to-one-sided position ratio −.75000087 by least squares, with −.75 expected for a term proportional to R²−L². A post hoc prediction using that ratio and the observed one-sided residual reproduces the unequal position and speed traces to .003% and .040% RMS, respectively. This extension needs fresh validation. It tracks an intensity centroid, whose shift can include wave interference. A permanent momentum transfer cannot be inferred from this measurement.

See transfer/protocol.md, forecast.py, predictions.txt, scores.csv, summary.txt, projection.txt and antisym.txt inside transfer/. The archived a=1 input leaves the original exterior intact. The a=0 control only suppresses the designated exterior component beyond the taper.
