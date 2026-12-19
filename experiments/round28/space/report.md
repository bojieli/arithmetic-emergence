# Can a receiver network reconstruct space when some waves cancel?

With 128 launch locations among 2,048 sites, the observer recovered all 4,096 edges in three placements. This result uses two adjustable phase settings, a synchronized ideal detector at every site, and the assumption of a regular bipartite graph. With 16 launch locations there are distinct assignments of the same detectors to sites that give identical timing data yet change an unmeasured distance from one to seven.

## What is hidden

The simulator uses the round 26 graph. Coordinates $x,y$ have period 16 and $z$ has period eight. Steps increment $x$ or increment $y$ while adding $x$ to $z$, together with their inverses. Every edge costs one. The observer sees randomized identifiers and the tick of first nonzero displacement, censored after tick 18. No coordinates, edge names, amplitudes, adjacency or source-to-receiver distances enter the reconstruction. Only the **sources** are sparse. A fixed detector at every site identifies its own records across launches.

The wave satisfies $u_{t+1}=u_t+Au_t/4-u_{t-1}$ from a unit source and a zero previous frame. Each crossing of a chosen period multiplies the hopping amplitude by minus one. The observer can request separate runs reversing signs across the x, y or z periods. The untwisted channel is excluded from inference. The solver doubles all periods and forms signed sums over eight lifts. Integer evolution of $4^t u_t$ detects exact zeros. Translation from a source $(a,b,c)$ to receiver $(x,y,z)$ uses relative displacement $(x-a,y-b,z-c-a(y-b))$. This is left translation by the group inverse. It preserves lifted edges and commutes with the three period shifts modulo doubled periods. Lift choices can change overall sign but preserve first arrival. This shortcut belongs only to the simulator.

## When is a timestamp a distance?

No path arrives before its shortest length. Opposite signed shortest paths can cancel. A breadth-first reference on the unsigned graph verifies that with the central sign alone 311 destinations per source are unobserved through tick 18 and eight respond late. Taking the earliest response across separate horizontal x and y sign runs leaves eight missing and **zero late**. Adding the central setting produces the identical earliest-arrival record. Even all seven nontrivial sign choices leave eight unobserved. An ordinary unsigned launch would supply all distances from that source. These comparisons establish the timing assumption for this particular graph and window. The blind observer cannot generally certify that every finite arrival is prompt.

## Converting observations to edges

On a bipartite graph the distances from a fixed source to two adjacent sites differ by exactly one. Eliminate a proposed edge whenever one source sees both endpoints and this condition fails. A missing time places no constraint. Estimate intersite distances by shortest paths in the surviving graph.

For an additional regularity assumption infer degree four by counting tick-one arrivals. Whenever a vertex has only four candidate edges left, require all four. Each observed positive distance also requires a neighbor at the preceding distance or a neighbor with missing time. Require the edge if there is only one possible neighbor. Propagate required edges in both directions. When four are required at a vertex, remove all its other edges. Iterate to stability. Each elimination is necessary if all measured finite times equal distances and the priors hold.

## Held-out predictions

Use three shuffled identifier assignments with nested source sets. For each assignment the 32 query sources and 1,888 query targets are disjoint from each other and from all launch sites. Each of the 60,416 predictions compares two sites that were exclusively receivers. Results for each placement share one underlying graph and highly dependent paths.

With 64 launches, the central setting alone leaves only 3,170 to 3,190 true edges and predicts 42,472 to 44,621 distances exactly using the bipartite test. Its eight late responses per launch repeatedly eliminate real edges. Earliest arrival across settings retains every true edge and predicts 56,840 to 56,884 distances exactly under that same test. Regularity raises this to 60,064 to 60,390. At 128 launches using just the bipartite test, central-only accuracy falls to 11,008 through 13,536 correct as false eliminations accumulate. Combining settings gives 60,031 to 60,089 correct. At 128 launches the regular reconstruction leaves exactly the true graph in each placement. This guarantees all unmeasured distances, including all 60,416 scored pairs per placement.

## Why fewer measurements can be ambiguous

For seed 279 and 16 launches, passive receivers 150 and 339 have equal first-arrival records in each of the three individual settings for every launch. Swapping their assignments leaves the entire observed dataset unchanged. The distance from receiver 150 to receiver 1920 changes from one to seven. This is an ambiguity in the placement of identified receivers, even when the abstract graph is fixed. A direct launch at either swapped site would expose its neighbors at the first tick. Individual simple edges cannot disappear by interference at that tick under this rule.

Run `python3 run.py` to regenerate `results.json`. The three-setting minimum equals the two-horizontal-setting minimum at every site, checked in the script. The sparse swap test uses all three individual records. The study presumes controllable boundary conditions and exact onset timing. Finite thresholds, missing detectors, timing jitter and other graph families remain open.
