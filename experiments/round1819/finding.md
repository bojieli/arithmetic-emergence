# The short disturbance leaves a measurable difference

The article's section 7 asks about disagreement after the field has returned. At h=.125, dt=.0625 and width 72, subtract each clock's matched rest reading and inspect every interval lasting at least 32 between 1350 and 2300. For each site the table gives the largest differential rate in ppm over both pulse signs.

| Radial inertia | Center | Fixed radius 10 | Tracked y=10 |
| --- | ---: | ---: | ---: |
| Coupled | 20.4 | 962.7 | 966.2 |
| Uncoupled | 241.2 | 11981.5 | 12027.5 |

Both outer measurements exceed the 500 ppm limit in both laws. The late amplitude never drops below 93.9% of its initial value. Absolute outer amplitudes in the second system are small, so modest disturbances may still strongly influence phase. At width 576 the matched coupled GPU reference in gpu.txt has under 1 ppm late differential error. The late readings measure the largest interval error, not a constant drift.

The symmetric continuum prediction has zero residual. Check whether its discrepancy decreases quadratically in h while the uncoupled response persists. R1820 shortens the propagation distance for a rapid comparison. R1818 retains the full domain. Reproduce using memory.py, signal.py and gpu.py with the round408 environment. The final four numeric columns of memory.txt are maximum late pair rate in ppm, maximum late pair offset, final pair offset and maximum late individual displacement.
