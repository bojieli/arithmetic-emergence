# Can a network of clocks establish event order?

With identical clock rates and unknown offsets, two-way timestamps can recover the order of remote events if signal delays are reciprocal. Directional delays can also mimic a change of synchronization exactly. In a 12-clock test, a small directional change reversed 28.79 percent of estimated orders for events 0.2 time units apart. The residual from fitting the network stayed unchanged.

## Observations and an exact ambiguity

A clock at site i reads $C_i(t)=t+b_i$. Send a signal from i to j. The local arrival timestamp minus the local departure timestamp has the form

$$
y_{ij}=d_{ij}+a_{ij}+b_j-b_i+\epsilon_{ij}.
$$

Here d is the mean delay in two directions, $a_{ji}=-a_{ij}$ is the directional part, and ε is measurement noise on that difference. Every pair of opposite readings gives a mean delay and a skew estimate. The latter contains both directional transport and relative clock offsets. If $a_{ij}=g_j-g_i$, the same records result from zero asymmetry and offsets $b_i+g_i$. For arbitrary skew, adding this gradient to the offsets and subtracting it from the directional delays leaves the data unchanged whenever both delay models remain admissible.

Use a 4 by 3 rectangular grid with horizontal, vertical and diagonal nearest neighbors, 29 undirected links. Mean delays equal Euclidean lengths for generating data. Estimation uses just the marked links and timestamp differences. Choose $g=0.18x-0.12y$. Between sites (0,0) and (3,0), a true elapsed time of 0.2 becomes 0.2 − 0.54 = −0.34 under the equally consistent reciprocal interpretation. The program checks that the two hypotheses agree on all noiseless directed records to within $10^{-12}$.

This applies to two distinct events whose local readings are compared without a known causal link between them. An arrival still follows its own departure under all admissible positive-delay models. Nothing here implies a physical reversal of causality.

## Certifying only the orders supported by the data

Estimate offsets assuming reciprocity by minimizing squared discrepancies between offset differences and half the difference of opposite directional mean readings. Fix the offset of clock zero to zero. A nonzero sum of directional shifts around a loop cannot be absorbed into offsets. We also test a circulation of 0.2 along the four sides of the first unit square, zero on other edges, and a mixture of half the gradient and 0.65 times the circulation.

For an alternative that allows unequal directional delays, assume $|a_{ij}|\le\eta d_{ij}$. For each direction intersect the intervals given by repeated observations plus or minus the known error bound. Write $[l,r]$ for the forward interval and $[s,t]$ for the reverse one. With positive total delay, the complete feasible interval for the offset difference is

$$
\frac{(1-\eta)l-(1+\eta)t}{2}\le b_j-b_i
\le\frac{(1+\eta)r-(1-\eta)s}{2}.
$$

Indeed for any true readings u and v in their respective intervals the mean is $(u+v)/2$ and the offset difference lies within $\eta(u+v)/2$ of $(u-v)/2$. Taking extremes gives the bounds. Intermediate values follow from convexity. At η = 1 zero delay is allowed as a boundary case.

Convert each upper bound to a directed edge weight and each lower bound to the negative weight on the reverse edge. A negative cycle makes the hypotheses inconsistent. Otherwise all-pairs shortest path lengths give the tightest possible upper bounds U. To attain the upper bound from i to j choose all offsets equal to the shortest path distances from i, which satisfy every edge inequality. Thus the local timestamp difference D gives a true interval bounded by $D-U_{ij}$ and $D+U_{ji}$. Report an order only when this interval excludes zero. A numerical tolerance of $10^{-10}$ protects the final sign test.

## Results

Run 100 seeded noise realizations with eight independent uniform errors bounded by 0.02 per direction. For each, check all 132 ordered pairs of different clocks using two events genuinely separated by 0.2 in the generating coordinate. The decoder receives their exact local timestamps and no separation or direction information beyond the two labels.

* With reciprocal propagation, the least-squares estimate gave all orders correctly. RMS offset-difference error was 0.00202. The bounded-error solver under reciprocity certified every order.
* The gradient control increased offset error to 0.33061. The RMS edge residual stayed 0.00221 in both settings. The incorrect reciprocity assumption passed the consistency check in all 100 realizations and confidently reversed 28.79 percent of orders.
* Allowing η = 0.25 in the gradient case certified 29.75 percent of orders, with the rest undecided. At separations 0.5, 1 and 2, coverage was 62.88, 86.36 and 100 percent. There were no false certified orders under the correct model bounds.
* The circulation and mixed cases both rejected reciprocity in all 100 trials. Rejecting that assumption does not determine the hidden gradient component.

The zero-error guarantee follows from the interval assumptions. The numerical check exercises the implementation. These rates depend on the grid, event schedule and prior restrictions. Event pairs sharing a network are correlated. This test assumes known rates, stable delays, bounded noise and a supplied time parameter for generating data. It recovers a partial order under those assumptions.

Run python3 run.py using the standard library. Additional controls include one or 64 observations per direction, noiseless timestamps and a positivity-only delay bound. The JSON gives the fraction of naive reversals over all event pairs, then fractions certified correct and wrong conditional on feasibility. The remaining feasible comparisons are undecided.
