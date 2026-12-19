# R543 • A common pulse shape reduces the relative clock error

The question is whether the finite fractional timing error in [R519](../../round519/quiet/speed/report.md) can be reduced by changing only the timing and strength of the applied gradient. This keeps the laboratory time, stationary twin, spatial taper, calibrated force per profile, initial data and rule for the potential zero fixed. The trip lasts 1350 including 120 after release. All four profiles contributed to the design. The direct axial tests are independent of the radial model, while the four profiles themselves form the training set.

## Constructing the drive

Use 13 overlapping sine-squared acceleration pulses of duration 180. Their strengths satisfy zero net impulse and zero first time moment. This guarantees return of the programmed potential zero. Return of the field configuration still needs testing. The full list (`forecast.txt`) has a main positive pulse at 0 and a negative pulse of strength −1.572 at 525, with earlier deceleration starting at 450. A weaker positive correction at 600 and a negative one at 700 modulate the reversal. The final pulse has strength +1.084 at 1050. Multiplying by the prescribed nominal speed gives the programmed velocity increment for each pulse. The force calibration includes the original relativistic momentum factor.

The two linear constraints on pulse areas leave 11 independent directions. At each time the radial calculation gives a first-order position and a quadratic phase discrepancy. Thus 11 unit drives and 55 pairwise sums per state determine the response to any superposition at this order. A cross term is one half of the pair response minus half the sum of the individual responses. This lets the optimizer use the actual clock response to the whole waveform, including interference across separated pulses. The [protocol](protocol.md) describes all selection stages.

The first minimax search lowered the worst forecast from 8.84% to 6.28% while raising D from 5.43% to 6.28%. To improve all four, we tested two additional objectives before launching the direct validation. Weighting each profile by its baseline gave 6.69% worst. Requiring a tighter bound on D gave 6.44% and kept all four improved. We selected this last waveform. Some of the 12 starting points per objective reached the iteration limit. These local optima give feasible examples, with no proof of a minimum. The selected run converged. Direct radial integration of this waveform confirmed the quadratic reconstruction. With h=.5 and dt=.025, the peak forecasts changed by up to .17 percentage point.

## Independent axial results

**The worst estimated low-speed timing discrepancy fell by 27.1%, from 8.84% to 6.44% of path lag.** All four improved. The comparison plot (`drive.svg`) shows the waveform and peak phase errors. These are maxima over all measured times of the absolute moving-clock discrepancy divided by the final path lag. We extrapolated the normalized histories linearly in speed squared from .008 and .016 before taking maxima, exactly as in R519. The estimate is for a fixed spatial and temporal mesh.

| Clock | Baseline | Radial prediction | Finer radial prediction | New axial result | Reduction |
|---|---:|---:|---:|---:|---:|
| A | 7.048% | 5.852% | 5.889% | 5.814% | 17.5% |
| B | 8.838% | 6.441% | 6.463% | 6.443% | 27.1% |
| C | 8.226% | 6.283% | 6.114% | 6.176% | 24.9% |
| D | 5.334% | 4.766% | 4.830% | 4.759% | 10.8% |

The predicted normalized E150 phase histories agree with the extrapolated fields within .070 percentage point RMS. At .016 the observed peak discrepancies are 5.75%, 6.48%, 6.24% and 4.73%. At both tested speeds, all four meet the return and timing criteria on all three paths. The largest last-60 E150 offset is .00184 RMS and largest residual speed .000036. Relative to the original pulses, the measured E150 maximum speed rises by 1.2–1.6%, peak acceleration falls 20.0%, maximum separation falls 2.8% and the path lag falls 4.7%. Both velocity and acceleration are measured with a 41-sample cubic Savitzky–Golay filter. The peak prescribed acceleration falls from .00035556 to .00028463 at nominal .016. The programmed speed peaks at .016318.

**Tradeoffs matter.** D's full-history RMS discrepancy rises from 1.82% to 2.09% even as its peak falls. Its peak improvement on E100 is only 2.5%. At .016 the new E150 endpoint errors are −1.31%, +3.49%, +1.10%, −1.76%. B and D have larger absolute endpoint errors than before. The timing benefit refers to a minimax objective over the trip. More control authority, different objectives, families or mesh refinements could alter it. This does not establish a universal accuracy floor.

## Faster return

C and D were also tested at .032. An odd cubic extrapolated from the two slower measured histories predicted (`prediction.txt`) return offsets .01427 and .01238 RMS. The observed offsets (`reach.txt`) were .01407 and .01221, larger than R519's .01168 and .01053. C and D therefore fail the .01 return bound on all measured paths. Their E150 moving timing discrepancies remain 6.45% and 4.75%. This distinction suggests that further control design should explicitly include third-order trajectory response when wider separation matters.

See direct results (`data.csv`), extrapolations (`extrapolation.csv`), radial search (`pick.log`) and [reproduction](README.md).
