# Slow timing agreement survives spatial refinement

At dt=.04, reducing radial spacing from 1 to .5 changes the six-pair active RMS from 36.989 to 36.985 microtime and the absolute RMS from 31.339 to 31.355. The corrected curves change by RMS .024, .062, .102 and .031 for W, M, P and extended .414. All sensitivity checks pass. The four-clock late RMS span stays at 107.72, driven by .414. These are two radial grids at the same time step with the same clock lookup. They do not address moving arithmetic discretization or clock calibration.

[Protocol](protocol.md), signed results (`results.log`), pairwise (`pair.log`). Run simulate.py for l, m, p and 414, then check.py and pair.py.
