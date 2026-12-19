# Does the scalar background explain the timing discrepancy?

**Including the local scalar background improves one comparison and worsens another.** For the unchanged launch amplitude, whole-interval errors decrease in absolute value at both speeds, as predicted. In every such case the worst long-interval error increases. For two width-adjusted preparations, however, the scalar estimate is within 500 ppm on every long interval at both speeds. The result depends on how the object is prepared and how its own field is counted.

## Test

Use the [R1106 receiver](../../round1106/age/report.md) and the same preset paths in [R1103](../../round1103/moving/report.md) and [R1107](../../round1107/strain/protocol.md). Each curve is sampled once per simulation unit from 0 to 8000 at transverse radius ten and z=vt. Replace the accumulated reference age for rest and moving streams by the integral of ρ√(1−v²) with trapezoidal quadrature. Invert rest phase to rest age and evaluate on moving phase. No parameters are fitted to moving data. Compare every pair of retained endpoints in 2000–8000 at least 1000 target time units apart. The set of intervals shifts slightly when the target changes.

[Protocol](protocol.md) uses the mean field r = 1+mean u for the first approximation and √(r²+2|q₁|²) for the second. In the five-cycle restriction the exact magnitude is √(r²+2|q₁|²+2|q₂|²), by Parseval. The original sensor stored the complex fundamental q₁ and r but omitted q₂. The second estimate is a pointwise lower bound for this magnitude. It is not an upper bound for timing error. These are readings within the core and include its own field, whereas a freely falling small probe is normally modeled using an external background.

| Speed | Preparation | Worst kinematic | Worst mean | Worst partial magnitude |
|---|---|---:|---:|---:|
| .2 | Unadjusted, primary | 1394 | 2705 | 2609 |
| .2 | Unadjusted, symmetric | 1644 | 2666 | 2568 |
| .2 | Amplitude, symmetric | 626 | 616 | 594 |
| .2 | Isotropic width | 508 | 166 | 159 |
| .2 | Axial width | 508 | 165 | 158 |
| .3 | Unadjusted | 3180 | 5521 | 5323 |
| .3 | Amplitude | 398 | 1431 | 1378 |
| .3 | Isotropic width | 186 | 406 | 389 |
| .3 | Axial width | 200 | 402 | 385 |

All values in ppm. The striking change at .3 on the amplitude-adjusted launch is more than a calibration issue. Nested phase intervals force an error of at least 704 ppm with the mean or 678 ppm with the partial magnitude for every common nondecreasing scalar phase calibration with the same phase origin. See the integer time indices in the data (`measure.csv`). The free control gives 11 ppm in all three variants. There is no conformal gravity in the free control. The graph, detector position and prescribed trajectory remain assumptions.

Run `../../round408/clocks/.venv/bin/python measure.py` here for all 48 rows. Modes 0, 1 and 2 refer to kinematic, mean and partial magnitude. The first two spatial checks on the original .2 launch and the halved step show the same discrepancy. A full five-mode readout and a boundary-isolated test are needed before interpreting the width comparison.

## Isolated .2 results

The [new data](../../round1109/isolation/report.md) meet the [predictions](exact.md). The unmodified moving launch gave 1,410 ppm kinematically and 2,651 using the mean. The amplitude change gave 243 and 628. Axial contraction gave **13.53 ppm kinematically**, 190.09 with the mean, 182.04 with partial magnitude and 182.01 with all modes. Reconstructing all five components directly reproduces the Fourier magnitude within 10⁻¹³. The two rest acquisitions differ by at most 1.14 × 10⁻¹⁴ on common fields. See the window endpoints and lower bounds (`isolated.log`).

The additional scalar weight worsens worst timing error for each of these isolated examples. The missing second harmonic accounts for only .03 ppm of the axial difference. The successful scalar prediction of boundary contamination in [R1113](../../round1113/shared/report.md) concerns a different operation. It corrects the excess from external reflections in the rest reference. Weighting proper time by the total local field also counts the clock's own field. The data distinguish those procedures. A test with an independently varied external source is needed to measure gravitational redshift.

## Isolated .3 results

The [forecasts](speed3.md) held on all three moving histories. Worst errors in ppm from [speed3.py](speed3.py) are tabulated in speed3.log (`speed3.log`). Full magnitude changes the partial estimate by at most .43 ppm. Kinematic, partial and complete scores were respectively 3085.65, 5294.29 and 5293.87 unchanged, 573.53, 1405.01 and 1404.88 after reducing amplitude, and 29.44, 410.00 and 409.94 after axial contraction. This reinforces the need to separate externally induced rate changes from the local self-field. [R1118](../../round1118/pulse/report.md) varies the incoming signal independently.
