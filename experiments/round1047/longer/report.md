# Agreement improves on a longer pulse, with one important timing caveat

At center time 1820, double pulse duration and halve peak to preserve the nominal gain ±.35611875. All profiles show lower corrected active RMS. The duration benefit is greater than the measured effect of delaying the 1440 pulse for three of the four. For .414, delaying it from 1100 to 1820 alone reduced RMS by 16.75, more than the additional 8.63 from doubling duration. Its raw error also grows with duration.

| Clock | Width 1440 raw → corrected | Width 2880 raw → corrected | Corrected late bias at 2880, + / − |
|---|---:|---:|---:|
| W | 459 → 104 | 274 → 27 | +3.77 / −.54 |
| M | 417 → 140 | 40 → 25 | +15.10 / −15.14 |
| P | 619 → 33 | 65 → 29 | +6.97 / −8.60 |
| .414 extended | 159 → 61 | 172 → 53 | +103.18 / −102.89 |

All entries in microtime. The response is the projected phase age plus .046 times the integral in that age of the change in scalar-normalized k2 amplitude. Late means use 209–289 after pulse clearance. No outcome-specific tuning. The comparison to the earlier center time uses an extended simulation box with an updated exterior taper and the same local preparation.

A separate spread check (`spread.log`) takes the range across clocks at each frame, then RMS across active times and signs. W/M/P corrected span drops from 151 to 25.6. Adding .414 gives 187 to 55.7. At width 2880 that is .0156% of incident age gain. The all-profile late RMS span is 108.5. A small individual RMS gives no guarantee of a common time function, particularly for the widest clock. The independent timing check R1051 is important because phase interpolation and numerical dispersion can contribute at this scale.

[Protocol](protocol.md), scores (`results.log`). Run score.py and spread.py with the R417 relational Python environment. For regeneration run simulate.py on l, m, p and 414. Each compressed output retains signed timing errors rather than the full field.
