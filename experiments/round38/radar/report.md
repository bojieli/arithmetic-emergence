# Can sparse stations measure distance in the nonlinear model?

At detector noise of 0.01 relative to a unit launch, a five-standard-deviation threshold missed 214 of 384 links and never recovered the exact first tick. Fitting the full wave history recovered all 384 source distances. Keeping several plausible positions per link and enforcing their mutual consistency recovered all 264 distances between passive stations. This requires a calibrated graph and wave model. The unknowns are the placement of the stations.

## The exact front and its detectability

Take x,y modulo ten, z modulo five and w modulo nine. Steps increment x, increment y while adding x to z, or increment w. Include the inverse steps. The 4,500-site graph has diameter 14. For unit spacing and tick duration 0.2 the real field obeys

$$
u_{n+1}(i)=2u_n(i)-u_{n-1}(i)+0.04\left[\sum_{j\sim i}u_n(j)-7u_n(i)+0.1u_n(i)\log|u_n(i)|^2\right],
$$

with the logarithmic term zero at zero. Launch a positive unit displacement at one source with a zero previous frame and zero elsewhere. Reset before each launch. A site at shortest distance d has zero signal before tick d. At d its displacement is $0.04^d$ times the number of shortest paths. Indeed only neighbors at distance d−1 can contribute on that tick. The onsite terms vanish. This inductive statement includes the nonlinear rule.

An independent breadth-first search counts paths. The maximum relative front discrepancy is below $3\times10^{-16}$. The smallest front is just $5.37\times10^{-15}$. Locality sets a causal bound of one edge per tick. Realistic threshold detection is a different measurement. This graph distance counts transformations and does not establish a Euclidean length scale.

## Who observes what?

Draw four layouts with eight active sources and twelve disjoint passive receivers each. Only these 20 sites per layout are used. Receiver identities persist across launches. Observe the signed field at ticks 0 through 100, adding independent centered Gaussian noise of standard deviation σ to each sample. Launch timing and noise level are known. The decoder receives no station coordinates. The graph, its periods, the evolution rule and nominal launch are supplied for the model-based fits.

The graph is invariant under left translation. For receiver $(a,b,c,d)$ relative to source $(x,y,z,w)$ the displacement is $(a-x,b-y,c-z-x(b-y),d-w)$ modulo the periods. This lets the simulator reuse a single evolution. A second source at identifier 1773 verifies translation numerically. Quarter turns $(x,y,z)\mapsto(-y,x,z-xy)$, reflections $(x,y,z)\mapsto(x,-y,-z)$ and independent reversal of w leave origin launches invariant. Enumerating these symmetries yields 374 nonzero displacement classes. Direct numerical comparisons agree within $4\times10^{-16}$.

## Direct observations and controls

A reference guess of distance eight gets 61 of 384 links correct. A calibrated timing decoder maps each first absolute crossing of $5σ$, including the missing category, to its most frequent graph distance in two independent noise draws per simulated nonzero displacement. At σ of 0.01 this identifies 123 links correctly. Matching the smallest squared residual over all 374 waveforms gets 117 correct through tick 24 and 384 through tick 100. Excluding the true symmetry class and its entire fold, defined by canonical site identifier modulo five, gives 318 correct through tick 100. Each fold uses a separate reduced library. This control deliberately removes exact matches.

At σ of 0.001 the full library again gets 384 correct. At 0.05 this falls to 201. The closest two library traces at distinct distances have lengths six and eight and Euclidean separation 0.04180 in the 101-sample observation space. For equal priors on those two cases and additive Gaussian noise, projecting onto their difference gives the optimal binary error $Φ(-0.04180/(2σ))$. This reaches 33.8% at σ of 0.05. Perfect recovery in one sample of layouts cannot imply a guarantee. With launch amplitude 0.8 and a library prepared at one, 377 of 384 distances are correct at σ of 0.01.

## Distances between receivers that never emit

Without the waveform model a landmark s gives $|d(s,i)-d(s,j)|\le d(i,j)\le d(s,i)+d(s,j)$. Even with exact distances from the eight sources, intersecting these intervals fixes only one of 264 passive pairs. This tests the bound alone. It is not an impossibility proof for other methods.

For full records at σ of 0.01, the single best displacement class is correct on just 341 of 384 links despite perfect source-distance recovery. Fitting one such class per link makes all four layouts inconsistent. Instead retain classes whose squared residual exceeds the minimum by at most $20σ^2$. This exploratory tolerance gives 942 candidates across the 384 links, including every true class. It is a likelihood cutoff and has no assigned confidence coverage.

Fix a link with one retained class, place its source at the origin and its receiver at the canonical representative. Symmetry allows this choice. Other stations have candidate coordinates given by their links to these anchors. Repeatedly delete a possible source position if some receiver has no compatible position for its retained displacement classes, and likewise for receivers. Every actual configuration consistent with the lists survives this deletion. If all remaining combinations for a passive pair imply the same distance, report that distance.

At σ of 0.01 the resulting positions are singletons in all four layouts. All 264 passive distances agree with the withheld truth, including in a separate run with launch amplitude 0.8. At σ of 0.05 the lists contain 65,650 candidates and this procedure fixes no passive distances. The four layouts use one finite graph and shared model templates. The pairs are correlated, and this small experiment does not demonstrate reconstruction of an unknown graph.

Run `python3 run.py` to reproduce `results.json` with the Python standard library. Threshold misses receive tick 101 only in the raw capped-error diagnostic. The calibrated decoder treats missing as its own category.
