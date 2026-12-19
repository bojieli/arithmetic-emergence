# The readout changes the all-path verdict

On R947 high the R1058 continuum bound is 10946.546 microtime. All 81 late samples exceed it for W, M and P on both tracked overlap and tracked projection. Adding the previously chosen .046 amplitude integral moves every one of those projected samples below the bound. Mean signed differences become −200, −86 and −91 microtime. On R947 low all three also switch sides. Satisfying an upper bound is only necessary. The estimated gains still fall below the point solution and vary across profiles. This is a retrospective detector comparison.

[Scoring](bounds.py), original-width results and new ceiling (`baseline.log`). For edge duration d, the two constant plateaus have total duration 2(210−d). For each polynomial ramp integrate cosh(εF)−1 as 2 sinh²(εF/2). With d=200 and ε=.008 the resulting ceiling is 9284.195 microtime. The point solution (`point.log`) gives 9282.463. R1062 body data pending.
