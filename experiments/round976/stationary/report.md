# R976 · Why stationary clocks gain age

**A second-order response of the extended body explains most of the stationary signal.** The opposed waves have zero free area at the center. Their quadrupole drives a second-order spherical response there. It supplies most of the late M and P gain. The R941 correction changes that gain appreciably and leaves a large residual. Both stages can be predicted from the unperturbed field equations.

## Forecast and measurement

The [protocol](protocol.md) uses the two R938 post-pulse windows. At analysis start W and M were complete and their rate results were known. P predictions were frozen (`freeze.sha256`) before accessing P observations. The following are half sums over opposite signs, in millionths of one simulation time unit since launch. Each cell gives model / measurement. R941 raw projects onto the launch direction. Corrected integrates dC/(1+g) with original species coefficients. Both use the corresponding isolated inverse as in R950. No post-pulse shift was subtracted.

| Clock | Window | Raw | Corrected | Corrected slope ppm |
|---|---|---:|---:|---:|
| W | 740–900 | 26.93 / 26.79 | 68.96 / 68.87 | .016 / .016 |
| W | 900–1072 | 9.38 / 9.22 | 70.65 / 70.62 | .010 / .010 |
| M | 740–900 | 523.25 / 525.14 | 347.47 / 348.92 | 1.100 / 1.106 |
| M | 900–1072 | 801.24 / 804.42 | 529.39 / 531.98 | 1.082 / 1.089 |
| P | 740–900 | 525.49 / 528.04 | 382.62 / 386.38 | 1.241 / 1.245 |
| P | 900–1072 | 846.57 / 851.17 | 559.86 / 563.62 | 1.216 / 1.215 |

Against the zero point prediction the six raw means have RMS 566.71 and corrected means 383.28. The respective model errors are 2.63 and 2.49. An independent overlap phase has error 2.62 against RMS 570.57. The odd signal is less accurate. For example, the first-window P raw odd age was −5370 versus −5315 predicted. Scores (`measured.txt`)

## Origin of the effect

Let F include the vacuum, with force ½F M[F²] for graph operator M. Expand the field in ε=.0031655 as F + ε Σ Uℓ Pℓ + ε²Y + …, where Y here denotes only the second-order spherical average. Evolve the isolated state and each first-order scattered wave driven by the exact free Legendre projection. For the pair of opposed steps only even degrees survive. Evolve Uℓ divided by r^ℓ with the corresponding radial Laplacian in 2ℓ+3 dimensions. In the linearized Y equation add the following to the force.

    Σℓ (½ F M[Uℓ²] + Uℓ M[F Uℓ]) / (2ℓ+1)

Orthogonality eliminates cross degrees. At the center, regularity leaves just the first-order monopole and Y. The higher modes contribute through Y even though they vanish locally to first order. The implementation uses h=.5, dt=.04 and degrees 0,2,4,6. It uses the same folded 65 orbits as R858. Projection by integration of the quintic derivative agreed within 4e−14 with direct quadrature on 4000 random intervals.

The R967 992–1072 window below was added after the principal scores. Columns through ℓ6 use h=1, dt=.0625, and give the corrected even gain after including all even modes up to that degree. Details (`late.txt`)

| Clock | ℓ0 | ℓ2 | ℓ4 | ℓ6 | Fine ℓ6 | Observed | Observed raw |
|---|---:|---:|---:|---:|---:|---:|---:|
| W | 19.48 | 70.79 | 71.04 | 70.96 | 71.09 | 71.08 | 5.33 |
| M | 115.96 | 575.91 | 576.19 | 576.13 | 579.04 | 581.94 | 876.79 |
| P | 213.78 | 613.54 | 614.03 | 614.01 | 617.61 | 621.33 | 937.62 |

The difference between the first two columns is a dynamical contribution with unchanged central linear perturbation. The correction increases W's observed mean by 65.75, decreases M by 294.85 and P by 316.28. A direct check independent of phase is the late mean field across channels after subtracting the isolated state. In parts per million of vacuum the model gives −.421, +3.371, +4.317 compared with −.422, +3.386, +4.346. Omitting ℓ2 and above gives −.140, +.467, +.549 on the coarser grid. Field check (`neutral.txt`)

## Readout curvature and limitations

For any accumulated readout R including its isolated inverse, the even coefficient is DR[Y] + ½ D²R[U₀,U₀]. The two terms depend on the chosen state coordinates. Raw projected late age receives just +.02, −.54 and −3.55 microtime from the second term. The corrected readout instead cancels terms as large as +34624 and −34007 for P. The net includes both effects, so treating either derivative alone as an observable age would be misleading. In contrast, a pure time-warp playback with zero integrated age on the isolated curve generates at most 1.72 microtime of corrected even offset. The [R979 reciprocal-only ablation](../../round979/memory/report.md) tests a smaller part of readout curvature.

A derivative caveat matters here. Switching 16-knot stencils at each calibration knot produces a slope discontinuity. The preliminary calculation (`preliminary.txt`) changed corrected P by about 70 microtime when the finite step was halved. Before scoring the ages, the model's derivative calculation was changed to average the two local stencils and extrapolate central second differences from .0001 and .0002 to zero. Observed clocks retain the original deployed interpolation. This is a smooth model approximation. Finite grid sensitivity and omitted higher orders also limit precision. No permanent gain, universal change to proper time, or clock-independent meaning for Y is established.

Run `sh round976/stationary/replay.sh` at project root. The frozen traces are included. In a separate sibling copy run `bash run.sh` to regenerate all traces using clang++. For the projection test compile check.cpp with C++17 and run check.py. Forecast (`predictions.txt`), mesh checks (`grid.txt`) and control (`controls.txt`).
