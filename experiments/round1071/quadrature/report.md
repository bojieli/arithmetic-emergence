# The amplitude quadrature fails

The predicted phase correction from lagged fractional amplitude passes none of 15 records, under any of the three amplitude choices. The effect for W single impulse is below .001 percentage point. R1072 instead tests whether the centroid itself introduces rapid oscillations. The initial implementation called a fixed six-feature helper with three columns and failed before scoring. The working version interpolates the three isolated amplitudes directly with a cubic spline.

[Protocol](protocol.md), [working code](quad.py), scores (`initial.log`). The original frozen source is retained as original.py.
