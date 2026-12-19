# Signed transfer beyond the initially empty band

This additional analysis was specified after the short CPU projection test and before long GPU7 trajectories. It forecasts the signed changes in all measured bands at P=32768 and the scaled ordinary interaction potential through fourth order in a common amplitude scale. Compare the high sum and the total residual to q, avoiding normalization by a small difference of large high-band changes. For the main case require errors in the two aggregate quantities below 10% of aligned predicted q. Report differences separately for upper and lower input groups. Very large relative errors for the control with deleted upper waves are possible when q is absent to leading order.

Scale all inputs by ε. The interaction force starts at degree two, has no cubic term and includes higher orders. Write the solution as $x=εu+ε^2 v+ε^3 w+O(ε^4)$. Let $B$ denote the bilinear operator with symbol $\gamma T_r T_s T_{r+s}(L_r+L_s+L_{r+s})$. For the free difference equation the sources for v and w are respectively $B(u,u)/2$ and $B(u,v)$. Use the exact free branch preparation u. The initial values for v and w and both predecessors are zero.

For a signed input pair r,s let $\lambda=\exp[-i(\theta_r+\theta_s)]$ with signed angles. The response from zero within one period is a vector h at the end. Project h onto the two temporal eigenvectors of the generated mode. For each eigenvalue μ with projected scalar C, its contribution to v at the beginning of period m is

$$
C\frac{\lambda^m-\mu^m}{\lambda-\mu}.
$$

At intermediate ticks, propagate this value freely and add the partial forced response multiplied by $\lambda^m$. For zero spatial index the input frequencies cancel. The free period matrix is $I+J$ with $J^2=0$, giving $m h+\binom m2 Jh$. To calculate the only needed w term, retain original positive spatial labels with their originally excited temporal branch, sum over all choices of u and v feeding that label, and integrate the resulting geometric series in the rotating frame. The uniform contribution uses sums of the displayed polynomials. The zero-spatial-index response contributes even when the target of interest is nonuniform.

For the free energy use the cross term of u with v at cubic order and both the squared norm of v and cross term of u with w at quartic order. Retain any coincident labels among pair sums and original launches. For the potential include its cubic form on u and the contraction of its gradient with v. With the spatial-average inner product these are $-\langle u,B(u,u)/2\rangle/3$ and $-\langle v,B(u,u)/2\rangle$. Subtract the initial cubic value and scale by $n^2$. The series at finite P is a Taylor expansion with no uniform long-time accuracy guarantee. This forecast is independent of the projected q-only calculation and does not modify the original test.
