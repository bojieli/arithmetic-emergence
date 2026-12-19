# The same scalar gradient affects motion and timing

All sixteen signed experiments finished. The point-action predictions in the [protocol](protocol.md) use the ambient scalar as a common factor in inertia and clock rate. The field evolution uses neither a force on the center nor a clock rule. Opposite gradients isolate the odd response. At h=.02 on the primary fit interval 60–240, the three predicted coefficients agree within .7% in each medium.

| Coefficient per unit gradient | Prediction | Layered | Uniform |
|---|---|---|---|
| Rest acceleration | −.508038 | −.507234 | −.506374 |
| Moving acceleration | −.381029 | −.383291 | −.383655 |
| Moving phase quadratic term | .125616 | .126070 | .126028 |

The layered rest timing null was −9.05×10⁻⁸ in the last row's units. The later interval 120–240 keeps the relative errors below .8%. At h=.04 the layered moving acceleration error was smaller than on the finer mesh. These comparisons provide no precision extrapolation. All scores (`results.log`).

At h=.02 the layered boosted moving-ball ratios are 1.0010 and .9987. The global RMS radius ratios are .9780 and .9884, but the cell gradient correction adds a small extended component to the measured projection even on the pure gradient. [R754](../../round754/background/protocol.md) tests this contamination. [R752](../../round752/split/report.md) separates the unperturbed-ray phase from motion of the detector. The scalar gradient is imposed in the initial conditions and the homogeneous transverse speed is supplied. The result tests a passive scalar response, with no conclusion about the source law or a tensor theory.
