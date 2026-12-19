# The optimized stencil retains the scheduled product in the undriven cell

**All 25 residues decoded at the scheduled tick on the unit-twist graph.** The weakest magnitude was $9.8682×10^{-9}$ at the $10^{-9}$ cutoff, about 6.7 times smaller than in the [R83 control](../../round83/decode/report.md). Every omitted-input case abstained. Across all 254 ticks after the second input the revised graph had 375 abstentions among 6,350 active readings, compared with 85 in R83.

## Lift and reduction

Use the [optimizer](../dispersion/report.md) with a total directed weight of 7.5. The fractions on signed permutation orbits (3,3,1), (4,1,0) and (4,2,1) are 293/1245, 41/498 and 1699/2490. [run.py](run.py) verifies the checker eigenvalue, quadratic coefficient and fourth-moment isotropy by rational arithmetic. The 96 directed displacements each receive the corresponding uniform orbit weight.

A displacement $(i,j,k)$ uses the average of all orders of the three nonzero axis powers, ignoring any zero power. W commutes with both X and Y. Thus the implementation uses a half-weight each for counter increments $q j x$ and $q j (x+i)$, including when they coincide. The lifts are symmetric under inversion. This choice matters because another lift with identical neutral dispersion might have a different counter response.

All other parameters and the checker, writes, time and detector are exactly as in R83. The undriven transverse periods 10 and 50 and W period two still close under the lifted rules. The exact coordinate argument in R83 extends to every word of X,Y,W, so each nonzero twist q should give phase $2πab/(5q)$ modulo a real sign when the projection does not vanish. Here division denotes modular inversion. After squaring M and multiplying the quantized angle by three the expected label is $ab/q$. The maximum unsquared covariance discrepancy during the simulation was below $3×10^{-14}$. The phase identity does not bound the magnitude away from zero.

Twist | Scheduled target | Hits | Minimum scheduled magnitude | All eligible abstentions at $10^{-9}$, $2×10^{-10}$, $10^{-12}$
---|---|---:|---:|---:
1 | ab | 25/25 | 9.868e−9 | 375, 50, 0
2 | 3ab | 25/25 | 2.921e−9 | 310, 75, 0
4 | −ab | 25/25 | 9.868e−9 | 375, 50, 0
0 | zero with a=0 | 5/5 | 1.767e−8 | 4, 4, 0

No eligible class was misclassified. No omission triggered any cutoff. In the flat control all 20 pairs with nonzero a abstained. These measurements concern a prescribed arithmetic projection on a periodic undriven state. The operation is not tested here under a localized drive.

Run `python3 run.py` with Python 3 and a C++17 compiler. The script checks the [protocol](protocol.md), compiles the [simulator](wave.cpp) in a temporary directory and recomputes results.json (`results.json`).
