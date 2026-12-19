# From event order to a modular commutator on the same graph

**Claim.** Complete directed event adjacency over at least two consecutive slices determines time rank, persistence of sites, all spatial edges, the commuting axis and a global frame for the other two axes up to signed choices and axis naming. It consequently determines the central period and a modular product. Direction of causation and a homogeneous update rule are assumed.

Use periodic x, y, w of lengths greater than eight divisible by $p>4$, with z modulo p. X increments x, Y increments y and adds x to z, W increments w. Each event points to the next occurrences of its own site and its six signed neighbors. The observer receives all directed edges with arbitrary distinct event identifiers. No ranks, repeated site labels, directions, lengths or origin are supplied. This measures the support of a possible one-step influence, independent of amplitudes.

## Recovering persistence

The minima have rank zero. Repeatedly take the entire successor set to obtain the next rank. Completeness, persistence and the open time boundaries ensure this works. If supplied only the full reachability partial order, its covers give exactly these same edges. After matching, reachability from rank t to any strictly later rank u is equivalent to spatial distance at most $u-t$, since waiting is allowed. This recovers an ordinal time and causal cones. Seconds, a physical propagation speed and the initial arrow remain unspecified.

Within any consecutive pair of ranks count the complete bipartite squares containing each directed edge. For source i and target j this count is
$$
\sum_{k\ne i:\ k\to j} (|N^+(i)\cap N^+(k)|-1).
$$
The spatial graph is triangle-free. Its only simple squares pair W with one horizontal step, since the horizontal unit square has area one in the center. A persistence edge participates in six bipartite squares, one for each spatial neighbor, since adjacent sites share precisely their two endpoints in their closed neighborhoods. For a spatial edge the reversed pair contributes one. Every further square requires four distinct spatial sites by triangle exclusion and is exactly a spatial square through the given edge. A W edge therefore scores five and a horizontal edge three. Thus the scores **6, 5, 3** intrinsically label persistence, W and horizontal edges. The first score gives a unique matching across each slab, so the others reconstruct ordinary spatial adjacency on these matched histories.

## Orienting the graph

Delete W edges to obtain horizontal slices. In a slice, no closed path of length at most eight wraps a base axis, and its absolute projected area is at most four. Closure thus agrees with the unbounded Heisenberg group at these lengths. No simple loop occurs before length eight since a shorter reduced closed planar walk must enclose nonzero area. The eight-cycle test from round 5 applies within each slice. For a fixed entering edge, straight continuation belongs to two eight-cycles and either turn to seven. For an incoming turn with two signed steps A,B, continuing with inverse A occurs in five cycles, B or A in one each. One finite verification is to enumerate the four-letter alphabet of signed horizontal steps for the remaining seven positions after fixing the first, reject cyclic adjacent inverses, and keep net displacement and area zero. The code instead joins nonreversing four-step paths with common endpoints.

Choose a frame at one root. Opposites are determined by the count two. To propagate a side direction across a step B, first traverse the inverse side direction to the old vertex and then B. The count five gives the required side direction at the new vertex. This prescription agrees with the defining frame for every signed initial choice and hence cannot depend on the route. Choose either W neighbor of the root. Its horizontal component selects a unique forward W neighbor at every site of the first slice. Continue without reversing and transport the frame along these bijections, which preserve all horizontal steps by commutation. This leaves global signs and interchange of horizontal names. Unequal circumferences can distinguish the horizontal axes by length.

With words in traversal order, $Z=XYX^{-1}Y^{-1}$ shifts z by one in the defining frame. A reflected frame may reverse Z. Its order is always p, and $X^aY^bX^{-a}Y^{-b}=Z^{ab}$ in every recovered frame. Concatenation adds exponents. The product is observable relative to the chosen unit commutator, modulo p.

## Validation and limits

Run python3 run.py to regenerate results.json. Two global shuffles each of four complete event ranks for $(L_x,L_y,L_w,p)$ equal to $(9,9,9,9)$, $(10,15,10,5)$, $(12,12,12,6)$ and $(11,11,11,11)$ passed. All eight runs recovered every rank, site history and signed edge against hidden truth up to one global frame. Uniform commutator order and centrality were checked at every vertex. All 20,000 signed rectangle comparisons passed over four starts and both operands from −12 through 12. These are dependent consistency checks.

All ten control runs were rejected. Two shuffles each used one reversed edge, one missing edge, a degree-preserving exchange of two persistence targets, commuting steps with disconnected z sheets, or a valid graph with p equal to four outside the decoder's domain. The decoder enforces that domain. These checks demonstrate sensitivity to the model assumptions. They provide no robustness guarantee. A global reversal of all arrows still admits a reversed history, and missing a time boundary or observing only a subregion may obstruct rank reconstruction. The experiment assumes access to an entire directed support relation, substantially more information than single-site wave returns.
