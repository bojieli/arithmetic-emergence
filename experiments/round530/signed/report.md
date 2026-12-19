# R530 — A persistent difference between the two readouts

All eight new ±.0025 launches finished. The paired discrepancy persists after halving the disturbance. Each sign independently meets the 2% rate test. The primary forecast of individual periods fails at rest. The secondary forecast using a zero-disturbance rest history passes.

| Test across both starts and both detectors | Mixed | Uniform | Target |
|---|---:|---:|---:|
| Worst absolute discrepancy of paired period forecast | .108% | .168% | <1% |
| Worst signed-history period forecast error, primary | 2.639% | 3.072% | <2% |
| Same, quadratic rest interpolation | .044% | .203% | <2% |
| Worst signed-history kinematic error | .242% | 1.823% | <2% |
| Paired rate excess over kinematic prediction | 4.12–5.01% | 3.90–4.49% | diagnostic |

Both forecasts use the same quadratic interpolation on kicks. Its largest individual error is .010%. The linear rest interpolant retains the common even error of the original pair when halving the odd difference. The secondary forecast uses the zero case to correct it. Both forecasts predict the same paired periods, since a constant rescaling of the difference leaves the period fit invariant. Therefore the paired forecast alone tests stability under shrinking the disturbance. It cannot establish the cause. All period groups passed the duration and stability cuts, with a minimum 2.038 cycles and maximum spread 1.354%. Signed carrier errors ranged from −105 to −49 ppm of the rest rate.

For the mixed launch over 200–2050 the peak moving periods are 781.62 and 794.00 and the difference period is 750.00. In R526 the separation between the two fitted periods was 24.82, here it is 12.38. Even a derivative of a single oscillation A(e) cos[ω(e)t+φ(e)] contains both a cosine and a sine multiplied by φ′+tω′. The fitted period of that derivative can differ from the individual limits. Shrinking the perturbation cannot in general remove the shift. [R536](../../round536/size/protocol.md) changes which disturbance is applied.

Reproduce locally with the R408 Python environment. Use predict.py, quadratic.py, score.py. Primary (`predictions.txt`) and secondary (`quadratic.txt`) predictions were frozen before measuring these records. Scores (`results.txt`) and per-trace fits (`scores.csv`) use the original arithmetic interaction in the 125-component axial sector and the same prescribed common wave operator. Kinematic rates are comparisons with the measured speed. No universal clock follows from the selection of these two orientations.
