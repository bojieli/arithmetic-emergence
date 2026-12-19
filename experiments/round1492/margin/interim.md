# A short correct match can have little numerical margin

On h=1, dt=.125 all 160 checks of assignment and nearest-neighbor errors agreed with R1491. The largest constructed swap residual was 1.76×10⁻¹⁵ or less. Taking the smaller margin of the two side shells, the high-noise results were

| End time | Median sufficient bound / η | Median swap upper bound / η | Above η | Above 2η |
|---|---:|---:|---:|---:|
| 4 | .578 | 1.317 | 0/8 | 0/8 |
| 16 | 1.494 | 3.647 | 8/8 | 1/8 |
| 64 | 2.849 | 6.982 | 8/8 | 8/8 |
| 300 | 3.385 | 8.300 | 8/8 | 8/8 |
| 1200 | 3.203 | 7.853 | 8/8 | 8/8 |

At low noise all eight exceeded 2η in every window. A bound below η leaves the question open. Above 2η, the measured optimum remains optimal under replacement of all measurement errors within the same budget, conditional on unchanged underlying traces. This numerical result covers the centered radial assignment alone. It neither certifies the subsequent forecast nor establishes a theorem about different preparations.

Sections 1 and 2 suggest checking this result on the refined grids. Reducing radial spacing changes the similarity of corresponding shell traces while leaving the noise level fixed. Preserve all five intervals to test whether the decline from 300 to 1200 repeats.
