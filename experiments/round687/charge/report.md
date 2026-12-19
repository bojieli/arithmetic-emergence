# Spatial and temporal refinement of the finite-volume scalar balance

All four [R686 predictions](../../round686/charge/gates.md) passed for each of the three scored quantities. Halving the timestep reduced the remaining balance error fourfold. Changing spatial spacing from 4 to 2.5 reduced it by just .38 parts per million. This is opposite to the initial emphasis on spatial resolution in the R687 design.

All entries below are parts per million relative to the measured enclosed energy over 30–40k. Source excess is the sum of stress, endpoint and balance residual up to rounding.

| Preparation and spacing | Source excess | Stress | Endpoint | Residual | Gauss flux excess |
|---|---:|---:|---:|---:|---:|
| Selected h4 dt .25 | 5082.9 | 3911.0 | −50.9 | 1222.8 | 5098.5 |
| Selected h3.2 dt .25 | 5082.1 | 3911.0 | −51.5 | 1222.5 | 5097.9 |
| Selected h2.5 dt .25 | 5081.7 | 3911.0 | −51.8 | 1222.4 | 5097.6 |
| Selected h4 dt .125 | 4089.5 | 3850.6 | −66.7 | 305.7 | 4110.9 |
| Random 66514 h4 dt .25 | 5403.5 | 4006.0 | +55.0 | 1342.6 | 5386.0 |

The source and gradient are both within .55% of energy in every case. The random case changes both the boundary stress and the time dependence. The aperture does not collect the entire scalar tail. These differences alone cannot establish composition-dependent gravity. The absolute error of the predicted residual was at most 4.23 ppm. The unscored amplitude estimate missed by 5992 ppm in the random case, illustrating the limits of transferring the radial calculation.

Data and checks (`results.log`) · Forecast differences (`../../round686/charge/transfer.log`) · [Time-discrete analysis](../../round686/charge/discrete.md)
