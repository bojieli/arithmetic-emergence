# Can a neutral pair carry a multiplication phase?

**All shared spatial rectangles lose the multiplication phase exactly.** Unequal hopping opens a second possibility. A bound pair acquires a small signed geometric phase when its momentum is varied around a loop. Over a limited range, this phase measures area well enough to recover all 25 tested products. The signal shrinks rapidly with binding, and the procedure needs external control and precise phase measurements.

## What cancels, and what a split path costs

In the arithmetic graph, a Y step at coordinate x adds x to an internal residue modulo p. The character r gives the step a phase $Bx$, $B=2\pi r/p$. The signed area of a closed path is $A=\sum x\Delta y$. Two characters $r_+,r_-$ give a shared rectangle of sides $a,b$ the factor
$$
\exp[2\pi i(r_++r_-)ab/p].
$$
Exact cancellation on a unit square forces cancellation for every shared rectangle, independent of binding or hopping strength. Imbalance of the **charges** restores a phase at the cost of residual curvature. The smallest nontrivial unit phase magnitude in principal angle is $2\pi/p$. At fixed p it cannot be tuned continuously to zero. The resolvable product period is $p/\gcd(p,r_++r_-)$.

For opposite charges, independent paths give $B(A_+-A_-)$. Move the positive constituent one step in X, move both by b in Y, return the positive constituent one step in X and reverse both Y movements. Repeat a times. The two paths differ in area by exactly $ab$, with maximum commanded separation one site from a coincident start. The step simulation gave the expected product phase for every pair and label at periods 5, 12 and 23. At period 12, shared rectangles agree in 836 of 1,728 cases solely because the expected phase is already trivial.

There is a cost to limiting separation. Let D bound both components of the relative displacement along synchronized closed paths. Discrete summation by parts gives
$$
A_+-A_-=\sum_t (x_{+,t}-x_{-,t})\Delta y_{+,t}
-\sum_t (y_{+,t+1}-y_{-,t+1})\Delta x_{-,t}.
$$
Hence $|A_+-A_-|\le D(\sum|\Delta y_+|+\sum|\Delta x_-|)$. Reproducing unwrapped area $ab$ at bounded separation requires at least order $ab/D$ constituent steps. The strip uses $2a(b+1)$ synchronized moves. The bound does not exclude shortcuts for a known residue. These are imposed path operators, and their ideal phases omit any free evolution during a move.

## A finite-binding calculation

We extend the [earlier bound-pair Hamiltonian](../../round15/pair/report.md) by assigning hopping amplitudes $1+\epsilon,1-\epsilon$ while keeping charges opposite. Each Y hop carries its original graph phase. The two constituents attract by $-U$ at zero relative displacement $d$. For center momentum K conjugate to the arithmetic midpoint, the relative Hamiltonian is
$$
(H_K g)(d)=-U\delta_{d0}g(0)-\sum_j[t_j(d)g(d+e_j)+t_j(d)^*g(d-e_j)],
$$
$$
q=(K_x-Bd_y,K_y+Bd_x,K_w),\qquad
t_j=2\cos(q_j/2)+2i\epsilon\sin(q_j/2).
$$
Substitution of the phase $\exp[i(K\cdot(u+v)-B(u_x+v_x)d_y)/2]$ for positions $u,v$, $d=u-v$, yields this reduction. A check of 1,536 complex link sums gave maximum error below $3.55\times10^{-14}$. For $|\epsilon|\le1$, hopping has norm at most 12. With $U>12$ the contact trial state lies below the hopping band, and a rank-one attraction permits only one such level.

We solve on a relative cube $[-L,L]^3$ with zero exterior by iterating $-H_K$ and fixing the origin amplitude. We monitor the residual including hopping into the exterior, normalize each state and differentiate its energy by the expectation of $\partial H_K/\partial K_j$. At $p=12,r=1,U=16,\epsilon=0$, setting each axial momentum to $\pi/2$ in turn gives $v_x=v_y=0.278393$ and $v_w=0.281380$, reproducing round 15. For $\epsilon=0.5$ the corresponding speeds are 0.208068 and 0.210221. Increasing U from 16 to 256 lowers $|v_x/v_w-1|$ from 0.01024 to 0.00003885 while $v_x$ falls to 0.01172. Strong binding reduces both anisotropy and mobility in this first-order theory. The second-order scaling of [round 17](../../round17/interactions/report.md) is a separate assumption.

In the equal-hopping rest state at $U=16$, the probability of contact falls from 0.89171 to 0.01528 immediately after a unit translation of one constituent. The change in the contact term alone is $U[P(d=0)-P(d=-e_x)]=14.02$. At $U=256$ it is 255.89. A bounded displacement can therefore be energetically expensive. These numbers concern the interaction term and do not measure total work or subsequent recombination.

## A signed phase while remaining in the bound band

The spectrum is unchanged under $B\to-B$ since complex conjugation followed by $d\to-d$ relates the two operators at fixed K. This extends the sign ambiguity in [round 19](../../round19/readout/report.md). To recover sign, keep the same midpoint convention and use the normalized bound eigenvectors $g_K$ around a closed loop in the $K_x,K_y$ plane. Evaluate the oriented overlap phase
$$
\Gamma=\arg\prod_j \langle g_{K_j},g_{K_{j+1}}\rangle .
$$
Arbitrary phases of the eigenvectors cancel. Reversing B now conjugates the product, as does reversing the hopping imbalance. At equal hopping the states are real, with the origin chosen positive, and the tested loops give zero phase. This observable depends on which physical position receives the momentum kicks. Here each constituent receives half of every change in K.

A possible protocol applies those kicks and projects onto the new bound band after each kick. The probability of passing every ideal projection is the product of the squared overlap magnitudes. The directed amplitude uses the conjugate of the overlap product as written, giving the opposite sign to $\Gamma$. Measuring it requires a coherent reference, control of dynamical phases and an implementation of the projections. We calculate the overlaps, without simulating such apparatus.

At $U=16,\epsilon=0.5$, take the square $[-0.5,0.5]^2$ counterclockwise. For $r=1$ the phase is −0.00086645, −0.00086849, −0.00086900 and −0.00086909 radians for 4, 8, 16 and 24 subdivisions per side. Growing the half-box from 10 to 13 at eight subdivisions changed the phase by less than $10^{-15}$ radians. Reversing either r or $\epsilon$ flipped the sign. In the twelve-label scan the seven unsigned rest energies have minimum separation 0.004028. Every sign pair has opposite phases of magnitude at least 0.000449 radians. Thus calibrated energy and orientation together separate the twelve labels in this model.

At 12 subdivisions per side the phase magnitude for $r=1$ falls from $8.69\times10^{-4}$ at $U=16$ to $1.08\times10^{-7}$ at 128 and $6.71\times10^{-9}$ at 256. The last doubling is consistent with $U^{-4}$. In a large-U expansion, the order $1/U$ derivatives of the eigenvector with respect to $K_x$ and $K_y$ live on disjoint nearest neighbors. Their overlap vanishes. Order $1/U^2$ corrections occupy the opposite lattice parity from first-order terms, eliminating the cubic cross terms too. This explains why the local geometric curvature starts no earlier than fourth order.

## Can the phase itself measure a product?

Center a rectangle at zero with side lengths $\delta a,\delta b$ for $a,b=1,\ldots,5$. Use six subdivisions per side, $L=8$, $r=1$, $U=16$, $\epsilon=0.5$. Divide the measured phase by the phase of the unit example $(1,1)$ and round. Smooth curvature gives an area law to leading order on small loops. Variation in curvature limits its range.

- At $\delta=0.01$ all 25 products passed. Maximum unrounded error was 0.00307 or less. The unit phase magnitude was only $9.14\times10^{-8}$ radians.
- At $\delta=0.1$ all 25 passed. Maximum error was 0.305, unit phase magnitude $9.13\times10^{-6}$ radians and minimum ideal projection success 0.99953.
- At $\delta=0.2$ only 22 passed. The larger phase came with a maximum product error of 1.2024 or less.

With independent Gaussian errors of standard deviation $10^{-6}$ radians on each final phase and exact unit calibration, 200 repeats per pair gave 190, 4,991 and 4,221 correct out of 5,000 at the three respective scales. This is a synthetic precision test. It omits calibration error and the cost of phase estimation. The protocol uses controlled input-dependent rectangle sides, and its output is an inferred area. It does not write a reusable product register or recover the exact common spatial holonomy.

Run `python3 run.py` with a C++17 compiler. The script records link checks, paths, eigenvalue residuals, velocities, loop phases and seeded noise trials in `results.json`. A fresh-directory run reproduced the file byte for byte.
