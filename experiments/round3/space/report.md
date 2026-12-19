# Can repeated observations repair missing and spurious spatial links?

**Answer.** Repetition suffices under a quantitative separation between real and spurious link frequencies. Under the independent corruption model below, 32 recordings give a conservative upper bound of 1.87% on any error in the whole dependency graph. With 64 recordings the bound falls below 0.000016%. These guarantees require tags that usually refer to the same events. Fixed false dependencies can survive arbitrarily many recordings.

## Setup and what the observer knows

Use four layers of 125 sites, the finite Heisenberg graph modulo 5. The site moves are signed X steps in x, and signed Y steps in y that also change z by the signed x coordinate. Each event points to its counterpart and the four neighbors in the next layer. There are N=500 events, M=1,875 directed dependencies and 750 unordered spatial pairs in the first three layers together. The target is local adjacency of source events within their respective layers. The 750 pairs count three copies of 250 neighbor pairs. No inference about an infinite geometry follows.

Each event receives a random persistent name without a time or site label. A recording corrupts the names by a random perfect matching of all events, swapping each matched pair with probability $a=0.10$. A fresh matching and independent swaps are drawn each time. Independently, each event survives with probability $s=0.90$. For two surviving endpoints, a true directed link is recorded with probability $p=0.85$ and any ordered nonedge between distinct vertices is inserted with probability $f=0.006$. All these coins are independent and all recordings are independent conditional on the same true graph. False links can go backward or join unrelated layers. This is not the earlier insertion model.

The observer is given repeated directed observations with fallible tags, the event population size, degree bound five, expected graph size M as a design constant, and calibrated error parameters. It sees neither the coordinate system nor the graph's layer assignments. Repeated observation of the same underlying relation is a new resource. We do not assume different physical histories can generally be registered this way.

## Why the estimator works

Each potential directed link receives one vote per recording containing it. A missing vertex yields no vote. A true link is observed with probability at least

$$
L=s^2p(1-a)^2=0.557685 .
$$

If its endpoints are paired together, the probability that neither moves is $1-a$, which is at least $(1-a)^2$.

For a fixed absent link, tag corruption could place a real link in its place. If the two tags are matched to each other, the probability of this exchange is at most $a/(N-1)$ including the matching probability. Otherwise the probability that at least one moves is $2a-a^2$. Conditional on which tag moves, reveal the preimage of one endpoint and then the unknown preimage of the other. There are at least $N-3$ equiprobable possibilities, of which at most five can be true neighbors because both in-degree and out-degree are bounded by five. A conservative upper bound on the false vote probability is therefore

$$
U=s^2\left[f+(p-f)\left(\frac a{N-1}+\frac{5(2a-a^2)}{N-3}\right)\right]
=0.00630376\ldots .
$$

Accept links with at least k votes out of R recordings. Choose k from 1 through R to minimize the following upper bound before inspecting votes. The count of independent observations of each pair is binomial. Monotonicity in the success probability and a union bound give

$$
\Pr(\text{any wrong dependency})\le
M\Pr[\mathrm{Bin}(R,L)<k]+[N(N-1)-M]\Pr[\mathrm{Bin}(R,U)\ge k].
$$

Cap at one. No independence between pairs in the same graph is needed. More generally, any threshold fraction strictly between U and L makes error vanish for fixed finite N as independent recordings accumulate. The displayed bound uses the known parameters. Estimation uncertainty would require replacing L and U with conservative confidence bounds and accounting for calibration failures.

From the pooled graph, certify an identity link if it is the unique outgoing candidate for its source lying in at least two directed rectangles, each consisting of two sources connected to the same two targets. Every other predecessor of its target then gives a spatial neighbor of that source. In a correct graph this recovers everything. The modulo-five base graph has no triangles or four-cycles because the only possible nonbacktracking short closed projection is a unit square, and this square changes z by one in magnitude. Two distinct sources have two common targets precisely when they are neighbors, giving four rectangles through an identity link and one through a crossed link. Thus the whole-graph error bound also bounds failure to recover exact adjacency. It can be loose because residual deletions need not affect adjacency.

## Results

Run python3 run.py, standard library only. Seed 981134 starts 40 independent full experiments using shared prefixes for different budgets. The table reports mean recall, its empirical standard error across experiments, mean number of false spatial pairs, and whole-graph exact counts. These are simulations. The bound refers to the stipulated recording process, not an estimate from 40 trials.

|Recordings|Required votes|Spatial recall ± SE in %|False spatial pairs|Exact spatial / 40|Exact dependencies / 40|Failure bound|
|---:|---:|---:|---:|---:|---:|---:|
|1|1|27.10 ± 0.45|390.28|0|0|1|
|4|2|66.19 ± 0.71|23.78|0|0|1|
|8|3|94.17 ± 0.32|1.40|0|0|1|
|16|4|99.97 ± 0.01|0.15|28|0|1|
|24|5|100 ± 0|0|40|37|0.280|
|32|6|100 ± 0|0|40|40|0.01866|
|48|9|100 ± 0|0|40|40|0.00005786|
|64|11|100 ± 0|0|40|40|0.000000156|

Even 40/40 gives a one-sided 95% exact binomial lower success limit of only $0.05^{1/40}\approx0.928$ using observations alone. The stronger theoretical guarantee relies on the model. A reported zero SE only indicates no observed variation. For R=16 the distinction between nearly perfect pair recall and exact whole-graph reconstruction is already visible.

## Where repetition fails

The same threshold was applied unchanged in three separate 12-experiment controls at R=64. The independence-model bounds above do not apply.

- **Fixed swaps.** One erroneous name permutation persisted across recordings. Adjacency was exact in 12/12 after applying that same permutation, but in 0/12 against the original assignments, with mean labeled recall 81.86%. The unlabeled geometry survives. Original tag identity is not identifiable without anchors.
- **Persistent shortcuts.** Each source also points to the next-layer site with z incremented by one, with the same reliability as a true link. Every experiment retained all true spatial pairs but added 375 false pairs. These are indistinguishable by frequency alone. A global constraint on degree could help, but this estimator does not enforce one.
- **Independent fresh names.** Randomly permuting all tags each time left no accepted link in any trial. This refutes naive pooling of exchangeable labels, not the possibility of graph alignment using more informative structural methods.

A laboratory test would need independent calibration runs to check cross-record error correlations, then a secret fixed graph and sealed labels for scoring. A reproducible failure probability exceeding the bound with verified calibration would reject this model or the implementation. Shared recording artifacts and changing physical topology violate its assumptions.
