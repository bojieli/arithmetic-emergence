# Can a wave experiment reconstruct multiplication without direction labels?

We had already tested what the commutator predicts when an observer knows which edges are X and Y. This experiment withholds those labels. It reconstructs a consistent choice of both directions from an ideal network of scalar pulse measurements. It then tests signed multiplication modulo an unknown central period. The decoder assumes the family of relations. It does not discover multiplication in arbitrary data.

## Inputs and identifiability

Take x and y modulo q and z modulo m, where m divides q. The elementary steps increment x or increment y while adding x to z, together with inverse steps. At every site imagine applying a unit scalar displacement with a zero previous frame. At the next tick four other sites each respond by one quarter. The generator constructs those off-site responses directly from the exact one-step formula, without simulating longer propagation. Input to the decoder is the set of responding sites for each source. Identifiers are randomized but remain consistent across experiments. No coordinates, edge names, periods or site order are available. This requires access to every source and detector. It is mathematically equivalent to an exact unlabelled adjacency graph.

## Why the algorithm works

When q exceeds eight and m exceeds four, a path closing through length eight must already close in the infinite Heisenberg group. Planar displacement cannot wrap. For a closed projection the maximum absolute area is four. There are no simple circuits shorter than eight. A non-reversing planar cycle of length four or six encloses nonzero area, and two nonempty reduced lobes would need at least eight steps.

Enumerate the $4^7$ eight-letter words with a specified first letter. Discard immediate reversals including across the join and keep those closing in all three coordinates. The accompanying counts.py reproduces the following integers.

* Having arrived in the positive X direction, continuing in that direction starts two such circuits. Either turn starts seven. This determines opposite edges.
* After positive X followed by a turn to Y, taking negative X starts five circuits. Continuing in Y or taking positive X starts one each. Reflections and quarter turns give the remaining cases.

The decoder counts circuits in the anonymous graph by joining pairs of length-four paths at a common endpoint. Choose a signed coordinate frame at one root. Across an edge its inverse and continuation are now determined. For a side edge pointing from the previous vertex in direction Y, start on its far end, traverse it backwards, then take the edge to the new vertex. The continuation participating in five circuits is the parallel Y edge at the new vertex. Repeat by breadth-first search, checking agreement on all links. Thus all allowed initial choices differ only by swapping axes and reversing signs. These symmetries cannot be removed by the anonymous data.

## Algebraic readout

Compute the permutation Z by taking X, Y, inverse X and inverse Y. Test that this permutation commutes with both steps everywhere. Measure its period by iteration and verify that all orbits have the same length. The product of two signed integers a and b is read by comparing the endpoint of the corresponding rectangle to the orbit of its starting point under Z. In particular a six-step central shift could also mean any integer differing by the recovered modulus. Composition of central shifts adds these residues. The algebraic identity follows by moving each X past each Y once. The checks are internal consistency tests, not independent evidence for the group law.

We used $(q,m)=(9,9),(10,5),(11,11),(12,6),(12,12)$ with three shuffles each. Every orientation agreed with the hidden truth up to one global signed permutation. All 15 inferred periods were exact. The signed rectangle check passed for all 37,500 combinations of graph, shuffle, four starting points and both operands from −12 to 12. These permutations and inputs are dependent cases.

All 12 control runs were rejected. These included a commuting grid, one specific degree-preserving edge swap, horizontal period eight, and central period four. The latter two are valid arithmetic graphs that violate the decoder's scale assumptions. Failure of this signature alone does not establish the absence of arithmetic. No finite period establishes an unbounded integer structure. This experiment also cannot determine whether the network is physical space or an internal set of states.
