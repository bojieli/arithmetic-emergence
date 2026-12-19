# Two new clocks rule out simple fixed-coefficient transfer

[Protocol](protocol.md). The R1029 exploratory fit suggested adding .046 times the integral of the phase-matched change of normalized k2 amplitude to isolated phase age. This coefficient was fixed before scoring two wider R486 mixed profiles. Use R494 preparation, restored scalar, h=1 dt=.0625 and both signs. Independent matching isolation supplies the reference. Prefix checks and positive increments passed.

| Wave and sample schedule | RMS trajectory raw → corrected | Mean absolute late bias raw → corrected |
|---|---:|---:|
| Broad dense | 437 → 526 | 325 → 70 |
| Broad irregular | 437 → 524 | 325 → 70 |
| Zero-area dense | 293 → 255 | 390 → 288 |
| Zero-area irregular | 292 → 255 | 390 → 288 |

Units are microtime. No pulse passes both criteria. On the broad pulse the .412 positive and negative trajectory errors fall from 393 and 376 to 274 and 266. At .414 they rise from 484 and 485 to 684 and 702. A late-only assessment would hide much of this failure. Scores (`results.log`)

Extent check (`extent.log`) estimates the fraction of initial nonuniform displacement squared removed by the standard taper, with radial volume weight. For W this is .004%, at .412 it is .278%, and at .414 it is 5.33%. The wider body therefore needs a matched larger-radius control. These fractions are not energy losses.

Run readout.py and extent.py with the R417 relational environment. Regenerate by running run.py for 412 and 414.
