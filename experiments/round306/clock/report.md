# What survived the held-out clock tests?

This archive describes an earlier protocol in which the boosted preparation assumes Lorentz transformations. It stopped after the active cases already running when the project switched to ordinary interactions. The independent profile-transfer experiment did not launch. Its protocol and scripts remain in profiles. An initial A-only software check in that folder has no comparative value. The separate R346/collision experiment now tests clocks set in motion by an incident field.

## Coverage

The completed d6 L36 packet set consists of one matched rest and eleven moving labels. All six boost labels ran. The .425 translation is missing. At d8 L26 the rest, boosts .35, .20, .275 and −.20 and translations .35, .20 and .275 ran. No other primary active panels were acquired. A free spectral control was computed for the full planned matrix before the change of direction. The d4 L50 two-case comparison found exactly matching projected fields and sphere fractions within 3.34×10⁻¹⁶ using two different sphere algorithms.

Each completed moving field was measured at nine transverse and axial offsets. All 162 blind pilots identified the expected residue modulo five. Rotation by an unknown constant detector phase left the selected outcomes unchanged and the largest numerical deviation was 1.22×10⁻¹³. Total charge drift was below 5.56×10⁻¹⁵. Across the primary boosted centered trials the minimum paired fraction exceeded .5550.

| Preparation | Centered passes | Nine poses using central rest | Nine poses using colocated rest |
|---|---:|---:|---:|
| d6 L36 boost | 6/6 | 53/54 | 54/54 |
| d6 L36 translation | 0/5 | 0/45 | 0/45 |
| d8 L26 boost | 4/4 | 36/36 | 36/36 |
| d8 L26 translation | 0/3 | 0/27 | 0/27 |

The repeated positions and opposite velocity signs do not represent independent replications. A fixed XY sensor admitted only 24/54 and 16/36 boost endpoints. In contrast, the single-site version and a different route did as well as the template bank on endpoint timing. The withheld d4 L60 free reference admitted 14/45 and 15/27 translated endpoints while rejecting most boosted endpoints. This is a severe calibration-transfer failure. It cannot be repaired by knowing the selected counter residue.

## Timing, derivatives and forecast

The held-out d6 .125 boost produced a centered ratio of 1.000326. It met the relative criterion only 57 times out of 99. The same record passed the three-component phase derivative check at 15 of 100 samples using the primary stencil and 14 with phase-aligned differences. The .425 boost gave 1.007128, 99/99 and both derivative checks 100/100. At d8 L26 the .35 boost gave 1.003197 and 98/99. Its phase covector passed 58/100 and 57/100. The .275 result had a ratio of 1.011728 with 48/99 and 9/100 derivative passes for either stencil.

The [free forecast](linear/forecast.md) was frozen before four more d6 labels and all seven d8 moving labels completed, while the d6 .125 case was in progress. The centered active and free endpoint ratios differed by at most 5.52×10⁻⁶ for boosts and 2.56×10⁻⁵ for translations, with identical counts on the eleven held-out records. The proposed d8 .125 case never ran. The free predictions cover timing only. [An acoustic-weight intervention](linear/summary.md) identifies an important discretization effect. Residual finite-volume effects and the assumed launch remain substantial.

## Replay

In portabled6L36 and portabled8L26 run `sh replay.sh` for the primary center, a one-step Y displacement and the far detector. Each package is self-contained, verifies its inputs and reproduces all retained timing and calibration choices exactly. The full nine-pose replay uses `sh panel.sh d6L36 d8L26` in this directory with the R209 sibling study. In linear/portable, `sh replay.sh` reproduces the earlier free acoustic-control matrix. The original acquisition scripts were bound to specific devices and deadlines. They are not part of offline analysis.
