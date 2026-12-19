# A local obstruction to passive switching

At equilibrium under common unit strain and in the scale-separated limit, flux F_g is constant along the period for each label. The strain of label g on a bond of stiffness b_g is F_g/b_g. A fixed-strain change of assignment pays the mean of (b′_g−b_g)(F_g/b_g)² in twice-energy units on that bond. Every arithmetic offset permutes the same stiffness multiset.

If max F / min F is less than the smallest adjacent ratio of distinct stiffnesses (1.493827 here), the largest squared strains coincide with the softest labels. By the rearrangement inequality the current permutation already gives minimum instantaneous energy. Every change of stiffness vector strictly raises it. This applies independently to every bond, even when changing many simultaneously. At equal flux this obstruction holds for any positive discrete list. It concerns instantaneous switching with strain fixed and no other energy reservoir.

All 320 endpoints (`barrier.log`) of the primary neutral and downhill R819 ensembles at lengths 125 and 500 pass the stronger direct check of every ordered pair of distinct arithmetic assignments. For each change let P and N be the positive and absolute negative terms in the cost, summed separately. Even independent relative strain perturbations bounded by ε cannot reverse the sign if (1−ε)²P exceeds (1+ε)²N. The smallest critical ε over these histories is .5178. The check covers every possible current offset, including those absent from the particular path. It is a deterministic numerical bound for these equilibria. [Code](barrier.py).

## Gradual changes

For the first three paths each selected edit lowers the relaxed cost. Continuous stiffness interpolation first climbs a barrier, by .00186–.00554 on the sampled grid. Compliance interpolation avoids exceeding the starting relaxed energy, as follows from convexity in average compliance. Its final slope is positive in every case. Both blends introduce unlisted intermediate stiffnesses. Concatenating complete legal paths keeps every bond arithmetic, yet all 192 individual block replacements at the 64-block resolution cost work at frozen strain. Trials (`latest.log`) and [protocol](protocol.md).

A physically autonomous proposal must account for kinetic or stored energy, preparation far from equilibrium, simultaneous changes of the field, or additional degrees of freedom. The test does not exclude those mechanisms.
