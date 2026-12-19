# Three receivers exposed to the same initial W source

All eight additional P histories completed. Combining them with R766 and R767 gives the following inward accelerations in units of 10⁻⁶, calibrated age-rate losses in ppm and relative range of accelerations at h=.04 over 480–720, R36.

| D | W acceleration | M | P | range / mean | W age loss | M | P |
|---|---:|---:|---:|---:|---:|---:|---:|
|200|8.444|8.243|8.250|2.42%|3227.59|3203.73|3198.43|
|240|5.792|5.482|5.496|5.54%|2667.44|2644.11|2643.09|

The internally uniform P and mixed M profiles differ in acceleration by .09% and .25% at the two distances. Their calibrated age rates differ by 5.30 and 1.02 ppm. The largest age difference across all three is 29.16 ppm. All windows, apertures and meshes meet the [criteria](protocol.md). At h=.08 the age ranges are 25.59 and 83.52 ppm, with a change of ordering at D=200. Scores (`results.log`).

Only the initial right source is held identical. Its subsequent motion responds to the left receiver. R785 (`../../round785/clock/results.txt`) predicts differences from this interaction with a point model. Finite body effects, phase calibration and mesh sensitivity remain. The fixed tolerances support a common leading response but leave meaningful residuals. R791 repeats the comparison without layering.
