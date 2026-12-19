# Longer GPU histories reproduce the Section 7 rate comparison

At width 72 and peak ±.08 the coupled case passes the timing tests on the finer mesh. The broken case fails both meshes. These clean runs use all graph axes and a longer travel distance than R1820. Both implementations integrate the same equations. A zero initial amplitude in each unused axis remains zero.

Maximum rate disagreement in ppm measured against each rhythm's matched rest run, all intervals lasting at least 32, both signs and three sites. The pulse is centered at 1200 here and at 480 in the reduced CPU runs. The first two windows cover the same range of times relative to the pulse.

| Inertia coupling | Spacing | CPU 630–1150 | GPU 1350–1870 | GPU 1350–2300 |
|---|---:|---:|---:|---:|
| 1 | .125 | 965.86 | 965.82 | 965.82 |
| 1 | .0625 | 240.95 | 240.95 | 240.95 |
| 0 | .125 | 12007.21 | 12006.85 | 12027.52 |
| 0 | .0625 | 12073.71 | 12073.40 | 12085.61 |

The longer record supports the rounded numbers in Section 7. The largest discrepancy is at the tracked outer sensor. At the center, fine-grid errors are 5.09 and 242.07 ppm respectively. Both are below the target. R1825 tests the interior directly. The separate signed reversal comparison needs the matched R1823 runs. See late.py and late.txt for the calculation and R1822 for the CPU verification.
