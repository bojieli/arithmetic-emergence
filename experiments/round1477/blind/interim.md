# The nominal width understates the launch strength

All eight intermediate-grid trials pass at each of three strengths, but median relative amplitude errors are 23.75–23.79%, failing the 10% prediction. The .01 worst-location gap has median .02349. All 96 baseline checks agree.

I used the nominal width 20 in the launch residual denominator. R1434 coupling.cu multiplies the width by √(B/.95). The error direction and magnitude follow from that omitted factor. R1478 retains this result and applies the equation-derived correction with inferred B. The revised calculation was chosen after observing this grid.
