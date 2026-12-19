# Does a single counter impose a preferred direction?

A bilinear alternating commutator B assigns a counter increment to each oriented rectangle with sides u,v. In three dimensions every scalar choice can be written as B(u,v) = b · (u × v). For nonzero b over a prime field, B(u,v)=0 for all v exactly when u lies on the line spanned by b. This is the direction along which a step commutes with every other step. In the original rule b points along W. Over the period-five field, exhaustive testing found 124 nonzero forms with 31 distinct kernel lines, each containing five vectors including zero. These lines describe residues. All coordinate axes also have commuting multiples of five on the integer lattice. A difference in commutation need not imply a measured difference in speed.

## A conditional dimension theorem

Suppose the output of B transforms like a displacement under every orientation preserving signed permutation of the coordinate axes. Work over a field of odd characteristic in dimension at least two. A coefficient with output k and inputs i,j changes sign whenever a rotation flipping two axes meets the multiset {i,j,k} an odd number of times. For the coefficient to survive, index multiplicities must therefore have identical parity on every axis. Their sum is three, so every multiplicity must be odd. The only possibility is three dimensions with each index present once. Proper signed permutations then determine every coefficient from one value. The cross product realizes that value. If reflections must also act as ordinary vectors, even this solution vanishes. Axial vectors instead acquire a determinant sign under reflection.

An invariant scalar output has the same proof with two distinct input indices and no output index. It works only in two dimensions. A separate counter for every coordinate plane always works, via the exterior product. This last construction defeats unconditional dimensional selection.

## Explicit revised graph

For odd p use the move (x,z) → (x+u,z+(x × u)/2) with arithmetic on z modulo p, using the modular inverse of two. Reversing u inverts the move. Subtracting the two orders gives u × v, and rectangles of integer lengths a,b along coordinate axes record their product on the perpendicular axis. The full graph has no preferred commuting unit axis. But projecting onto a single Fourier character of the counter again gives a scalar form with a preferred axis. A localized message using several characters can split. Measuring this separation is a stronger test than checking the symmetry of the graph.

## Check and scope

Run python3 run.py. Exact modular row elimination imposes covariance under successive coordinate quarter turns, with a second test adding a reflection. All 42 dimension, modulus and reflection combinations agreed for scalar and vector output. Plane output always admitted at least one map. These calculations test a postulate connecting spatial rotations and the internal register. Identifying those representations already constrains dimension. No dynamics here establishes that the identification is necessary.
