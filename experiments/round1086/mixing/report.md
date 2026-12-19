# R1086 | Two biased bit fields can prepare a common planar speed

**A deterministic nearest-neighbor rule transfers the independent-walk speed of [R889](../../round889/plane/report.md) to a medium prepared from biased, spatially heterogeneous bits.** For most preparation ages in a growing window the law of the *whole measured cell* approaches that reference law in total variation. At side 64 the mean long-wave speed is .847342 against .847311 for fresh unbiased steps. If the input varies only between diagonals, a 28.19% directional gap remains. This is a constructive sufficiency result for an added preparation dynamics. Independent initial fluctuations, common update timing, writing geometry and a freeze before the waves propagate are all inputs.

## What changes

[R842](../../round842/align/report.md) found that a relaxed strain preference can coarsen the pattern and that switching costs work at fixed relaxed fields. Here the medium is written before applying any strain, so the spatial gradient energy is zero throughout initialization. The computation, storage and erasure resources of the writer are unaccounted for. [R962](../../round962/rotor/report.md) and [R977](../../round977/coupled/report.md) attain a sharper type of result at speed .712768 with copied lines or sparse departures. In R1086 parallel lines vary densely. As R977 predicts, the limiting speed exceeds .712768.

On an extended square lattice assign two bits to each site. Initial bits are independent across sites and planes with arbitrary probabilities in [.02,.98]. No further random bits are consumed by the rule. Each plane updates synchronously by

    a(x,y,t+1) = a(x,y,t) XOR a(x+1,y,t).

Snapshot both planes at t. The two bits give the index 0,1,2,3 of X, X⁻¹, Y, Y⁻¹. For a horizontal write at (x,y) use the snapshot at that site. For a vertical write use the snapshot at (x+n,y−n), relayed by 2n unit shifts. This spatial routing separates the two source regions yet preserves x+y. Begin all walks at identity on x+y=−L. Write offset p at each bond and pass the left product of the selected generator with p in the positive axial direction. Keep the square 0≤x,y<n. Periodize for the cell measurement, leaving transitions at the cut unconstrained. The same 125 fields, internal graph, b(pg) table, unit inertia and physical period 2.5 as R889 are retained.

The rule uses oriented axes and size-dependent routing. No random choice of group elements or line phases is imposed. Two additional independent bit planes could replace the relay. Coordinates are lattice sites outside the measured cell too. Evolving on a finite power-of-two torus instead would annihilate the XOR field by the side length. An exactly diagonal initial field remains diagonal under every update, and then both writes have the same offset q(x+y).

## Why typical ages suffice

Let K be the smallest power of two at least L+2n. In each source row the requested x positions are within K consecutive sites. Horizontal source rows have y≥0 and vertical source rows have y<0. Each requested site is distinct. Write t=qK+r with 0≤r<K and let S shift by one along x. Over bits,

    (1+S)^t = (1+S)^r ∏_{j a set bit of q} (1+S^(K·2^j)).

At r=0, every output is a parity of w=2^popcount(q) independent bits. Sources for different residues modulo K are disjoint. Every parity has absolute sign bias |E(−1)^a|≤.96^w. For B requested step symbols the joint distance to independent fair symbols is at most B·.96^w by independent coupling of the two bits per symbol. At n=64, L=128, q=511, B=28,608 this costs less than .000024.

For arbitrary r, take the K-site interval containing each row's requested sites and the K sites immediately to its right. After qK updates group corresponding entries as a pair per residue and plane. These pairs are independent. The two single-bit sign biases are at most .96^w. The bias of the sum modulo two is at most .96^s, s=2^popcount(q+1), since adding the shifted parity applies one more factor (1+S^K). The squared chi distance of a pair from uniform is the sum of these three squared biases by the four-point Fourier expansion. Thus with R source rows,

    TV ≤ ½ √[(1 + 2·.96^(2w) + .96^(2s))^(2RK) − 1].

The final r-step update cannot increase this distance. For uniform input the first K outputs of this update are exactly independent because their dependence on the first K bits is triangular with diagonal ones. This proof permits spatially varying biases with no shared periodicity.

Take L=⌈C log n⌉ large enough for the walk prefix below, K as above and any δ>0. Among ages 0≤t<n^(1+δ), a fraction tending to one have both popcounts above ¼ floor(log₂(n^(1+δ)/K)). Indeed among m-bit integers the count below m/4 is o(2^m) by the binomial variance bound, and shifting by one adds at most one exception to the count on a prefix. Here m can be taken as the ceiling of the logarithm, costing a factor at most two in counting. Then min(w,s) grows at least as a positive power of n and the variation bound tends to zero. The same argument works with ages up to n(log n)^a for a>2 by choosing a popcount fraction strictly between 1/a and 1/2. A deliberately chosen q=2^j−1, r=0 with 2^j a sufficiently large multiple of log n needs only O(n log n) steps. Dyadic ages show why convergence at **every** late time would be false for the step distribution.

For independent uniform steps the first retained offset on each of the 2n lines is within ½√124·.82^L of uniform by the symmetric transition matrix P. [Integer check](bounds.py) verifies tr((4P)^1024)−4^1024 < (4·.82)^1024, enough for every nonconstant eigenvalue. Prefix error summed over all lines is below 6.7×10⁻⁹ at n=64. In the limit use C>1/|log .82|. Future increments remain independent. The step and prefix bounds therefore transfer R889 convergence in probability to common scalar curvature for all mass blocks and directions. The speed value near .8474 remains a numerical estimate.

## Frozen tests

[Protocol](protocol.md) uses L=128 and q=511 for the main mixed arm. In the first bit plane the initial probabilities are .02 and .04 according to row parity. In the second they are .07 and .11 according to column parity. Zero age, age K and age 511K use the same input. Two separate controls use fresh unbiased steps or diagonal heterogeneous bits. There are 8, 6 and 4 independent trials for n=16,32,64. Raw scores (`scores.csv`) and summary (`summary.txt`) include every trial.

| n | Preparation | Step TV | Agreement | Speed | Neutral gap | Worst branch | Mean upper |
|---:|---|---:|---:|---:|---:|---:|---:|
|16|Mixed|.0113|.256|.847310|.187%|2.073%|6.318%|
|32|Mixed|.0054|.250|.847328|.096%|1.043%|2.359%|
|64|Initial|.6322|.786|.845391|.068%|1.027%|1.427%|
|64|Dyadic|.5377|.645|.846842|.085%|.911%|1.349%|
|64|Mixed|.0044|.249|.847342|.063%|.538%|.959%|
|64|Unbiased|.0046|.248|.847311|.054%|.490%|.906%|
|64|Diagonal|.0291|1.000|.854236|28.189%|3.322%|12.640%|

Step TV is empirical marginal distance from uniform over all requested symbols including prefixes. Agreement compares adjacent parallel writes on the same diagonal. Gaps and speeds average cell statistics. Neutral gap is principal speed range divided by RMS speed. Worst branch uses the largest absolute relative speed departure from directional neutral over compressed mass blocks and 16 angles. Mean upper averages R889's all-angle upper bounds for that departure including finite graph terms. The bound is numerical without directed rounding. Residual RMS never exceeded 7.61×10⁻⁹.

Every frozen comparison passed. Three of four mixed n=64 cells bound all branch departures below 1%, with largest upper 1.118%. The mixed speed standard error is .000084. Worst sampled branch departure and upper bound improved against both paired biased controls in all four cases, but the neutral gap beat the initial pattern only twice. Consequently the experiments do not show that unbiased steps are necessary for near-isotropy. Diagonal data have nearly uniform symbol marginals yet retain strong angular dependence, approaching the R889 r=identity principal speeds .71277 and .97442 as the parity bias vanishes and the line grows. For that limit keep the diagonal source interval length ≤K, as here, and grow w as above.

[Fresh follow-up](typical.md) tested four random ages with q uniform below 2²⁰ and all r allowed. Results (`typical.txt`) give mean speed .847417, mean worst branch .564% and three of four all-angle upper bounds below 1%. The simpler TV union bound in those logs was vacuous twice. The squared-bias calculation above gives bounds (`bounds.txt`) .00585, .01013, below 10⁻³³ and below 2×10⁻¹⁶ respectively, before walk prefix error. The numerical shortcut samples the exact pair law via the shared w−s/2 and two exclusive s/2 source sets, valid because K is even and probabilities repeat along each residue. The direct local update and shortcut agree on small test arrays.

## Scope and replay

This establishes a sufficient local preparation from independent, arbitrarily biased inputs bounded away from deterministic bits. It leaves open spontaneous mixing from the original scalar dynamics, asynchronous updates, and selection of a common all-frequency energy bound. The result concerns quadratic curvature of squared frequency at long wavelength in the prepared static medium. R889's law also allows rare coherent spatial patches. Neither the step law nor the static tensor comparison resolves the fastest signal, nonlinear clocks or universal matter coupling.

Run `sh round1086/mixing/replay.sh` from the project root. It compiles the R889 solver locally, checks protocol digests and regenerates all CPU scores. The main and follow-up numerical records reproduced byte for byte. [Experiment](experiment.py), [generic ages](typical.py), [analytic checks](bounds.py).
