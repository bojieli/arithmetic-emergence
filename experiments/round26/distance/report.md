# When is the minimum number of transformations a signal distance?

An ideal receiver sensitive to any nonzero displacement first responds at the shortest path length for all 2,047 destinations in the ordinary wave experiment. A phase reversal around the central cycle leaves every path cost unchanged. It delays eight first responses and makes 311 destinations permanently silent for the same launch. A finite detection threshold also changes arrival times even without phase reversal.

## The graph and the observable

Use the two-generator arithmetic graph with $x,y$ modulo 16 and $z$ modulo 8. The four unit-cost steps are $X:(x,y,z)\mapsto(x+1,y,z)$, $Y:(x,y,z)\mapsto(x,y+1,z+x)$ and their inverses. Executing $X^a,Y^b,X^{-a},Y^{-b}$ in order increments $z$ by $ab$ modulo 8. Breadth-first search from the origin gives distance $d$, shortest path count and the signed sum of shortest paths. In the signed model each crossing of a period of $z$ contributes a minus sign. Multiple crossings contribute their parity. The reverse edge carries the same sign.

With adjacency $A$ including these signs or all positive, evolve the free scalar recurrence from the earlier four-edge model,

$$
u_{t+1}=u_t+Au_t/4-u_{t-1},\qquad u_{-1}=0,\quad u_0=\delta_0.
$$

The solver uses ordinary periodic evolution on a larger graph with $z$ modulo 16. Adding or subtracting the two lifted displacements at $z$ and $z+8$ gives the two models. Integer arithmetic on $4^t u_t$ removes numerical detection tolerances. A sign change is an imposed boundary condition. The arithmetic operations alone impose no such choice.

The recurrence produces a polynomial in $A$ of degree $t$ with leading coefficient $4^{-t}$. No term can reach a site at distance $d$ before tick $d$. At that tick its displacement equals the signed sum of shortest paths divided by $4^d$. The simulation checks both statements exactly at every receiver. In the ordinary model all shortest paths add. With the sign change, 1,728 receivers respond at $d$. For instance, the two shortest paths to $(3,3,0)$ have opposite signs, so its first response is at tick eight despite distance six.

## Certifying permanent cancellation

The 311 sites silent through tick 64 remain silent at all later times. To check this independently of the time window, consider the lifted adjacency $B$. Start with separate colors for the origin and all other sites. Repeatedly refine each color by the multiset of its four neighbor colors until stable. Vectors constant within each color then remain constant within each color under $B$. Their inner product weights each color by its population.

Starting with the unit source, use exact symmetric Lanczos iteration in this subspace. Subtract the projection of $Bv_j$ on the previous vector and divide out common integer factors after clearing denominators. Its projection on $v_j$ vanishes by bipartiteness. Symmetry ensures orthogonality to all earlier vectors since applying $B$ to any of them reaches at most the next vector. The iteration terminates with zero residual after 155 basis vectors, spanning all powers of $B$ acting on the source. Exactly 311 lifted pairs agree on every basis vector. Their differences vanish for every wave polynomial. This certificate concerns this source and measured field component.

## What a finite detector sees

Measure first nonzero response, first crossing of absolute displacement 0.001 and 0.005, and first tick of the largest absolute displacement through tick 64. Encode undetected events by 65 for scoring. This is a capped score. Peak times depend on the observation window.

Hold out 99 of 283 rotation and reflection orbits, sampled within distance shells with seed 828. These 722 detectors share one source. They test spatial prediction within this graph. For each observable predict the upper median of the training shell. On the ordinary graph, shortest distance alone predicts all 722 first responses, 463 low crossings, 459 high crossings and 56 peaks exactly. Corresponding mean absolute errors are 0, 0.36, 0.45 and 8.14 ticks. In the twisted experiment the counts are 621, 407, 283 and 63. Adding a flag for zero signed shortest sum predicts first response exactly at 718 of 718 held-out sites with represented training categories. Four sites had no matching category. The flag alone cannot generally separate late arrivals from permanent cancellation.

Two illustrative pairs selected for the largest observed held-out spread among detected high crossings show the scale of the effect.

* In the ordinary model $(0,0,4)$ and $(0,8,0)$ both cost eight. They have 16 and two shortest paths, cross 0.005 at ticks 10 and 16, and peak at 19 and 37.
* In the twisted model $(4,8,0)$ and $(5,7,5)$ both cost twelve. Their 130 and 99 shortest paths give signed sums ten and one. They cross 0.005 at ticks 23 and 51, and peak at 34 and 58.

The graph distance gives a sharp causal lower bound under this local update. Identifying it with a measured signal time additionally requires specifying the field, phase transport, launch and detector. This finite experiment does not determine a continuum metric or a universal propagation speed.

Run `python3 run.py` to regenerate `results.json` with the Python standard library.
