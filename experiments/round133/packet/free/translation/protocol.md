# Is the observed momentum imbalance sensitive to the derivative?

This follow-up was designed after seeing the $n=2,4$ encounters and the first $n=8$ stationary run. Including ordinary momentum leaves much less imbalance than adding the two angular momenta alone. The remaining imbalance decreases roughly as spacing squared. A measurement artifact is plausible because the selected finite difference is only second-order accurate and does not obey the ordinary product rule.

Repeat the same independent probe, independent source and joint histories, without altering the equations, initial conditions, time step, solver precision or trajectories. Only the readout differs. Recompute the original detector records and check them against all common original measurements. The wave updates never read a measured momentum.

Let $\ell=5h$ and $J_j=(T_X^{5j}-T_X^{-5j})/(2j\ell)$ with $T_X$ a one-site translation. Apply four preselected derivative estimates to the same fields

$$
 B_2=J_1,\quad B_4=(4J_1-J_2)/3,\quad
 B_6=(15J_1-6J_2+J_3)/10,\quad
 B_8=(56J_1-28J_2+8J_3-J_4)/35.
$$

The pair signs and normalization follow the earlier two-slice momentum convention. For each frequency sector difference the joint and isolated momenta. For the ordinary component subtract both isolated values from the joint one and include its factor two. Form the maximum absolute sum over readouts divided by the largest observed change of probe momentum with that same derivative. Use a separate cancellation-resistant expression for each component by differencing the fields before multiplying. Compare it to direct subtraction for $B_2$. The latter comparison quantifies a numerical floor, without claiming a complete error bound.

Use all 24 primary geometries and laws from the free experiment. At each spacing the speeds are 0, .5, .68 and .8 times the neutral speed. Include the two $n=16$ fast cases and three moving controls at $n=4$ (mirrored, half source, swapped) if time allows. The original $n=8$ and finer outcomes other than the pilot were unobserved at this point. Archive every completed case. Check

* The action-center and temporal phase traces remain identical at saved precision, or report any discrepancy.
* At $n=8$, the sign of the terminal probe impulse remains unchanged, and its magnitude changes by less than 1% between $B_2$ and each higher order.
* At $n=8$, $B_4$ must reduce the normalized total imbalance by at least a factor ten relative to $B_2$ in every primary trial to support a substantial second-order measurement contribution. Record both failures and the extent to which higher orders saturate.
* Estimate apparent orders from successive refinements in each fixed geometry. Do not infer an exact conservation law from a small, derivative-dependent residual. Finite precision, band content and the tapered initial data can limit observed convergence.

The eighth-order derivative is an additional convergence control. None of the derivatives is used in the dynamical force, which retains its original one/five bare and one/four or full interaction stencils.
