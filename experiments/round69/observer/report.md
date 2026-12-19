# How much of the slab readout can a causal receiver recover?

**A clocked local relay network can collect the calibrated transverse reading in eight hops at modulus five. A two-counter difference needs six. An isolated detector at the origin cannot even distinguish the signs of two nonzero products from its entire time series.** Here depth means a communication constraint on a specified apparatus. The scalar wave has no supplied mechanism for buffering, weighting and routing measurement packets.

## Geometry and tight latency for the specified aperture

Use the [R63 slab](../../round63/single/report.md), periods (p,p²,p) for (x,y,z), odd p≥3. X increments x, Y increments y and adds x to z. Include the inverse steps. The long-enabled network also permits Yᵖ in one tick, changing y by p and preserving z. Xᵖ is the identity. Each relay sends at most one complex subtotal on each incident edge per tick, in parallel, with ideal precision, known orientation, local mixing and storage. Sensors sample without disturbing the wave. The root is (0,0,0). We compare with a slower relay network using only unit steps on the **same** wave.

For θ=2π/p define the reading on a single w slice

\[
 D(t)=p^{-1}\sum_{x,\ell,z}e^{-iθ\ell}c_z u(x,p\ell,z,t).
\]

The original weights are \(c_z=\cos(θz)\). The reduced contrast is \(c_z=\mathbf1_{z=0}-\mathbf1_{z=1}\). Let R be the largest shortest-path distance from the root to any site with a nonzero weight. For arbitrary independent values sampled at t the exact minimum latency is R.

* After d communication rounds the root depends only on data in the radius-d ball, by induction. Changing a missing nonzero-weight site changes the statistic. The same lower bound holds for its square by comparing a zero snapshot with a single nonzero entry.
* Prune a breadth-first tree to the ancestors of the sensor sites. Each site multiplies its reading by its complex weight and adds the subtotals from its children. At depth h send once in round R−h+1. The root obtains D after R rounds. This uses common timing and no long-range messages. It assumes the tree and coefficients have already been configured.

The table uses exhaustive unweighted breadth-first search on p⁴ vertices. The z column gives distances to (0,0,z) for z=0 through (p−1)/2 with long edges enabled. Reversal gives the remaining values. Edges count single transmissions for one full long-enabled tree, with no optimization for total traffic.

|p|Origin counter distances|Short full|Long full|Long two-counter|Long z=0|Tree edges|
|---:|---|---:|---:|---:|---:|---:|
|3|0,4|5|5|5|2|46|
|5|0,4,6|12|8|6|4|208|
|7|0,4,6,8|24|11|8|6|556|
|9|0,4,6,8,8|40|12|10|8|1275|
|11|0,4,6,8,8,10|60|15|12|10|2273|

Accessing z is a physical trip in this model. The word Xᵏ Y X⁻ᵏ Y⁻¹ in travel order changes z by k at the same x,y for cost 2|k|+2. More efficiently, represent a signed residue as a rectangle of width m and height floor(|k|/m) plus a residual rectangle of height one. Choosing m near √p gives O(√p) extra cost. Reversing a loop supplies a negative shift. Thus the long-enabled full radius lies between p−1 and p−1+O(√p). The lower bound follows because x and y moves are disjoint and reaching x=(p−1)/2 and y=p(p−1)/2 requires at least (p−1)/2 of each. With short steps the corresponding lower bound is (p²−1)/2. The table gives exact values for the tested moduli.

The original slab sums D(w)² over a radius-five longitudinal window. At p=5 and spacing .2, put the receiver at the grid point nearest the **snapshot** center, stationary through collection. Longitudinal offsets extend to 25 sites. The independent w distance is \(\min_{k\in\mathbb Z}(|k|+|j-5k|)\) at offset j with long hops and |j| otherwise. Its maximum is seven with long hops and 25 without. Distances add in the Cartesian product. Simultaneously gather each w plane, square at its root and accumulate along w. The full window takes **15 ticks** with long hops or **37 ticks** without, equal to 3 or 7.4 time units at the stipulated clock rate. The two-counter window takes 13 ticks with long hops. These are geometry results for the specified grid and detector. Motion of a receiver during delivery, measurement electronics and initial setup could change the times. Numerical field validation below concerns only the transversely resolved, w-uniform problem.

One mobile probe taking one site per tick needs at least p³−1 steps to visit the full transverse aperture, or 2p²−1 for the difference. Those bounds assume access to stored snapshots if simultaneity is required. Without memory, a moving probe samples different times. No minimum over all possible product estimators follows from these aperture bounds.

## Which synchronization matters?

For B proportional to cos θ(z−by) followed by A proportional to cos θ(ax+y/p), the graph permutation (x,y,z)→(x−b,y+pab,z−by) converts the b=0 problem to (a,b). At y=pℓ the z label is fixed. At b=0 the reflection (x,y,z)→(−x,−y,z) preserves the sources and dynamics. Therefore **each fixed z** has a real reference coefficient multiplied by exp(iθab), at every time. Any real combination over z retains that line in the complex plane. With nonzero signal, round the argument of D² to p angular bins and multiply by (p+1)/2 modulo p.

Times may differ by z and w as long as every x and ℓ of a given cohort shares its time. The resulting number generally differs from the simultaneous measurement but retains the product phase. A B-only field is p-periodic in y and cancels within each cohort. A-only is uniform in z, so it cancels for zero-sum weights measured at common times. Unequal z times can defeat that rejection. The weight difference costs only 2p² sensors and keeps both cancellations. It may vanish for a different wave. Phase covariance supplies no amplitude guarantee.

## Validation and failure modes

Run `python3 run.py` with Python 3 and a C++17 compiler. The standalone `emit.cpp` adapts the [R63 CPU recurrence](../../round63/symmetry/report.md) to emit per-site readings. The two initial levels equal one, with current-level B injection .01 at tick zero and A injection .01 two ticks later. As in R63 the step is .2, the short Laplacian weight .25, long weight 1 and onsite force \(u(.1\log\max(u^2,10^{-100})-1)\). The CPU evolves every transverse vertex. Data flow to the relay simulation through binary doubles. The scorer alone computes target labels. The threshold is |D|>10⁻¹².

For every pair at p=3,5,7,9,11, fix **arrival** T at 20+R, 40 and 60 ticks after A, with R the long-enabled full radius. A synchronous plan using depth r samples at T−r. The two-counter and z=0 plans therefore read later snapshots than the full plan at the same deadline. For each solo control we varied its one input over p values. These are repeated deterministic observations. The relay tree and direct full sum differed by less than 1.9×10⁻¹⁵.

|Plan|Correct /855|Nonzero correct /648|A-only false signals /105|B-only false signals /105|
|---|---:|---:|---:|---:|
|Synchronous full|855|648|0|0|
|Synchronous two-counter|855|648|0|0|
|Synchronous z=0 only|855|648|15|0|
|Latest common time within each z|855|648|15|0|
|Latest common time within each ℓ|207|0|0|105|
|Latest possible individual samples|207|0|105|105|
|Full cut to radius R−1 at T−R+1|207|0|105|105|

Latest means T minus the maximum distance in that group. For individually timed sites the distance is simply their own. Every failed plan in the last three rows scored exactly the zero-answer baseline. Strong leakage can look like a strong signal. The smallest magnitude was 0.015 for individually timed samples versus 1.67×10⁻⁶ for synchronized full readings. No universality across other initial conditions or guarantees under measurement noise follow.

## Information available to the observer

An observer confined to x=y=0, even with all z,w values and unlimited time, sees the same history for (a,b) and (a,−b). The simultaneous x,y reflection maps one experiment into the other while fixing this probe pointwise. At every tested arrival the maximum discrepancy there over all pairs and z was below 3.5×10⁻¹⁵. For any nonzero product the two candidate residues are distinct. The bound assumes passive observation and symmetric preparation. A probe away from the fixed set can break the ambiguity.

Even the full comb needs its phase origin. Shifting the index ℓ by j rotates the reading by exp(iθj). At fixed a coprime to p an independent uniform unknown shift makes the entire x-summed sequence equally distributed for every b, since the sequence itself is cyclically shifted by ab. Under uniform b no estimator of that sequence beats 1/p. This statement does not cover the original field before summation. The z reference is less restrictive for the reduced contrast. A common change of the selected counter pair preserves the real-coefficient theorem, although it can eliminate the amplitude.

Finally, direct access to **write increments** defeats a simplistic causal test. XY and YX from the origin end at (1,1,1) and (1,1,0). B there supplies .01 times cos θ(1−b) and cos θb. The two values determine both quadratures of θb because sin θ is nonzero. A at either site gives .01 cos θ(a+1/p), injective since equality under reflection would require a+a′+2/p to be an integer multiple of p. Two-hop relays can deliver these source values for an external observer to multiply. The replay checks all 285 cases and the smallest code separations. At p=5 the minimum A gap is 0.002924 and the minimum B pair gap in maximum norm is 0.006910. This negative control assumes calibrated pre/post-write differences. It provides no evidence of wave mixing. Restricting a receiver to later data, testing solo rejection and declaring the supplied phase and timing references are thus material to any claim of an internal arithmetic observer.
