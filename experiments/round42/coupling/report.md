# Can a uniform probe detect a hidden loop?

**One local spring suffices if it singles out a hidden entry.** The probe launches equally on all five entries and measures their mean. The spring lets the field excite hidden differences and respond to their return. Spreading exactly the same total stiffness equally across the five entries erases the effect. This experiment identifies sensitivity to loop closure. It cannot distinguish the multiplication rule from its sign reversal.

## The obstruction and the intervention

Use the 4,500-site graphs of round 41. The base coordinates x, y and w have periods 10, 10 and 9. Each base point carries five hidden residues z. The X and W moves increment their own coordinate. Y advances y and adds $h(x,y)$ to z. Include inverse moves. The five connected graphs have the following shifts.

* Area uses x. A rectangle of sides a and b shifts z by ab modulo five.
* Reverse uses −x.
* Carry uses 1 only when y is 9 and zero elsewhere. All XY rectangles close.
* Alternating uses x modulo two. Every unit square shifts z, with alternating signs.
* Quadratic uses $x^2$.

Write $P$ for projection onto fields constant on each fiber and $Q=I-P$. Every edge permutes residues, so the adjacency A commutes with P and its restriction to the uniform sector is identical for these graphs. A common onsite force evaluated on equal fields also stays uniform. As long as the update preserves this sector and agrees on it, uniform inputs cannot distinguish the graphs. Even nonlinear internal interactions respecting global z translation preserve the sector when solutions are unique. This alone does not exclude explicitly building the local geometry into the uniform restriction.

For a symmetric linear stiffness K, hidden fluctuations affect the uniform static response through the Schur complement

$$PKP-PKQ(QKQ)^{-1}QKP,$$

with inverses taken on the appropriate subspaces. For positive hidden stiffness the second term vanishes exactly when $QKP=0$. Some coupling out of the sector is necessary for this mechanism. With fixed uniform restriction, the first correction is quadratic in a weak mixing strength.

Use $K=7I-A+g ee^T$, where e marks one residue over the origin. The added energy is $g u_e^2/2$ in the continuous interpretation. This is a positive, rank-one, single-site perturbation with no table of products or rule reading out the loop. It breaks the cyclic symmetry in each realization. Moving the mark to any of the five residues gave the same recorded means. Randomizing its location on each run would restore symmetry in distribution. Replacing the mark by identical springs of stiffness $g/5$ on every origin entry preserves symmetry in each run and restores blindness. The input and detector remain uniform in all cases.

## Static elimination of the internal field

First omit the logarithmic term. Let $R=(7I-A)^{-1}$ and s be the unit vector constant on the origin fiber and zero elsewhere. A force of one on every origin entry and the arithmetic mean there measure $S=s^TRs$ before adding the spring. Define $H=e^TRe$. Since $s^TRe=S/\sqrt{5}$, the rank-one inverse formula gives

$$S_g=S-\frac{g S^2}{5(1+gH)},\qquad H=S/5+(Qe)^TR(Qe).$$

Thus the response difference between graphs 1 and 2 is

$$S_{g,1}-S_{g,2}=\frac{g^2S^2(H_1-H_2)}{5(1+gH_1)(1+gH_2)}.$$

The variation enters entirely through the eliminated internal field. This is a classical static response calculation. Virtual fluctuations here mean intermediate internal components of the inverse operator. No quantum or thermal noise is assumed.

All five unmodified responses were 0.170529275. H was 0.168367640 for area and 0.170528124 for carry. At g of 4 the measured responses became 0.156627514 and 0.156698935. Direct solution on the full graphs agreed with the formula to within $10^{-13}$. The 220 Jacobi iterations contract the maximum error by at most $(6/7)^{220}$ relative to its starting value.

## When the signal first returns

Use the two-frame update $u_{n+1}=(2I-0.04K)u_n-u_{n-1}$ with zero previous frame and amplitude B of 0.25 on every origin residue at tick zero. At both ends the uniform field is insensitive to the wiring. Terms with one spring encounter reduce to products of common uniform propagators. To sense a difference the path must encounter the spring, return to that particular residue, and encounter it again.

The first difference in the return counts $(A^j)_{ee}$ occurs at four steps. Carry has 90 returns and area has 82. Four XY plaquettes through the origin each lose both orientations. Thus through tick five the origin means agree. At tick six the only contributing difference requires two spring factors and four adjacency factors, with no spare ticks. Its exact value for area minus carry is

$$-8(B/5)g^2(0.04)^6.$$

At g of 4 this is $-2.62144×10^{-8}$. The numerical checks at g of 0.5, 1, 2, 4 and 8 agreed within $10^{-14}$ absolute error. The alternating and quadratic graphs have the same four-step counts as area, but respectively 12 and 4 additional six-step returns. The same argument predicts that their first mean differences from area occur at tick eight, with those multiplicities and $(0.04)^8$. Both predictions passed. Reversing all shifts amounts to relabeling z by −z and remains invisible.

## Conserving nonlinear check

Keep the same spring and restore the logarithmic potential with the earlier energy-preserving secant update. For previous, current and new fields X, q and Y, define $V(t)=0.05t^2(1-\log t^2)$ with $V(0)=0$. Use the continuous extension of the divided difference at coincident endpoints.

$$25(Y-2q+X)=-Kq-\frac{V(Y)-V(X)}{Y-X}.$$

The division acts site by site. Taking the inner product with $Y-X$ proves conservation of

$$E(X,q)=\tfrac12\left[25\|q-X\|^2+X^TKq+\sum_i(V(X_i)+V(q_i))\right].$$

The starting energy is identical on every graph, including across spring strengths because X is zero. Use the bounded local solution obtained by fixed-point iteration. The nonlinear mean responds earlier than the linear one. At g of 4 the area-minus-carry difference is already $-2.00×10^{-10}$ at tick five. The six-tick prediction applies only to the linear system. At tick 14 the nonlinear difference is −0.00046780, about 0.682% of the carry response of 0.0686434. Maximum absolute energy drift through 14 ticks over all cases was below $6.3×10^{-15}$. Both the unmodified system and the equal-spring controls agreed across graphs to within $10^{-13}$.

The static response and the dynamical return use the same defect. The dynamical test excites real hidden variations along the trajectory. If exact uniformity is required throughout, this mechanism is unavailable. A visible response to the loop therefore depends on the imposed microscopic asymmetry. It does not show that the original uniform dynamics generate that asymmetry spontaneously.

Run `python3 run.py` with standard-library Python. The script checks graph connectivity, return counts, predicted contrasts, static inversion, residue relabeling, matched controls and energy drift. It writes `results.json`.
