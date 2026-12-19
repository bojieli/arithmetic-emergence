# The wider launch loses agreement over equal dispersion times

All 144 batches finished. The 730 accepted comparisons at 4800 matched R1308 within 9.1 × 10⁻¹³. The largest endpoint energy discrepancy was below 1.52 × 10⁻⁷. No trial met all requirements inside radius 24. With the diagnostic aperture 24s, 354 of 720 scale 1.5 combinations passed at 4800 and none at 10800. These counts include repeated noise levels and probes.

## Matched .006 probe at noise 10⁻⁶

All 24 seeds on all three meshes passed graph recovery, speed, readability and the comparison with known projections at both scales and horizons. Rates below are maxima across those 72 records and all held-out 1200-unit windows, rounded up to whole ppm. Retention columns show minima across records.

| Scale | Horizon | Individual ppm | Pair ppm | Inside 24 | Inside 24s | Timing passes |
|---|---:|---:|---:|---:|---:|---:|
| 1.25 | 4800 | 894 | 907 | .4580 | .6426 | 0/72 |
| 1.25 | 7500 | 981 | 1180 | .4580 | .6426 | 0/72 |
| 1.5 | 4800 | 407 | 481 | .3865 | .7101 | 72/72 |
| 1.5 | 10800 | 485 | 793 | .3791 | .7051 | 0/72 |

At scale 1.5 every late pair error reached 791–793 ppm while both individual errors stayed below 500 ppm. The detector remained accurate relative to the known projections within .000894 time units. Maximum charge deviation stayed below .0226% and the added first-site phase disagreement below .01386 time units. Neither a wrong graph nor detector readout failure explains the timing result.

Sections 6, 7 and 11 distinguish persistence from agreement. A wider packet evolves more slowly because the leading dispersion time scales as width squared. Even widening the aperture with the packet cannot cure the late pair error. [R1351](../../round1351/oriented/protocol.md) tests the phase-selected launch at the same scale 1.25 and both horizons with the original force. [R1353](../../round1353/tolerance/protocol.md) perturbs the relative launch phase. These are rest tests and still assume a common spatial coefficient.

[Protocol](protocol.md) · Snapshot (`snapshot.txt`) · All scores (`summary.csv`)
