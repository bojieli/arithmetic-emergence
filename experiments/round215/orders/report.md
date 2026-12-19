# Observable order and physical counter size

## What fails beyond five

For a counter modulo m with Y adding qx the unit loop translates by q. Its order is r=m/gcd(m,q). The graph formed by the weak links has gcd(m,q) connected components in this family. There is no linear propagation between them.

The R214 algorithm recovered every weak edge on all seven original tests but only four loop structures. Order two combines the two central endpoints into one with eight walks. At order three the projected endpoints (±1,±1) each supply one additional destination of multiplicity four besides the two central shifts. The detector abstained in both order-three cases and the order-two case. These failures remain in summary.txt.

## A corrected path count

Prefer multiplicity eight if present. Among candidates of multiplicity four, resolve ties of more than two using the largest number of six-step walks. The counts can be computed by extending the four-step distribution by two steps. The order-three central endpoints have 84 walks and the other candidates 76. Allow a single endpoint if it acts as an involution. Retain all quotient, frame consistency, centrality and key checks. Each component has its own choice of frame. This criterion depends on local geometry and need not work for a different graph or smaller periods.

The revised decoder passed all seven original cases. Four additional cases used arrays of 14×14×10 or 18×18×10 and (m,q) equal to (7,1), (14,7), (9,3) and (9,2). It returned orders 7, 2, 3 and 9. All 51,222,360 signed rectangular checks across the eleven graphs agreed. Each path is computed using measured frame directions and the hidden key's unit steps. These comparisons test implementation consistency.

## How an interaction reveals additional states

Let C denote the unit loop permutation and choose arbitrary values aᵢ. Launch uᵢ=aᵢ−a_C(i). Its sum on every C cycle vanishes. Since each counter is a union of these cycles, its mean also vanishes. The smoothed mean and the initial angular interaction force are then zero. At the first tick the displacement splits into a linear part and a counter-independent source quadratic in u. For a pair of opposite launches compute

    Eᵢ(u) = [u₁(i;u) + u₁(i;−u)] / 2.

This removes the linear response and preserves the quadratic term. All counter slots at the same position have equal E. Each of eight independent random launches gives one component of a signature. Group states within 10⁻¹² of a representative in maximum norm. Compare the resulting partition to the key only after generating it.

All eleven partitions matched exactly, even where one counter contains seven separate cycles. The largest within-group displacement from a representative was below 3×10⁻¹⁷. The smallest separation between representatives across the eleven tests exceeded 2.35×10⁻⁹ with eight pairs. A single pair gave separations below the preset tolerance. At zero interaction every signature vanished. This is a measured partition in a known class of systems. Its cardinality alone does not determine a group operation. R217 tests this distinction on two groups of order nine.

Run python3 replay.py to regenerate measurements, the original failures, repaired tests, fresh cases and interaction experiment. The replay needs temporary disk for the uncompressed input matrices. The strong fifth links in these changed counter models need not commute with the weak links. The transport analysis uses the weak links only.
