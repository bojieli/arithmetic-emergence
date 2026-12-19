# Reduced measurement replay

Run `sh replay.sh` in this directory with Python 3 and the standard library. The compressed input stores the pilot for every receiver channel and the later samples needed by the frozen interpolator. It includes precomputed concentration observations and withheld reference curves. The code recalculates the pilot choice, time and speed estimates, phase timing and timing-plus-concentration verdict. It checks that every concentration lookup lands at the archived index. See protocol.md for the detector and register.md for the age estimator. The independent gauge test uses synthetic fields. This package omits the field evolution and other detector paths.

Geometry blind with spacing 0.05. Poses retained are origin, x, y, yy, minus, axial, right, mixed, far. The nominal phase and velocity do not enter the pilot selection. File names carry preparation labels for comparisons after scoring.
