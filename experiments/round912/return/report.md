# The directional return transfers to two larger separations

All eight R912 records completed. [Primary test](protocol.md) passes at R36 and all aperture checks. The rates are changes in M−W, in ppm, after removing a reflection component inside the source mask.

| D | Odd before | Odd after | Odd forecast | Even before | Even after | R927 even forecast |
|---|---:|---:|---:|---:|---:|---:|
|240|.00747|6.51372|7.339|.01043|.51093|−1.53248|
|300|.00462|3.90753|4.294|.00657|−.06518|−.95753|

Windows are relative to the nominal round trip 2D/c, from −160 to −40 and +40 to +160. The even prediction (`../../round927/parity/return.log`) misses by 2.043 and .892 ppm. The [D200 tangent test](../../round944/tangent/report.md) suggests a nonlinear contribution and also shows motion changes.

A secondary shape check aligns the odd age differences at the predicted delay change 168.36. A single fitted amplitude .6101 leaves .917% relative L2 error over ±160, with no fitted time shift. Optimizing time and amplitude reduces this to .594% at shift 166.73. This is a fit to two smooth records. The changes exceed one microtime already 49 and 44 units before the nominal center return respectively. These bodies and masks are extended, and the intervention uses simultaneous mirror sites. It cannot establish a fundamental speed or absence of precursors.

Run score.py and timing.py here in the R408 environment. Primary output (`latest.log`) and shape comparison (`timing.log`).
