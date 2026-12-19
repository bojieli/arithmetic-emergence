# High-frequency phase error outlasts the torque correction

Section 3. R1355 predicts the odd signed history independently at each time step. Setting the time step to zero analytically while retaining the spatial stencil gives a reference for the leading cubic term. The median errors below are fractions of each continuous-time sampled peak, across seeds 9–19. They describe the linear prediction. The comparison with nonlinear runs is in progress (`validation.csv`).

| Sites | Right sum, .0015625 | Trapezoid, .0015625 | Trapezoid, .00078125 | Trapezoid, .000390625 |
|---|---:|---:|---:|---:|
| 25 | .00941 | .00450 | .00113 | .00028 |
| 51 | .03484 | .02517 | .00603 | .00149 |
| 101 | .19202 | .19770 | .04919 | .01261 |

At 101 sites and .0015625 the quadrature correction itself was only .02714 of the reference peak at the median. Ten of eleven trapezoid errors exceeded .1. The leading phase error accumulates with the cube of mode frequency, so changing quadrature alone has limited effect here. Halving the step twice reduced the median discrepancy by about sixteenfold. [R1359](../../round1359/refined/protocol.md) checks these forecasts against the full nonlinear equations on the finer steps. The prediction leaves spatial error and the even response unresolved.

Compile predict.cpp with C++17 and run it with arguments 768 20, saving stdout to coeff.txt. Run score.py to update the analytical table and the R1346 comparisons.
