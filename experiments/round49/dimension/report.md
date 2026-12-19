# Can local graph energies select three-dimensional growth?

**No rule passed.** Across 36 held-out trials beginning with four-dimensional growth or a random graph, zero acquired the preregistered three-dimensional signature. The two strict rules preserved it only when supplied at initialization, accepting zero changes in those cases. The strongest evidence is an exact obstruction for the square reward. Two regular graphs with different growth have equal scores and both are absorbing states under every allowed strict first move.

## Fixed arithmetic and variable geometry

Take a Cartesian product of two graphs. On the first graph move by X increasing x by one, or Y increasing y by one and adding x to z, or their inverses. Reduce x and y modulo M and z modulo five. At M divisible by five, walking X^a Y^b X^−a Y^−b in that order adds ab modulo five everywhere. The projection to x,y has quadratic ball growth below wrapping, bounded above in the lift by five times the projected ball size. The finite label contributes no extra power at these scales.

The second graph has N vertices on a fixed cycle with another outgoing permutation edge per vertex, treated as undirected. Reject loops and repeated edges. This gives total degree eight throughout. Initialization 0 adds stride two, giving exactly 4r+1 sheet vertices within r steps for the radii used. Initialization 1 adds stride L = √N. The map (a,b) ↦ a+Lb modulo N has shortest nonzero kernel vector of Manhattan length L. Indeed a is a multiple of L and if a vanishes so is b. Hence when 2r < L the sheet ball contains 1+2r(r+1) vertices. This includes all tested radii on the held-out graph. Initialization 2 adds a randomly shuffled cycle avoiding backbone edges.

For a sheet shell count S(j) averaged over 12 origins and arithmetic ball size B(r) from zero, the full ball volume is exactly

    V(r) = sum over j = 0,…,r of S(j) B(r−j).

Product distances add. The product ball also lies between products of balls at half and full radius, giving cubic and quartic windows in the two regular examples as the sizes grow. All finite graphs eventually saturate.

## Protocol and correction

The frozen protocol and SHA-256 are included. The preregistered base period M = 1024 introduced a defect. Crossing the x seam changes the increment of the Y label by a value inconsistent with the area law because 1024 is indivisible by five. The original measurements remain in results.json. I recomputed volumes with M = 1025 after inspecting the original results, adding coherent_before, coherent_after and coherent_summary. Rewiring acts solely on the sheet graph. All 162 before and after classifications agree between periods. Original regular starting slopes were (3.134, 3.008) and (4.156, 3.991). Values below use M = 1025.

The energy is minus the number of undirected simple triangles (rule 0) or squares (rule 1), accepting strict improvements. Rule 2 permits ties for triangles. Counting on the full product gives the same ordering because mixed squares are fixed by the edge counts and triangles lie in a single factor. Each trial proposes 30N swaps of two permutation destinations. Half sample the second source uniformly and half use the permutation predecessor of a two-step random walk destination. The energy change is local even though proposals can span large distances. A full recount checks the incremental scores.

Development used N = 4096 with seeds 301–303. The unchanged protocol used N = 16384 and seeds 5101–5106 for testing, within the same execution. A pass requires log₂ volume ratios for 8→16 and 16→32 both within [2.8,3.2] and mean sheet coverage at 32 below 80%. Each rule needs five of six passes per initialization. The trials reuse seeds and regular starts, so pooled counts are descriptive.

## Held-out medians

Each row reports terminal slopes, sheet coverage, accepted swaps, terminal motifs per vertex and number of passes out of six.

    Rule               Start       d1     d2    Coverage    Swaps   Score   Pass
    Strict triangles   stride 2   3.134  3.008    0.79%         0   1.000    6
                       stride L   5.958  4.862   98.79%    9309.5   0.726    0
                       random     7.645  3.851  100.00%    9407.5   0.590    0
    Strict squares     stride 2   3.134  3.008    0.79%         0   1.000    6
                       stride L   4.158  3.991   12.90%         0   1.000    0
                       random     7.140  3.142  100.00%     778     0.050    0
    Triangles + ties   stride 2   5.349  6.306   99.89%   11457.5   1.188    0
                       stride L   7.414  4.343  100.00%   65239     0.783    0
                       random     7.445  4.383  100.00%   68960.5   0.784    0

High slopes in nearly saturated trials describe rapid finite growth and have no reliable interpretation as asymptotic dimensions. Allowing neutral moves increased the median triangle density from 1 to 1.188 on the cubic start while losing its growth signature in every seed.

## Exhaustive post hoc test

Translation symmetry of either regular start lets us set the first source to zero. For each remaining legal source, delete the two old edges and insert the two new ones sequentially, counting length-two and length-three alternative paths at each change. This counts each lost or gained triangle and square once. Python independently enumerates these changes in the exhaustive output. For N = 16384 the stride-two case has 16,375 legal partners, two neutral for both scores and all others strictly worse for both. Stride 128 has 16,375 legal partners, each losing at least one square. Its best triangle gain is two. The smaller size gives the same maxima. Unlimited additional sweeps cannot change either regular graph under strict square maximization.

This rules out robust selection by these particular dynamics. An extra geometric energy and a permanent connected sector were supplied independently of the wave equation. The study neither establishes a global minimum nor rules out selection by other energies or larger moves. The arithmetic relation remains identical in the corrected models, even at absorbing geometries with different growth.

Run `python3 run.py` with a C++17 compiler. Two consecutive CPU runs produced byte-identical JSON here. Random shuffling may vary across standard library implementations.
