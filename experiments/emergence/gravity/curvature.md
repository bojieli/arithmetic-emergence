# Does a local source bend the causal relationships?

**Two separate questions.** Does an energy tag affect who can signal whom? Does the geometry inferred from travel times change its local curvature? The bare group dynamics answers no to both. A prescribed local delay law gives positive responses on both tests, even with the same adjacency. This distinguishes a measurement protocol from a theory explaining the source law.

## Intervention and clocks

Take the same four-generator graph, a marked source s, and a nonnegative amplitude A. The scalar profile is $U(v)=A\max(4-d_0(s,v),0)$, with $d_0$ the unweighted shortest word length. This compact profile is a deliberately prescribed response to a localized energy tag. Its shape is independent of the static Poisson probe in the preceding experiment. For each undirected edge choose the positive signal travel time

$$
w(u,v)=c[10+g(U(u)+U(v))].
$$

The uncoupled graph uses g=0. The sensitivity control uses g=1. Parameter c rescales every duration. Define $d_w$ by minimizing total travel time over all paths, including detours. Let τ be the travel time of the remote reference edge from $X^8$ to $X^9$, which equals 10c in each run. We use a common time standard and allow waiting. This extra timing structure is stated explicitly because the group relations alone prescribe no local clock rates.

**Order test.** Take discrete events $(v,j)$ at integer ticks indexed by j. Put $(u,i)\preceq(v,j)$ if $d_w(u,v)\le (j-i)τ$. Positivity and the triangle inequality make this a partial order. Count events in the inclusive interval from $(s,0)$ to $(s,9)$. Once events and endpoints have been selected, cardinality uses only the partial order. Its construction, however, specifies synchronized event sampling. As an additional observable use continuous time and count vertices on the midpoint slice satisfying $2d_w(s,v)\le9τ$. Integrating the continuous diamond's slice counts gives $\sum_v\max(9-2d_w(s,v)/τ,0)$. This latter measure uses elapsed time and the vertex counting measure. Shrinkage of an interval alone is not a curvature invariant.

**Metric test.** At each vertex use half the probe mass at the vertex and one eighth at each of its four neighbors. For edge xy, calculate [Ollivier coarse Ricci curvature](https://arxiv.org/abs/math/0701886)

$$
κ_w(x,y)=1-W_{1,d_w}(μ_x,μ_y)/d_w(x,y).
$$

This compares the minimal work to move neighboring probability clouds to the distance between their centers. The kernel is held fixed so only the metric changes. It is a metric-and-kernel statistic, not a Lorentzian Ricci tensor. The bare Cayley graph already has negative curvature by this diagnostic. Use the change relative to the no-source graph rather than interpreting the baseline itself as gravity.

## Exact finite results

|Coupling g|A|Interval events|Midpoint vertices|Integrated volume|Source-edge κ|Source-edge change|Remote κ|
|---|---:|---:|---:|---:|---:|---:|---:|
|0|0, 1 or 2|422|135|287|−1/2|0|−1/2|
|1|0|422|135|287|−1/2|0|−1/2|
|1|1|58|53|62.6|−31/68|+3/68|−1/2|
|1|2|26|17|28.2|−7/16|+1/16|−1/2|

For a specific change in order, $(s,0)$ can influence $(X^4,4)$ in the bare graph but cannot in either nonzero coupled case. A path to radius four must cross every radial layer at least once. Its minimum travel time is $c(40+16gA)$, attained by four X steps. The response is spatially inhomogeneous. At g=A=1, curvature on the edge from radius four to five is −41/80, slightly more negative than the bare value. This directly counters a uniform interpretation of the positive central change.

**Validation.** Dijkstra searches on a radius-18 ball check that no settled vertex reaches the artificial boundary, so the tested distances do not depend on exterior truncation. Each measure is eight equal atoms, counting repetitions. A minimizing coupling can be chosen as a permutation of atoms by integrality of the assignment problem. Python computes the minimum by subset dynamic programming, checks all 8! permutations at the central edge, and uses integer distances and rational costs. Relabeling all vertices by a fixed random permutation and reversing neighbor lists leaves every result unchanged. Repeating with c=3 gives the same values when the reference clock rescales too. A uniform speed change measured against an independent fixed clock could affect interval counts. Curvature ratios would remain unchanged.

**Scope.** The marked amplitude is external, with no conserved stress-energy, source dynamics or feedback from the geometry to the source. The control establishes a change in a specific causal order and optical metric when a coupling is supplied. It does not establish a gravitational field equation, a freely falling reference frame, or a unique recovery of a spacetime metric from causal precedence.

Run `python3 curvature.py` in the same directory as gravity.py. It writes curvature.json using only the Python standard library. The fixed probes are edges along one chosen generator, at base radii 0, 1, 2, 3, 4, 5 and 8.
