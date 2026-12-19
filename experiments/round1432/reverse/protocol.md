# Is the table specific to the spatial mesh?

Sections 6 and 7. R1431 transferred a coarse table across a time halving but failed on the finer spatial grid. Reverse the test. Use only R1343 seed 145 at h=.5 and dt=.0625, .006 low noise, as the source of the midpoint table. Keep the four R1391 gains, reset, independent corrections, table spacings, 29400 horizon, low-noise .003, .006 and .01 tests and all combined criteria identical to R1431. Exclude seed 145 on every grid when counting transfers. Verify raw hashes and original rates.

Predict at least six of seven .006 seeds pass on the half-spaced grid at one-unit knot spacing and fewer than two on each unit grid. Compare errors across all spacings. Even a successful reversal would test repeatability within each mesh and would not establish convergence to a continuum clock.
