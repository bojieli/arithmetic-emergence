# Recovering an arithmetic frame from an uncolored graph

**The graph determines a consistent frame up to eight signed axis choices.** This holds for a family of finite Heisenberg graphs with square base side at least nine. The decoder receives the complete undirected adjacency with random vertex numbers and independently shuffled neighbor lists. It receives no directions, inverse pairs, coordinates, period or multiplication table. A different assignment of actuator commands on exactly the same graph can still defeat the interpretation of that frame as a hidden physical protocol.

## Family and information supplied

The simulator uses x,y modulo m and z modulo p with $p\ge2$ dividing m. X increases x by one. Y increases y by one and adds x to z. Undirected edges join each site to its four generator neighbors. The learner sees only this adjacency. We designed its tests to seek opposite edges, consistent parallel directions and a central exchange operation. Thus the search class is supplied. The observer already knows how to count, compare vertices and compose permutations.

## A local rule for straightness and transport

Count simple unoriented eight-cycles containing a specified short path in its given order. For a fixed incoming edge, call the least frequent continuation straight if this choice is unique and the two other counts agree. Require this pairing to be reciprocal at every vertex. After a turn, there are two possible continuations along the original axis. The one with **more** eight-cycles reverses the original step. This distinguishes a later parallel step from an antiparallel one, without initially naming either axis.

|p for $m\ge9$|Straight XX|Turn XY|Parallel XYX|Opposite XYX⁻¹|
|---|---:|---:|---:|---:|
|2|4|13|3|8|
|3|10|15|3|8|
|4|4|8|1|5|
|At least 5|2|7|1|5|

Here is a finite proof of the table. An eight-step return for $m\ge9$ has zero net planar displacement on the integer cover. With u positive steps on the first axis and v on the second, $u+v=4$ and the absolute signed area is at most $uv\le4$ by bounding the horizontal range. The same bound holds for any shorter closed subpath. Thus all return and vertex repetition tests agree for every $p\ge5$. For each of the four period classes one representative suffices. The code counts paths in the following way. From a root enumerate simple four-step paths. Pair two of them at a common far vertex if their three interior vertices are disjoint. Each unordered pair gives one simple eight-cycle, and cutting that cycle halfway recovers exactly the pair. Increment the corresponding two-edge and three-edge counts at the root. The tested representatives include $(m,p)=(12,2),(12,3),(12,4),(10,5)$. Axis permutations and inversions give equivalent patterns, as justified below. The code also checks the comparisons directly across the reconstructed vertices.

Choose any neighbor of vertex zero as +X. The table identifies −X. One of the remaining edges becomes +Y, fixing the last as −Y. Crossing an edge fixes its inverse at the destination, hence the forward continuation. Use the three-step test to transport the other axis. Breadth-first traversal checks consistency on all edges, including those that close earlier paths. The table proves by induction that a choice at the root propagates to the original frame up to one global signed permutation. No external coloring is used.

## Why exactly eight frames remain

In chronological multiplication the group law is
$$
(x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy').
$$
It is well defined because p divides m. Left translation acts transitively on vertices and preserves the graph. Inverting X is realized by $(x,y,z)\mapsto(-x,y,-z)$ and inverting Y by $(x,y,z)\mapsto(x,-y,-z)$. Interchanging axes uses $(x,y,z)\mapsto(y,x,xy-z)$. Substitution verifies these are rooted graph automorphisms. Together they realize all eight choices of root frame. Conversely, an automorphism fixing the root and its four neighbors fixes every vertex by the transport rule. The stabilizer therefore has order eight. This counts graph symmetries and frames consistent with the rule, not all conceivable edge colorings.

## Recovering the period and product

Once the transport is fixed, enumerate reduced words through length four and test whether the induced permutation C commutes with all four moves at every vertex. Require it also to exchange two adjacent steps by $XY=YXC$ on every vertex. The first qualifying word is $XYX^{-1}Y^{-1}$. The exchange requirement is important at small periods. For example $X^3$ is central for $p=3$ but fails the required exchange. Reject the identity and require equal orbit lengths of C. Those lengths determine the product period.

Centrality gives $X^aY^b=Y^bX^a C^{ab}$ for all signed integers by iteration and inverses. More generally accumulate the current signed X count on each positive Y step and subtract it on each negative Y step. A word then has the same endpoint as $Y^{y}X^{x}C^z$, with z the accumulated number reduced modulo the recovered order. This proves the product rule throughout the finite graph once the two permutation identities are checked. An orientation reversal replaces C with its inverse. No signed unit independent of the observer's frame is determined.

## Tests and counterexamples

The nine positive tests recover periods 2, 3, 4, 5, 7, 8, 9, 12 and 17. The period-eight case uses side eight, outside the theorem. There, a straight line around the torus adds one cycle to the straight count but leaves the rule valid. The scorer verifies every recovered edge against the hidden labeling up to a global signed permutation and constructs all eight rooted graph automorphisms. Each graph then passes 1,156 signed rectangles with side magnitudes 5 through 21 and 1,000 random 137-step words from random starts. All 19,404 endpoint checks succeed. These are held-out paths, not held-out edges. The learner had access to every edge before testing.

Three altered graphs cause abstention. The commuting torus and the extra Y increment at column nine fail to exhibit a unique straight continuation somewhere. The parity-only Y increment gives a transport tie. The full adjacency exposes the remote defect hidden from the shorter queries of round 36.

Two limitations survive.

* **A local frame does not determine the period locally.** The graphs with $(m,p)=(40,5)$ and $(20,20)$ each have 8,000 vertices. The 135-vertex induced radius-four balls agree even with the original directions restored, as checked by canonical traversal. The period requires longer exploration.
* **Adjacency does not specify the observer's controls.** Reverse the orientation of one complete Y cycle relative to the other cycles. The new moves are still permutations, inverse edges still match everywhere, and every undirected neighbor set is unchanged. The resulting commutator fails centrality on all nine examples. Thus arbitrary hidden controls are unidentifiable. The positive result recovers the graph's intrinsic straightness convention and its associated algebra.

Run python3 run.py. The results file records the merge counts, discovered words and orbit lengths, other central candidates before the unit exchange, hidden-frame comparisons, path counts and abstention reasons. All graph and endpoint tests use integer equality.
