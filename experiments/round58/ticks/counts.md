# Tick-by-tick reader comparison

All counts refer to one pair of opposite inputs at the same time. One wrong member counts as a failure. All includes ticks 0–600 and late includes 480–600. The pilot column reports sign only, and the weak column also applies the projection margin. The last three readers average over up to 26 preceding and current ticks. Joint counts refer exclusively to the prespecified matched pilot and physical test.

| Axis | R | Phase | Window | Field | Pilot | Center | Global | Blind | Avg known | Avg none | Avg midpoint | Weak | Joint passed |
|---|---:|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| W | 5 | 0 | all | wave | 0 | 8 | 1 | 1 | 0 | 0 | 0 | 1 | 444/450 |
| W | 5 | 0 | all | blank | 312 | 599 | 593 | 593 | 596 | 596 | 597 | – | – |
| W | 5 | 0 | late | wave | 0 | 5 | 1 | 1 | 0 | 0 | 0 | 1 | 120/121 |
| W | 5 | 0 | late | blank | 56 | 121 | 121 | 121 | 121 | 121 | 121 | – | – |
| W | 5 | π/4 | all | wave | 0 | 8 | 1 | 112 | 0 | 0 | 0 | 1 | 444/450 |
| W | 5 | π/4 | all | blank | 311 | 598 | 592 | 591 | 592 | 585 | 584 | – | – |
| W | 5 | π/4 | late | wave | 0 | 5 | 1 | 34 | 0 | 0 | 0 | 1 | 120/121 |
| W | 5 | π/4 | late | blank | 55 | 121 | 117 | 119 | 119 | 112 | 115 | – | – |
| W | 6 | 0 | all | wave | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 410/435 |
| W | 6 | 0 | all | blank | 317 | 594 | 596 | 596 | 585 | 585 | 596 | – | – |
| W | 6 | 0 | late | wave | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 121/121 |
| W | 6 | 0 | late | blank | 66 | 120 | 121 | 121 | 121 | 121 | 121 | – | – |
| W | 6 | π/4 | all | wave | 0 | 0 | 0 | 106 | 0 | 4 | 0 | 0 | 410/435 |
| W | 6 | π/4 | all | blank | 319 | 593 | 590 | 587 | 589 | 587 | 585 | – | – |
| W | 6 | π/4 | late | wave | 0 | 0 | 0 | 36 | 0 | 0 | 0 | 0 | 121/121 |
| W | 6 | π/4 | late | blank | 67 | 121 | 120 | 119 | 117 | 119 | 114 | – | – |
| X | 5 | 0 | all | wave | 0 | 4 | 0 | 0 | 0 | 0 | 0 | 1 | 443/450 |
| X | 5 | 0 | all | blank | 302 | 579 | 583 | 583 | 584 | 584 | 582 | – | – |
| X | 5 | 0 | late | wave | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 1 | 120/121 |
| X | 5 | 0 | late | blank | 52 | 115 | 113 | 113 | 112 | 112 | 121 | – | – |
| X | 5 | π/4 | all | wave | 0 | 4 | 0 | 76 | 0 | 0 | 0 | 1 | 443/450 |
| X | 5 | π/4 | all | blank | 301 | 595 | 587 | 591 | 593 | 587 | 582 | – | – |
| X | 5 | π/4 | late | wave | 0 | 2 | 0 | 33 | 0 | 0 | 0 | 1 | 120/121 |
| X | 5 | π/4 | late | blank | 50 | 121 | 119 | 121 | 118 | 121 | 121 | – | – |
| X | 6 | 0 | all | wave | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 412/435 |
| X | 6 | 0 | all | blank | 315 | 582 | 576 | 576 | 592 | 592 | 587 | – | – |
| X | 6 | 0 | late | wave | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 121/121 |
| X | 6 | 0 | late | blank | 59 | 119 | 116 | 116 | 112 | 112 | 117 | – | – |
| X | 6 | π/4 | all | wave | 0 | 0 | 0 | 79 | 0 | 0 | 0 | 0 | 412/435 |
| X | 6 | π/4 | all | blank | 312 | 597 | 592 | 588 | 583 | 592 | 590 | – | – |
| X | 6 | π/4 | late | wave | 0 | 0 | 0 | 32 | 0 | 0 | 0 | 0 | 121/121 |
| X | 6 | π/4 | late | blank | 58 | 121 | 121 | 120 | 120 | 121 | 121 | – | – |
| Diagonal | 5 | 0 | all | wave | 0 | 6 | 0 | 0 | 0 | 0 | 0 | 2 | 441/453 |
| Diagonal | 5 | 0 | all | blank | 300 | 587 | 584 | 584 | 592 | 592 | 582 | – | – |
| Diagonal | 5 | 0 | late | wave | 0 | 3 | 0 | 0 | 0 | 0 | 0 | 2 | 119/121 |
| Diagonal | 5 | 0 | late | blank | 53 | 120 | 115 | 115 | 116 | 116 | 117 | – | – |
| Diagonal | 5 | π/4 | all | wave | 0 | 6 | 0 | 103 | 0 | 0 | 0 | 2 | 441/453 |
| Diagonal | 5 | π/4 | all | blank | 293 | 585 | 575 | 595 | 587 | 592 | 590 | – | – |
| Diagonal | 5 | π/4 | late | wave | 0 | 3 | 0 | 34 | 0 | 0 | 0 | 2 | 119/121 |
| Diagonal | 5 | π/4 | late | blank | 48 | 119 | 115 | 119 | 112 | 118 | 114 | – | – |
| Diagonal | 6 | 0 | all | wave | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 409/438 |
| Diagonal | 6 | 0 | all | blank | 312 | 592 | 581 | 581 | 589 | 589 | 591 | – | – |
| Diagonal | 6 | 0 | late | wave | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 121/121 |
| Diagonal | 6 | 0 | late | blank | 57 | 119 | 115 | 115 | 114 | 114 | 121 | – | – |
| Diagonal | 6 | π/4 | all | wave | 0 | 0 | 0 | 102 | 0 | 0 | 0 | 0 | 409/438 |
| Diagonal | 6 | π/4 | all | blank | 308 | 581 | 587 | 592 | 592 | 594 | 594 | – | – |
| Diagonal | 6 | π/4 | late | wave | 0 | 0 | 0 | 37 | 0 | 0 | 0 | 0 | 121/121 |
| Diagonal | 6 | π/4 | late | blank | 53 | 116 | 117 | 116 | 121 | 117 | 117 | – | – |
