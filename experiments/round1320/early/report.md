# The early radial solution confirms regeneration

At scale one, case 3, and t=±.125, the even fourth derivative estimate agrees with R1319 within .22% on both time steps. Halving the two amplitudes reduces this component by factors of 15.99966 and 15.99962. The CPU solver uses the original force on the full radial grid. The initial phases range over 64 combinations and the projections are formed after propagation. The independent baseline first-site projections over 480 units agreed with the R1301 GPU calculation within 4.8 × 10⁻¹⁵.

## What the early spectrum says

Through 480 units, the targeted band power in case 3 is .24468 of the original launch and .16151 of the mean of cases 5 and 6. There are only six Fourier bins in the selected band at this horizon, counting both signs. The longer R1316 comparison remains pending. This is a local field-power comparison and differs from R1317's estimate of total outgoing energy per unit time.

Section 6 asks how long energy remains in a region. [R1321](../../round1321/flux/protocol.md) therefore measures both the energy change and the boundary current. [Protocol](protocol.md) · Radial check (`check.txt`) · Spectral comparison (`power.txt`) · [Solver](radial.cpp).
