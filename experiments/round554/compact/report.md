# R554 · Recovering an unknown common exterior amplitude

**A genuinely hidden input was recovered from five translations.** The wave-pattern estimate missed the complex amplitude by .000056 and the mean by .000073 ppm. A single j0 waveform missed by .0250 and .04545 ppm, failing its registered targets.

## Blind design

A remote OS random draw chose one common complex amplitude with uniform radius [.3,1.1] and uniform angle, plus a 256-bit nonce. commitment.txt was saved before the run. The experiment agent and inversion agent both withheld inspection of the input, raw trajectories and timing mean. Only blind.npz was transferred before freezing. It contained five centered timing residuals y in ppm and complex ratios s=W₂/W₀ over 681 times, two radii and five translations. The h2 dt=.05 D260 geometry matched R550. Both B sources used the same unknown multiplier on the exterior k=±1 component before reversal.

The projected inversion agent froze ../projection/method.sha256 and forecast.sha256, and the direct timing inversion froze prereg.sha256 and frozen.sha256. After reveal the commitment to sealed.json matched, and the local redaction replay reproduced y within 1.6×10⁻¹³ ppm and s within 5.3×10⁻¹⁸. See verification.txt.

## Results

The sealed input was 0.08473693184 − 0.97114581952i. The R88 mean was −.579868201 ppm, including a shift of −.931905577 ppm from the R540 a=0 preparation.

| Method | Absolute complex error | Signed mean error ppm |
|---|---:|---:|
| Direct least squares on centered timing | .00006394 | −.00011103 |
| Empirical angular harmonic | .00005600 | −.00007304 |
| Empirical timing harmonic | .00006178 | −.00004925 |
| Single j0 empirical waveform | .025009 | +.045451 |
| Projected angular harmonic | .009433 | +.002105 |
| Projected timing harmonic | .005609 | +.009497 |
| Single j0 projected waveform | .125133 | +.242943 |

The direct fit uses the two centered real response columns F and G from earlier ±1 and i runs and a known zero-preparation translation pattern Z. Its mean forecast includes Q|a|² from the real-sign calibration. The new run's mean does not enter the fit. The other agent's methods and CPU model are in ../projection.

## Identifiability and uncertainty

With one scalar timing and an unknown baseline, any amplitude in the prior annulus can be accommodated. Two settings constrain a strip. In the linear approximation and allowing .005 ppm RMS error plus the bounded centered quadratic term, strip half-widths range .0136–.0223. Three or more shifts give rank two for every subset here. The full centered design has singular values .61254 and .61248 ppm per unit amplitude.

For n selected shifts let σ be the least singular value of the centered two-column design and Qc the centered quadratic response. If all remaining centered model error has RMS ≤ε and |a|≤1.1, the deterministic amplitude error bound is √n (ε+1.21 RMS(Qc))/σ. This conditional bound assumes known calibration and fixed geometry.

| Shifts | Worst observed error across subsets | Worst bound with ε=.005 ppm |
|---:|---:|---:|
| 3 | .001057 | .04010 |
| 4 | .000481 | .02336 |
| 5 | .000064 | .01845 |

If the mean model residual is separately bounded by .005 ppm too, the five-setting propagated mean bound is .04355 ppm. Centered observations cannot bound an arbitrary unknown mean offset. The measured R80/R88/R96 means were −.52542/−.57987/−.62809 ppm. R88 quadrature and derivative changes affect the absolute scores by up to .000119 ppm. The very small empirical errors establish transfer within this calibrated family, with no guarantee across apertures, species or arbitrary wave histories.

Run verify.py locally with the round417 relational Python environment. It rechecks hashes, raw-to-blind replay, forecast accuracy, subset bounds and measurement controls without resampling the input.
