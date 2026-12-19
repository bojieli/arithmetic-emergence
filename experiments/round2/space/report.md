# Can an incomplete event record reveal spatial neighbors?

**Finding.** For the four-neighbor Heisenberg graph used in the previous study, deletion alone cannot make the following local certificate report a false spatial edge. Under independent 10% directed-link deletion it retained 90.88% of the original spatial edges. Erasing 10% of events instead retained 78.86%. The result concerns adjacency between events sharing a source layer, not a complete registration of identities across damaged layers.

## Observation and certificate

At each tick an event has directed links to the next event at the same site and to the next events at each neighboring site. The generator uses triples modulo q, with four undirected neighbors given by the two signs of the X move changing x by one, and the two signs of the Y move changing y by one and z by x with matching sign. The decoder receives just a dictionary of surviving events, randomized identifiers and their surviving outgoing links. It gets no coordinates, time, modulus, missingness rates or known pairs. It never reconstructs layers by peeling sources, which can fail under deletion. In particular, there are no causal closure edges or repaired links bridging deleted events.

For an observed link from a to b count complete directed rectangles with two sources and two targets through this link. Each other source c pointing to b contributes the number of targets shared by a and c other than b. Accept a link as preserving identity when its score is at least two and no other outgoing link at that source passes. Each other predecessor of b then identifies a neighbor of a in its own source layer. Merge duplicate undirected claims. Abstain wherever there is no certificate.

**Proof.** More generally the rule applies to a simple undirected spatial graph without triangles or four-cycles. Two distinct sources sharing a target lie at the same tick. If their sites are adjacent, the intersection of their closed neighborhoods consists of exactly the two sites, by absence of triangles. If nonadjacent they have at most one common neighbor by absence of four-cycles. Thus each complete directed rectangle is formed by the two identity links and two crossed links of a single spatial edge. In a complete record, every identity link scores the degree of its site while every crossed link scores one. Deletion cannot increase either score. An accepted identity therefore has only actual neighbors among its other surviving predecessors. This proof permits adversarial deletion, though no positive recall is then guaranteed.

For the specified graph at q at least five, a simple cycle of length up to four would project to a closed non-backtracking square-grid path of length up to four without wrapping. It would have to traverse a unit square. Its signed change in z would be one or minus one, which is nonzero modulo q. Hence the graph satisfies the hypothesis. The proof does not require the decoder to know that these are Heisenberg coordinates. The certificate nevertheless relies on that local graph condition and the assumed update rule.

## Exact survival calculation

Let p be independent survival of each link and s independent survival of each event. The events and link coins are mutually independent. Conditional on an identity surviving, each of its four rectangles needs two other events and three other links. These requirements are disjoint over the four neighbors. Put $t=s^2p^3$ and $H_n(k)=\Pr[\operatorname{Binomial}(n,t)\ge k]$. The expected fraction of original identities certified is $s^2pH_4(2)$.

For a particular source-layer edge condition on both source events surviving. Let A and B indicate survival of the two respective identity links including their targets, each with probability sp. Let X and Y be the independent crossed-link coins into those respective targets, each with probability p. The common rectangle contributes $ABXY$ to both scores. Each endpoint's other three rectangles use disjoint coins from those for the opposite endpoint, since a shared neighbor would form a triangle. Set $h=H_3(2-ABXY)$. The expected fraction of original spatial edges recovered is therefore

$$
s^2\,\mathbb E[1-(1-AXh)(1-BYh)].
$$

The script sums the sixteen coin configurations directly. Correlations between different spatial edges do not affect this expectation. Uncertainty below is across independent damaged graphs, not across edges.

## Results and controls

The clean tests use q of 5, 7 and 9 with ten layers each. All identities and spatial adjacencies are recovered. The damage tests use q=5, six layers, 125 sites per layer, and 80 independent randomized graphs per row with seed 31872. Each graph has 625 original identity links and 1,250 distinct undirected spatial pairs across five source layers. Deleted endpoints count as misses. SE is one empirical standard error in percentage points. The last column gives false spatial claims across all 80 graphs by an alternative decoder accepting a unique maximum score even if below two. The certified rule made zero false claims in every deletion-only row.

|Link loss|Event loss|Identity recall|Spatial prediction|Spatial observed ± SE|Alternative false claims|
|---:|---:|---:|---:|---:|---:|
|5%|0|93.94%|98.08%|98.06 ± 0.07%|0|
|10%|0|84.34%|90.81%|90.88 ± 0.19%|48|
|20%|0|56.58%|64.28%|64.46 ± 0.33%|619|
|40%|0|12.19%|15.47%|15.21 ± 0.22%|5,322|
|0|10%|79.08%|78.81%|78.86 ± 0.32%|52|
|10%|10%|58.79%|63.14%|62.98 ± 0.40%|378|

**Negative controls.** Remove every identity link while preserving all cross links. Scores collapse to zero and the decoder abstains. In a complete bipartite slice all outgoing candidates pass and the decoder also abstains. With 10% link deletion and an independent 25% chance per source of attempting one added edge to a uniformly selected next-layer site, skipping true dependencies, the certified rule retained 84.98% of original spatial pairs but made 8,466 false claims over 80 graphs. The guarantee breaks because either a false rectangle can forge an identity or a false predecessor can contaminate a correct one.

Run python3 run.py with Python 3.10 or later and assertions enabled. The script writes results.json. Its six-SE check is a numerical diagnostic for independent deletion, not a universal confidence guarantee. No real event network has been measured.
