# R207 dimension inference without axis labels

The observer can start at one distinguished vertex, count the distinct vertices within specified unit hop radii, and measure return of a continuous-time symmetric walker from a point source. The observer receives only these values in random order by experiment, with counts and times paired inside each experiment. No axis labels, degree, total size, field history, known dimension, m or L enters the estimator. Unit-edge channels are distinguishable from fifth edges. This tests an additional probe beyond R205's repeated field preparations. If full adjacency or infinitesimal-time derivatives were known, degree could already reveal the imposed d under a 2d-generator assumption.

Use an X cycle of length 2L, Y and other axes of length L, with Y adding x modulo m to the counter on an upward step. For d≥3 use both straight W and the R205 wrap adding L to X. For d=2 omit W and its wrap. Use d=2,3,4 throughout, L=10,20,40,80,160,320 for m=1,5. Hold out additional m=2,4,8,10,16,20,40,80 at L=80 to challenge finite-counter dependence. m=1 means only the base graph. All periods divide L. These are deterministic finite families, with no sampling-distribution interpretation.

Use ball sizes B(r) at radii 6,12,24,48,96 and point returns P(t) at t=1,4,16,64,256 with generator minus the unit graph Laplacian (rate one per edge). The four primary scale estimates are

    b(r) = log[B(2r)/B(r)] / log[(2r+.5)/(r+.5)]
    h(t) = −log[P(4t)/P(t)] / log 2.

The .5 correction cancels the first boundary term of an ordinary cubic-lattice l¹ ball. Retain uncorrected ball estimates separately. Pair the scales in order. A decision requires both estimates at two consecutive scales within .25 of the same positive integer. If multiple distinct integers qualify, abstain. Never clip to d=2,3,4. Report correct, wrong and unresolved separately by size, wrap, d and m. Also report individual estimates and exact diameter. The goal is recovery of the imposed large-scale axis count only on scales with a plateau, with expected failures for small boxes and large m. No inference that three is selected.

Controls include brute-force ball and heat enumeration on the actual two R205 graphs, matching the ten-walk invariant per root, and a comparison of return rates for the d8 short-plus-fifth weighted Laplacian against unit diffusion on m=5. Expose any extra effective scales without retrofitting the primary score. Derive the bounded-counter and unbounded-counter volume exponents explicitly. CPU only. Save reproducible output with the unblinding key separate from the estimator.
