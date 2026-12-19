# R1139 · The first harmonic at speed .5 with a smaller time step

The axially contracted k=1 Gaussian passes all 11,744,281 elapsed-age intervals at dt=.025 and h=1. The maximum error is **29.382 ppm** and the worst interval flips sign relative to dt=.05. Across matched endpoint pairs the largest change is 12.265 ppm and the RMS change is 9.710 ppm. The correlated intervals use the nominal detector path, integer endpoints in 2000…8000 and at least 1000 nominal proper units. Lab slopes, matched-age slopes and elapsed-time comparisons answer different questions.

| Step | Lab slope ppm | Matched slope ppm | Whole inverse ppm | Signed worst ppm | Endpoints | Worst absolute ≥3000 ppm |
|---|---:|---:|---:|---:|---|---:|
| .05 | +163.932 | +7.029 | +4.934 | +35.579 | 5845–7379 | 14.391 |
| .025 forecast | +153.223 | −3.682 | −5.762 | −32.739 | 4643–5800 | 14.572 |
| .025 measured | +154.259 | −2.651 | −4.535 | −29.382 | 4644–5800 | 12.924 |
| Extrapolated | +151.035 | −5.878 | −7.691 | −31.845 | 4644–5800 | 15.952 |

The free-wave transfer described in [method.md](method.md) predicted the sign and located the worst interval to within one time unit. The maximum error of the forecast on all intervals is 4.373 ppm, RMS 1.191 ppm. The extrapolated phases assume leading quadratic temporal error, using only two time steps. This estimate at fixed h gives no bound on spatial error.

At rest (R1135 static) and in motion the finer run retains 82.49% and 82.34% of initial energy inside radius 100 in the late median. Both pass 21/21 current readings, minimum relative scored amplitude exceeds 1.29 and all phase increments lie in (.345,.418) radians per sensor read. The independent remote reduction check agrees to 2.8×10⁻¹⁷ on the full Fourier sensor and 1.0×10⁻¹³ on E100. As in R1126, the cylinder extends to ±7000 for motion and ±6000 at rest, beyond the continuum travel estimate for relevant returns. Axisymmetry, the selected internal sector, launch contraction and the finite measurement horizon limit generality.

Use bash replay.sh. The baseline uses R1126 and R1123. The new arm uses R1135 stationary and R1139 moving data. The original forecast, refinement check and measurements are retained separately.
