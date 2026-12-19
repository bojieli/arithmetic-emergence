# Separated multiplication without shared launch phase

The collision calculation used calibrated phases. Here we remove the need to synchronize the phases of two separate senders. Sender A supplies a signal and two references. All three use the same unknown phase. B has an independent, arbitrary phase. The launch tick, frequency labels, orientation, detector geometry and the relative phases within A remain controlled.

## The prediction

Use the nearest-neighbor rule on a 50 × 25 × 5L periodic grid with five counters. The current value at a site is u, the previous value v and the sum of its six current neighbors S. We set v to zero initially and update by

    next = 1.72 u − v + 0.04 S + 0.004 u log(max(u²,10⁻¹⁰⁰)).

An X or W step changes only its own coordinate. A positive Y step also adds qx to the counter, modulo five. The reverse step subtracts it. Unless varied, q=1. Let δ=2π/5 and t=2πw/(5L). For a and b from zero to four, choose s from one through five such that 2s equals b modulo five.

* A sets three columns at y=0. At x=a, 20, 35 write ¼ cos(mt + δz + α) with m=4, 34, −26 respectively.
* B sets all columns at y=2s to ¼ cos(3t + 2δz + β).
* We average over z, sum over x and y, and measure the complex Fourier coefficients at indices 1, 13 and −11 over any L consecutive w positions. Twice the coefficient is called Z. The measurement treats collection as instantaneous.

At the first possible encounter, tick s, each column meets B along the two shortest paths. The first signal in a mixed harmonic appears one tick later. Its leading phase in column x is 2α−β−4qxsδ. Averaging over z selects the combination of two copies of A and one conjugate copy of B. The spatial index is (2m−3)/5. Each reference is at x divisible by five, so the leading phases combine as follows.

    arg(Z₁² conjugate(Z₁₃ Z₋₁₁)) ≈ −8qasδ ≡ qabδ modulo 2π.

The coefficients of the two unknown phases cancel. An axial translation also cancels because 2−13+11=0. A preliminary informal prediction missed a factor of two. The [protocol](protocol.md) records the corrected derivation before acquisition.

## Observations and failures

Both launch phases and the sampling origin varied between records. All 100 active launches at four primary periods returned the product on tick s+1. All 44 missing-sender cases stayed silent. The worst angular error was 0.102 radians or less. Reversing q reversed the product. With q=0 all active readings were zero. A phase shift of one fifth of a turn on only the positive reference shifted every product by −2. Independent random phases on all A columns left just 5/25 correct. With no references, the earlier two-frequency receiver returned only 7/25 correct at the scheduled reading.

Two issues changed the analysis.

1. An initial implementation expanded the x period without increasing a guard in the counter index. A negative signed remainder could address the previous row. The [correction](correction.md) preserves this failure. All scores use the corrected runs. We checked inverse edges at every x and z and separately predicted the first interaction directly from the three contacts. The largest complex discrepancy across primary and subsequent trials was 1.01 × 10⁻⁵ of the leading amplitude or less.
2. The original absolute threshold falsely detected an answer on 17 of 25 cases with both references absent. Higher harmonics can populate the same bins. An independent analysis identified the problem during acquisition. We froze a [relative threshold](prospective.md) for eight new periods. At first detection require all three amplitudes above 10⁻¹¹ and the smallest above half the largest.

At L=36,48,72,96,144,180,240,300 the relative detector accepted all 200 intact products at the expected tick. The worst angular error was 0.166 radians or less. The absolute detector signaled in 442 of 600 trials missing one or both reference columns at some point through tick six. The relative detector had zero such events. It also rejected all 352 missing-sender records including repeats across configurations. These are designed deterministic tests, not independent draws from a physical population.

The [independent proof](../aliases/report.md) covers all multiples of twelve from 36 upward, with a phase error below 0.283 radians. Its guarantee concerns the first interaction. To avoid relying on later evolution, stop at the first tick when **any** target amplitude exceeds threshold. Accept only if the magnitude and ratio conditions both hold then. Otherwise abstain. The supplemental stop.py check on the same 1,152 records accepted the 200 intended cases and rejected all others.

## Scope and replay

The experiment removes a shared phase requirement between senders at the cost of two extra spatially distributed inputs. The medium still needs a special counter rule. This construction does not determine the force law, the number of dimensions or the existence of time. It does not show that the field can create its own receiver.

Run sh replay.sh for archived profiles or sh replay.sh --fresh for new C++17 lattice evolution. Both require Python 3. The corrected initial series uses explicit nonnegative counter indices, and the second acquisition uses an equivalent remainder method for q=1. The invalid directory is retained for audit and excluded from all calculations. Each valid binary stores 36 launches in row-major order from −1 through 4 for each operand, where −1 means missing. Each launch has seven frames of L little-endian binary64 sums. The scripts and hashes are records of the research process without external timestamping.
