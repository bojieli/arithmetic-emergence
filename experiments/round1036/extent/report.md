# The taper changes the outcome for the widest clock

Repeat the .414 clock with a delayed R1028 pulse to fit a larger preparation. The standard nonuniform taper ends at physical radius 96. Increasing the cutoff to 200 reduces removed squared nonuniform displacement from 5.33% to .0043%. This is a radial volume-weighted estimate at launch. The isolated calibrations and exposures are prepared separately for each cutoff. Both start with the same neutral restoration. The free pulse begins at wave radius 420, beyond both nonuniform supports.

| Taper | Sampling | Trajectory RMS raw → corrected | Mean absolute late bias raw → corrected |
|---|---|---:|---:|
| 96 | Dense | 343 → 532 | 48 → 43 |
| 96 | Irregular | 345 → 534 | 48 → 43 |
| 200 | Dense | 260 → 144 | 285 → 146 |
| 200 | Irregular | 260 → 145 | 285 → 146 |

All entries in microtime. The R1034 coefficient improves trajectory RMS for the wider preparation. The residual is still 56% of raw and misses the stated halving threshold. The larger preparation also has more late bias. These comparisons use the same delayed pulse and do not isolate the effect of delaying it relative to R1034. [Protocol](protocol.md), standard (`summary_96.log`), extended (`summary_200.log`). Run separate.py with argument 96 or 200 using the R417 environment. The pooled output in results.log combines the deliberately different preparations and is secondary.
