# R1159 · Three light-clock meshes give a consistent fourth-order signal

**Fourth-order interpolation predicts every measured inverse interval on the intermediate mesh to within .000255 ppm at speed .3 and .02981 ppm at .5.** Both pass the predeclared improvement over second-order interpolation and both original traces. This high accuracy concerns prediction of a numerical grid change. The clock's physical timing errors relative to the nominal path are larger.

## Measurements

Use the [speed-.3 protocol](protocol.md) and [speed-.5 extension](../fast/protocol.md). The new mesh has h=2/3, dt=.05, W=70, the light k=1 carrier and axial launch. Observe at ρ=10, z=vt. At rest and .3 the cylinder has R4800, Z±6000. At .5 the axial span is ±7000. Rest uses the same numerical law and isolated travel bound. At h=.5 the paired rest record at .5 is also extended to Z±7000. The [R1126](../../round1126/axial/report.md) and [R1141](../../round1141/space/report.md) discussions cover boundary assumptions. Positive chirality, no damping. Negative unwrapped carrier argument is converted to age using the stationary trace by monotone cubic interpolation. All integer pairs within 2000–8000 spanning the required nominal proper duration are tested.

| Speed | h | Lab slope | Matched slope | Whole inverse | Signed worst ≥1000 | Signed worst ≥3000 |
|---|---|---:|---:|---:|---:|---:|
| .3 | 1 | 38.077 | 3.241 | 3.626 | −17.710 | +7.683 |
| .3 | 2/3 | 38.357 | 3.520 | 3.901 | −17.626 | +8.029 |
| .3 | .5 | 38.405 | 3.567 | 3.947 | −17.612 | +8.087 |
| .5 | 1 | 163.932 | 7.029 | 4.934 | +35.579 | +14.391 |
| .5 | 2/3 | 170.234 | 13.329 | 10.978 | +45.074 | +21.832 |
| .5 | .5 | 171.301 | 14.395 | 11.997 | +46.709 | +23.098 |

Speed-.3 measurements (`order.log`) and speed-.5 measurements (`../fast/order.log`) in ppm. Lab uses the same lab range at rest. Matched evaluates rest at t/γ. The new clocks pass 21 of 21 late currents. Their median late E100 fractions are .82979 and .82341 versus .82475 at rest. Relative fundamental amplitude stays above 1.295 after 2000. All 12,263,628 and 11,744,281 primary interval comparisons meet the respective 50 and 150 ppm bounds.

## Held-out mesh

The first forecast (`forecast.log`) and second forecast (`../fast/forecast.log`) interpolate earlier coarse and fine unwrapped phases in h⁴ before inversion. Coarse weight is ((2/3)⁴−.5⁴)/(1−.5⁴). Both were saved before retrieving the corresponding moving records. Forecasts of −17.625737 at 6399–7449 and +45.102029 at 5845–7424 match the measured maximizing endpoints, with actual signed values −17.625656 and +45.073723 ppm.

| Speed | h⁴ error | h² error | Coarse alone | Fine alone | Observed interval order | Direction cosine |
|---|---:|---:|---:|---:|---:|---:|
| .3 | .000255 | .07291 | .54321 | .09170 | 3.99367 | .99999986 |
| .5 | .02980 | 1.28360 | 9.72056 | 1.66950 | 3.98217 | .99998487 |

Each error is a maximum over all eligible ≥1000 intervals in ppm, from the first (`holdout.log`) and second (`../fast/holdout.log`) comparisons. Effective order p solves the ratio of coarse-to-middle and middle-to-fine changes in interval RMS equal to (1−(2/3)ᵖ)/((2/3)ᵖ−.5ᵖ). Near-unit direction cosine confirms these two signed vectors are nearly proportional. Extrapolating ages using h⁴ on the two finest grids gives maxima 17.605 and 47.465 ppm. Time integration and clock preparation remain fixed.

The same nominal trajectory, nominal width and spacing sequence applied to the [k=2 clock](../../round1148/space/report.md) at .5 gives cosine .4525 and maximum interpolation error 113.79 ppm. This difference rules out a common mesh effect as a sufficient explanation. It does not separate carrier, binding, profile response, detector placement and stability.

## Verification

Independent interpolation agrees within 1.06×10⁻¹⁵, E100 within 1.43×10⁻¹³. See the first (`remote.log`) and second (`../fast/remote.log`) raw audits. Recompute via `sh replay.sh` in this folder and then in [fast](../fast). Both need NumPy, SciPy and the neighboring compact records. These tests concern one finite time interval, two supplied speeds and a homogeneous five-field restriction.
