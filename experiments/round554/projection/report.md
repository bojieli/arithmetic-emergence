# R554 · Inferring one unknown exterior mode

In a blind numerical trial, a calibrated shape measurement predicted the hidden common complex amplitude to 0.000056 and the hidden mean timing to 0.000073 ppm. Five repeatable relative translations of the two sources against the clock were essential to this level of accuracy. The single fixed-translation template missed both protocol targets. The experiment measures a specific preparation dependence, with no evidence yet for a universal clock correction.

## Matched geometry

R550 defines the complex multiplier a applied only to the exterior internal k1 field and momentum before reversing both B clocks at ±260. The central A clock was left unchanged. The taper begins at radius 100 and ends at 160 around each B. Use h=2, dt=.05, t=900…1100 for the R88 timing mean, and t=400…1080, r=20,40 for the fixed-origin complex k2 Legendre shape ratio s=ℓ2/ℓ0. All timings are matched residuals in ppm. Here j denotes a common counter translation of both sources relative to A in the five-cycle. Each j is a separate physical preparation.

For H denoting Fourier coefficient 1 across j, set d=H[(s₊−s₋)/2] and b=H[s−s₀]. The estimator is the complex conjugate of d†b/(d†d). Reversal accounts for the conjugation. A centered timing-only estimator uses exactly the same rule on y in place of s. Estimate the signed mean nuisance as

    Bx Re(a) + By Im(a) + Q |a|².

For the empirical templates the coefficients are −.10894721, −.03217125, −1.00380307 derived from the four calibration means at a=0,±1,i. The zero mean is +.35203738. Timing is dominated by power at large amplitudes. The alternative CPU model uses the r140 projection of R544 and R550. Its coefficients are −.111506, −.029654, −.986511 and its zero is +.358449. No timing mean from the test was used in inversion. The secondary j0 estimator fits the real and imaginary responses to the single j0 shape. In this case the test still requires a shift-averaged timing mean to apply the correction.

## Blind trial

The sealed draw in ../compact yielded a=.08473693−.97114582i, mean −.57986820 and nuisance −.93190558. Agreement with the hidden mean is a test separate from estimating the interval between that mean and zero preparation. The latter comparison uses the true axial zero as reference throughout.

| Input and template | Complex error | Forecast mean | Measured mean minus predicted nuisance | Error vs zero |
|---|---:|---:|---:|---:|
| Shape, empirical | .000056 | −.579941 | +.352110 | +.000073 |
| Timing, empirical | .000062 | −.579917 | +.352087 | +.000049 |
| Single j0, empirical | .025009 | −.534417 | +.306587 | −.045451 |
| Shape, CPU | .009433 | −.577763 | +.356343 | +.004306 |
| Timing, CPU | .005609 | −.570371 | +.348951 | −.003086 |
| Single j0, CPU | .125133 | −.336925 | +.115506 | −.236532 |

As a retrospective check, replace each zero calibration by interpolation from a=1,−1,.5 with weights −1/2,1/6,4/3. The empirical shape reconstruction now misses the hidden mean by .000589 ppm and the true zero after subtraction by .000591. Calibration still requires controlled variation of the source launch.

## Further checks

The prior axial .5 case has shape-based amplitude error .000188 and corrected timing error .000014 ppm. In fresh CPU .36+.48i and .6−.8i trials, shape amplitude errors are .000187 and .000043, with corrected timing errors .000113 and .000229 ppm. Unequal sources defeat this common estimator. For the measured pair (i,1), centered timing recovers the common component (i+1)/2 to .000112, yet leaves −.476 ppm of additional power. For the projected pair (−1,1), the shape estimate has modulus .000008 while the residual bias is −.934 ppm. R558 tests a separate odd spatial harmonic.

With independent isotropic complex Gaussian noise of RMS σ per raw shape point, the estimator's complex RMS noise is σ/(√5 ‖d‖) ≈ 360σ. Independent real Gaussian timing noise has gain 2.309 per ppm. Propagating this Gaussian through the power term with 100,000 draws, shape noise 10⁻⁵ or 10⁻⁴ yields correction RMS .00494 or .0494 ppm. Timing noise .001 or .01 ppm gives .00316 or .0315 ppm. These cases assume exact calibration. Correlation in time, systematic errors, or template mismatch can overwhelm averaging.

## Counterfactual controls

At the receiver, change the injected fields and compensating forces together while retaining the full B histories. The neutral control averages over both internal cycles. The other removes only k1 in the translated cycle.

| CPU launch | All channels | Remove k1 | Neutral only |
|---|---:|---:|---:|
| .36+.48i | −.050931 | +.392761 | +.393575 |
| .6−.8i | −.671091 | +.383137 | +.383888 |

Even after removing k1 at the receiver the means differ from the projected exterior-zero launch by +.034313 and +.024688 ppm. Neutral memory of the source evolution survives projection. The launch with a=0 retains interior k1 and subsequent emissions. These interventions answer different questions. Only the original family extrapolation has a separately preparable calibration target. Neither the field-channel intervention nor subtraction from the final recorded phase establishes a wave-free clock at the original Cauchy state. The angular data also assume access to internal field components and a fixed spatial frame. A detector made of the same matter has yet to be supplied.

## Replay

Use ../../round408/clocks/.venv/bin/python. Verify method.sha256 and forecast.sha256 with shasum -a 256 -c. Run invert.py for the sealed forecast, then validate.py after reveal. The latter reads the original scoring files from ../compact, including sealed.json. The axial experiment checks the commitment and scorer in ../compact/verify.py. To regenerate the fresh CPU trials run bash run.sh, then ablate.py once per amplitude with .36+.48j or .6-.8j as argument. The R544 and R550 templates plus baseline.npz are prerequisites. validation.txt includes detailed estimates and the noise calculation.
