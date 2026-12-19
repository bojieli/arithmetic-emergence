# R734 · One local bit per group element generates balanced spatial offsets

**An autonomous primitive rotor on H₅ generates equal visits to all 125 offsets and all 250 directed positive-generator edges, from any initial rotor states.** This removes the prescribed walk of [R718](../../round718/mixing/report.md). It requires a walker, one stored bit at every internal group element, and a rule writing its successive locations onto spatial bonds. The original group operations alone do not specify these additions. Without stored state a homogeneous deterministic update fails. A separate geometric obstruction limits what one site frame can do in three dimensions.

## What is reassigned

Write G=H₅ with (x,y,z)(a,b,d)=(x+a,y+b,z+d+xb) modulo five. Use X=(1,0,0), Y=(0,1,0). A position j on a physical chain has a bond to j+1 with stiffness b(pⱼg) on internal label g, where pⱼ is a group offset. The bond compares **the same** field g across the two sites. The original onsite potential is unchanged. Successive offsets differ by a left primitive step. This is a walk on the left-generator graph of offsets. The original internal graph uses right steps, and multiplying the offset on the left reassigns the stiffness list by a symmetry of that graph. Inversion identifies the two Cayley graph conventions.

The energy cell problem gives squared speed B_g=1/meanⱼ[1/b(pⱼg)] under unit inertia and spatial separation of scales. As in R718, equality for every positive list b is equivalent to uniform offset occupation. Use a compliance differing from one only at the identity to see necessity. Equal occupation is a property of the whole walk. A single spot on that walk can still have a large speed spread.

## What the group cannot supply by a homogeneous memoryless update

If p→F(p) commutes with every right translation, F(p)=F(1)p. For a primitive move, the same left generator must repeat forever. The group has exponent five, so even an arbitrary fixed element cannot take the walker through more than five offsets. If the walker carries a finite internal heading h unaffected by translations and has no vertex memory, its update must be (p,h)→(s(h)p,f(h)). The eventual heading cycle has length m at most the number of headings. Its group product has order at most five. Reaching all 125 offsets needs at least 25 headings. At equality the 25-step central-shift word in R718 suffices, which amounts to storing the schedule in the heading. The corresponding bound is 125 headings for the full 625-element extension.

Equivariance on an unmarked state under all point symmetries would impose another obstruction. No primitive generator is invariant under its own reflection. A deterministic choice must use an orientation, a marked state, or a symmetry-breaking initial condition.

A narrower computation drops equivariance. A lookup table selects one of four signed primitive steps after seeing one affine scalar ax+by+cz+d modulo five at the current offset. Modulo relabeling its input, there are 31 nonconstant linear directions and 4⁵ tables per direction. Starting at the identity and following to the first repeat visits at most 73 distinct offsets including transients. Right-translating the initial point gives another affine scalar, so the enumeration covers every starting point. Using both x and y as the input is more powerful. A table with 25 entries encoding the R718 word visits all 125 and closes. This is a control for the scope of the obstruction, since its nonuniform table explicitly marks the graph.

## Autonomous rotor

At every group offset p keep a local bit initially arbitrary. The walker starts anywhere. At the active vertex emit p as the next spatial offset, toggle that bit, and move to Yp if it is now one or Xp otherwise. Only one bit changes and the move is primitive. Both generators have order five, so their positive moves alone connect the entire directed graph. A signed version cycles through X, X⁻¹, Y, Y⁻¹ and needs two bits per vertex. On the 625-element group add W, or W and its inverse. The visits are deterministic even if every rotor starts identical.

### Why the rule works

The following proof applies to any finite strongly connected directed graph of equal indegree and outdegree at each vertex, allowing parallel edges. Each vertex has a cyclic order of its exits. Its pointer records the last exit used and advances before the next move.

* At least one vertex recurs infinitely. A recurring vertex sends the walker along every exit infinitely often. Strong connectivity therefore implies every vertex recurs infinitely.
* After each vertex has been visited and departed, the current pointers contain a single directed cycle through the walker. Indeed a cycle avoiding the walker would require the most recent departure time to increase strictly around that cycle. Each vertex has one pointer, so some cycle exists.
* Start at such a state with walker at o. Run until an already used directed edge is about to repeat. No vertex other than o can first exhaust its exits and require another departure, since it would need more distinct arrivals than its indegree. Hence the first repeat is at o, and all its outgoing and incoming edges have been used. At this point every vertex has equal arrivals and departures. If any vertex has unused exits, its originally pointed exit, last in its cyclic order, is unused. Its target must then also have an unused exit. Following original pointers reaches o, a contradiction. Thus every directed edge was used exactly once. All pointers and the walker have returned.

As a result the recurrent period is the directed edge count. A shorter state return would visit every vertex by connectivity and use a positive multiple of each outdegree. The rule balances vertex occupations on a regular graph and directed edges even with arbitrary local cyclic orders. This does not depend on primality or noncommutativity beyond the structure of the generator graph.

### Computational checks

The scripts identify recurrence by equality of the entire state, with no period imposed. Record the transient length and check the recurrent multiset of offsets and directed edges. Constant initializations cover each rotor setting with a common fixed cyclic order. Random settings and independent permutations of the local cyclic order use fixed seeds. No random increments are drawn during any walk.

| Graph | Exits | Starts | Transient min–max | Period | Distinct offsets |
|---|---:|---|---:|---:|---:|
| H₅ | +X,+Y | all zero | 54 | 250 | 125 |
| H₅ | 4 | four constant | 99–219 | 500 | 125 |
| H₅ | 4 | 200 random | 105–499 | 500 | 125 |
| H₅ | 4 | 200 random with independent orders | 124–533 | 500 | 125 |
| H₅ × Z₅ | 3 positive | all zero | 283 | 1875 | 625 |
| H₅ × Z₅ | 6 | six constant | 553–2333 | 3750 | 625 |
| H₅ × Z₅ | 6 | 40 random | 1057–2479 | 3750 | 625 |
| H₅ × Z₅ | 6 | 40 random with independent orders | 1176–3023 | 3750 | 625 |

Use the R718 speed multiset .45, .65, .9, 1.1, 1.45 assigned 25 times each to H₅ by its original permutation. Both H₅ rotor versions give the same one-dimensional speed .712768189824 on all labels, with numerical spread below 2×10⁻¹⁵. The signed version with zero initial state has transient 219. Without discarding it, series-speed RMS errors across labels at lengths 125, 500, 2000 and 8000 are .02529, .008684, .002175 and .000544. For fixed graph, the count discrepancy is bounded by the finite transient plus one period, giving O(1/n) deterministic convergence. This differs from the O(1/√n) compliance fluctuations of the random mechanism in R718.

For R718's two-dimensional layers j=x+y, assign outgoing x and y stiffnesses from successive offsets pⱼ and pⱼ₊₁. The cell tensor depends only on the distribution of those ordered pairs. On the recurrent cycle that distribution is independent of the label since the edge collection is right-translation invariant. All 125 diagonal-direction speeds agree at .833185135897 for either choice of rotor, with every tensor entry agreeing across labels to within 3×10⁻¹⁵. The tensor is generally anisotropic.

### Controls

* **Blind to the central coordinate.** Store 25 rotors indexed by (x,y) alone, while the walker still moves on H₅. The recurrent directed-edge circuit closes on the quotient. Its net central increment is zero because every positive X move increments by y, and summing y over the full quotient gives zero modulo five. The signed variant also has zero net increment. With all rotors zero both examples visit only 41 lifted offsets per period and yield speeds .633030–.845024. Other quotient schedules can differ. Storing enough information to distinguish the central coordinate matters for this simple rotor.
* **Uniform bias.** Append an extra positive X exit at every vertex. The directed multigraph is still regular and right-translation invariant. The 625-step recurrent cycle gives the same one-dimensional speed. The diagonal two-dimensional value changes to .833433 but remains common. Equal frequencies of X and Y are unnecessary.
* **Unequal exit counts with balanced inflow.** On H₅ use an eight-slot rotor with the usual four signed exits followed at x=0 by X,X,Y,Y⁻¹, at x=1 by X⁻¹,X⁻¹,Y,Y⁻¹, and elsewhere by Y,Y⁻¹,Y,Y⁻¹. Reverse multiplicities match. Every offset is still visited eight times per period and one-dimensional speeds agree. The directed pair weights are no longer right invariant. The two-dimensional diagonal speeds span .831249–.835190.
* **Unbalanced inflow.** Give a fifth slot to X at x=0 and X⁻¹ elsewhere. On any recurrent cycle the distribution of visits π must solve πP=π where P is the local fraction of exits. This is exact because the pointers return. For this control solve the 125-dimensional stationary equation directly. Occupations range .005152–.011515 and one-dimensional speeds .709265–.716023. The graph remains connected.

## A single three-dimensional frame can force layering

Here impose a stronger spatial requirement than [R725](../../round725/isotropic/report.md). At each site n∈ℤ³ put one offset p(n)∈H₅, with each adjacent pair differing by a signed primitive left move. There is no W generator in this statement. The primitive graph of H₅ has no simple four-cycle. Indeed a closed word of length four must balance X and Y counts in the abelianization since four is less than five. A reduced mixed square would be a commutator with nonzero central product. The script checks all 256 four-step words and finds 28 closed ones, all freely reducible to the empty word.

The entire offset map therefore lifts to the four-regular tree of reduced signed words. Choose a base point and read the primitive moves along any spatial path. Exchanging two consecutive perpendicular spatial steps replaces one side of a plaquette by the other with the same reduced word. Deleting immediate spatial reversals has no effect. These generate path equivalence on the cubic grid, so the lift is well defined. Any three period words of a periodic map commute in the free group because the two traversals of a period rectangle reduce identically. Nonidentity commuting words lie in the same cyclic subgroup, as seen by their translations on a common geodesic axis in the tree.

Now suppose no straight coordinate row ever immediately reverses, including the other two axes. Each infinite row lifts to a tree geodesic. Neighboring parallel rows stay within distance one at matching parameters, so they have the same two ends. A tree has a unique geodesic between two ends. Thus all rows map to a single geodesic. Its integer coordinate changes by one with a sign along each edge. The sign cannot change within a row by nonbacktracking and cannot differ between parallel rows because they stay at bounded distance. Consequently the entire map has the form

    p(n) = q(σ₁n₁+σ₂n₂+σ₃n₃),      σᵢ ∈ {−1,+1}.

This proves a restriction for a single site frame without folds. It does not exclude folded maps or independent frames on lines of bonds. The full 625 graph also has commuting W squares and needs a different analysis.

Take all σ positive and use the one-bit positive rotor as q. Assign every outgoing axis at layer j the same stiffness b(q(j)g). By symmetry and convexity one common corrector increment per layer suffices. Decompose an imposed gradient ξ into its part parallel to (1,1,1) and its orthogonal part. The first sees the harmonic mean of b and the second its arithmetic mean, since the corrector only changes the parallel part. Thus the speed is .712768 along the layer normal versus .974423 transversely. **All three axis probes alone would give .895738**, missing off-diagonal stiffness −.147154. If instead each axis uses a separate rotor sequence indexed by its own coordinate, the sum of the three one-dimensional correctors gives the same harmonic coefficient in every direction. That is an additional separability assumption.

## Bonds versus transport and physical scope

Using left multiplication to change an edge coefficient does not transport the field itself. If the gradient instead compares a field to a permuted neighbor, a flat pure frame change can be removed by a site transformation wherever its onsite potential remains invariant. On the other hand constant X and Y transports around a plaquette have nontrivial central product. Vanishing stiff cost then forces invariance under that product, retaining only 25 independent low fields as shown in R718. The rotor construction keeps all 125 by assigning coefficients only.

Locality here means the walker reads and updates the rotor at its current group element and then moves a single internal edge. It does not mean that an original arithmetic scalar supplies this walker or these bits, that a spatially infinite medium self-assembles simultaneously, or that an equilibrium selects balanced disorder. To use it in a static wave experiment, a maker must write successive offsets along physical space and retain them. At fixed graph size a transient occupies negligible length under refinement. Building the detector, carrying state between layers, and obtaining separation between period and wavelength remain additional requirements. The conclusion concerns homogenized stiffness. It has no implication for a universal fastest microscopic ray.

## Reproduction

Use `sh replay.sh` with the R408 Python environment. Rotor tests (`rotor.txt`), heading and sensor enumeration (`memory.txt`), tensor controls (`compare.txt`) and plaquette enumeration (`plaquette.txt`) run locally. The scripts reuse R718's group coordinates, speed list and two-dimensional cell formula. The random initial data are auxiliary robustness tests.
