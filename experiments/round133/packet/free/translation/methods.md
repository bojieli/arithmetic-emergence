# What is changed by a different translation measurement?

The [free experiment](../methods.md) uses a positive scalar interaction, two angular harmonics and an ordinary mean. The present repeats run precisely the same launch and field-update kernels. The additional CUDA kernel reads the evolved arrays without writing to them. It computes translation observables at the same 0.8-unit cadence. Original sampled measurements are independently repeated as an equality check. The protocol was fixed after the coarser results and a stationary pilot were known.

## Four skew translation derivatives

Let $T_X$ shift one microscopic site in X and $\ell=5h$. Each $T_X^{5j}$ preserves the phase factors in the counter shifts. Write

$$
 J_j=\frac{T_X^{5j}-T_X^{-5j}}{2j\ell}.
$$

For smooth spatial fields $J_j=\partial_X+(j\ell)^2\partial_X^3/6+\cdots$. The four linear combinations in the [protocol](protocol.md) preserve the leading coefficient and cancel successively more even powers of $\ell$. The same formulas apply to the momentum because it is linear in the measured derivative.

On the lattice a smooth function of space can include a repeated five-site cell. The expansion then concerns each cell representative as a slowly varying function. It need not hold across arbitrary modulations or nonsmooth regions. The transverse envelope in this experiment has a finite taper. High-order convergence does not follow from the formal order of the derivative alone.

## Why the imbalance might change

Write the two-slice momentum of one field as $P_B=\mathrm{Re}\langle Bu_t,u_{t-1}\rangle/\Delta t$. For an unforced affine term and any self-adjoint spatial operator commuting with $B$, consecutive momenta are equal. If a nonlinear acceleration $-\nabla V$ is added in macroscopic units, substitution of the update gives

$$
 P_{B,t+1}-P_{B,t}=\Delta t\ \mathrm{Re}\langle Bu_t,\nabla V(u_t)\rangle.
$$

In the continuum a differentiable translation symmetry can force this directional derivative to vanish. Here invariance under discrete shifts gives $V(T_X^5 u)=V(u)$, which by itself says nothing exact about $V(u+sBu)$ for arbitrarily small real $s$. A finite difference does not obey the ordinary product rule. The momentum residual may therefore include a measurement contribution. Changing $B$ evaluates another directional derivative on the same fields. It does not restore a continuous microscopic symmetry.

## Numerical cancellation

Each angular contribution subtracts the isolated momentum from the joint momentum. The difference can be small compared with individual spatial products. Writing $x$ for the isolated angular field and $y$ for its joint counterpart, the extra kernel forms

$$
 \Delta t\,\delta P_B=\mathrm{Re}\langle B(y_t-x_t),x_{t-1}\rangle
 +\mathrm{Re}\langle By_t,y_{t-1}-x_{t-1}\rangle .
$$

For the ordinary field, write $a,b$ for the isolated solutions and $c$ for the joint one. Its change, before the real-counter normalization factor two, is obtained from

$$
 \Delta t\,\delta P_B=
 \langle B(c_t-a_t-b_t),c_{t-1}\rangle+
 \langle Ba_t,c_{t-1}-a_{t-1}\rangle+
 \langle Bb_t,c_{t-1}-b_{t-1}\rangle .
$$

These are algebraic identities. They allow local subtraction before global summation. The difference between this evaluation of $B_2$ and the original separate product sums is a roundoff diagnostic. It is neither a proof of a minimum attainable error nor an upper bound on other numerical errors. When the new residual is comparable to this diagnostic, the precise level and fitted convergence order should be interpreted cautiously.

The residual at each order is the maximum absolute sum of changes across the three sectors, divided by the maximum absolute change in probe momentum using that derivative. The terminal impulse sensitivity compares each derivative to $B_2$. Neither statistic modifies the trajectory, the phase readout or the position estimator.

## Replay

Run from this folder and preserve the parent directory, including the original raw measurements. Only Python 3 and its standard library are required to score the supplied data.

~~~sh
set -e
shasum -a 256 -c protocol.sha256
shasum -a 256 -c data.sha256
python3 run.py
~~~

The result is results.json. Each file rawI.txt matches the [free case](../replay.md) of the same name at the original observation times. The first 52 columns repeat that measurement. The last twelve are three changes for each $J_j$, $j=1,2,3,4$ in order, with probe, source, ordinary in each triplet. Relative precision depends on cancellation. The reported common-record discrepancy covers only recorded moments, not all hidden field values.

For a full acquisition from scratch preserve the parent records but use an empty measurement directory here. Use python3 build.py, verify the protocol hash, then run python3 acquire.py in an authorized environment. The builder inserts read.inc into ../free.cu. The launcher reuses the parent host settings and schedule, with one GPU at index 1 on cloudml. The original run used --bounded to limit new launches near the machine deadline. As with the [parent acquisition](../replay.md), omit that option for later runs.

To reproduce the illustration, install rsvg-convert and run python3 figure.py after scoring. The figure uses the eight primary trials at each of the first three resolutions and the two fastest repeats at the last.
