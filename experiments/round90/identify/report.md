# Estimating the period before the first encounter

The earliest mixed signal in [the collision test](../../round89/collision/report.md) arrives at tick two or later. At tick one the broad input contributes a strong component at three cycles per L sites. A receiver can use that to choose the two frequencies before observing the answer. We sampled 2,520 consecutive values of the transverse aggregate, reusing periodic values where needed. This exploits the exact repeated pattern of the launch. The [protocol](protocol.md) fixes the receiver and holdouts.

At three amplitudes, all six periods dividing the aperture gave correct first detections and silent omissions. These include the earlier failure at 180. Of two additional periods that do not divide the aperture, 96 succeeded and 132 gave no correct active first decisions. At 132 every inferred length when the broad input was present was wrong. Locating the largest bin on a fixed frequency grid need not estimate the fundamental period accurately enough. See [the return estimator](../../round91/period/report.md).

Run python3 run.py. It compiles the R89 collision source for the three input amplitudes and scores all 25 input and 11 omission cases at five offsets per condition.
