# Which assumption selects three large dimensions?

Three connected graphs have exactly the same multiplication experiment, the same eight neighbors at every site and the same number of vertices within every radius through 32. Their growth dimensions are **two, three and four**. A second test keeps the four-dimensional graph unchanged and varies its local wave energy. Its low-frequency spectrum can match the leading density of the three-dimensional graph. A small ordinary stiffness restores the four-dimensional limit.

## Keep every arithmetic operation fixed

On each graph, X increments x and Y increments y while adding the current x to a central residue z modulo 12. Their inverses are available. The rectangle $X^aY^bX^{-a}Y^{-b}$ in execution order adds ab modulo 12. Both signed repetition counts are unbounded. Every experiment using only X and Y, including exact return and phase tests on this subgroup, has the same outcome on all three graphs.

Add two moves W and U and their inverses. These commute with each other and with X and Y. Let N be 65.

* In graph 2, W and U move on separate circles of N sites each.
* In graph 3, W moves one unit along a line and U moves N units on the same line. In graph distance either move costs one.
* In graph 4, W and U translate along distinct unbounded axes.

These are different groups of states. Replacing one finite generating set of a fixed group by another cannot change its polynomial growth exponent, since each generator costs a bounded number of old moves and conversely. What changes here is the set of relations imposed on U and W. Equivalently, the three graphs are quotients of graph 4 by distinct translation subgroups. The short direction count exceeds the number of independent unbounded translations in graphs 2 and 3.

The shortest new relations in graphs 2 and 3 have lengths N and N+1 respectively. No two distinct vertices of the graph-4 radius-32 ball are identified, since such an identification would require a relation of length at most 64. No new edge joins vertices within radius 31, since that would require length at most 63. Thus the labeled induced neighborhoods agree through radius 31. Pairwise graph distances between any points in a radius-16 ball also agree, since an improved route plus a route through the center would give a new relation of length at most 64. Increasing N extends these bounds past any fixed observation horizon.

## Counting reachable vertices

Write B(r) for the XY subsystem ball. Each projected endpoint has at most 12 possible residues. Each residue can be reached by appending a loop of bounded length, giving
$$
B(r)=24r^2+O(r).
$$
The coefficient follows from the planar diamond count $1+2r(r+1)$. The exact calculation reflects to $x,y\ge0$, puts $n=x+y$, $s=n+\lfloor(r-n)/2\rfloor$ and maximizes $i(s-i)$ over $x\le i\le s-y$, calling that maximum M. With i positive X moves and s−i positive Y moves, the horizontal span is at most i, giving this upper bound on signed area. Negative Y, positive X, positive Y then negative X attain it. Reversing the order gives minimum xy−M. Adjacent swaps change area by at most one, so the number of attained residues is $\min(12,2M-xy+1)$. The code subtracts deficits from the fully occupied diamond. Only endpoints with xy below 11 need attention. Fourteen spare moves suffice for any residue by a near-square loop. The implementation also checks the exact product counts against independent breadth-first enumeration through ten steps.

By independence of the factors, full volume is $V(r)=\sum_{j=0}^r S(j)B(r-j)$ for S the exact extra-coordinate shell. In graph 2 the sum of S is $N^2$. In graph 3 every integer m has a unique decomposition $m=Na+b$ with $|b|\le32$. Its cost is $|a|+|b|$ because changing a by one or more cannot decrease the total. Thus $S(j)=2N$ beyond j = 32. In graph 4, $S(j)=4j$ for positive j. Summing gives respectively
$$
V_2(r)\sim24 N^2 r^2,\qquad V_3(r)\sim16N r^3,\qquad V_4(r)\sim8r^4.
$$
Different growth exponents preclude a graph isomorphism. All three balls at radius 32 contain exactly 8,611,112 vertices. From radius 2,048 to 4,096 the measured exponents $\log_2(V(2r)/V(r))$ are 2.02276, 3.01667 and 3.99930. The ordinary three-dimensional outcome requires one independent unbounded direction beyond XY and a finite central coordinate.

## Can the wrong graph give the right spectral dimension?

Let $L_G=2I-G-G^{-1}$ for a shift G. Keep the spatial part of the real clock equation $\phi_{tt}=-H\phi$ equal to $L_X+L_Y$ in XY. Use $L_W+L_U$ for the extra directions on graph 3. On graph 4 first take ordinary edges, then change just the extra energy to a sum of positive squares giving
$$
H_{\mathrm{extra}}=\kappa(L_W^2+L_U^2).
$$
This is a different finite-range dynamics using up to two graph edges. The underlying word distance stays fixed. The heat trace below measures spectral density. The fourth-order evolution operator need not correspond to a probability-preserving random walk.

For the local heat trace of H, the common XY factor has asymptote $1/(12\cdot4\pi t)$ at large t. Only the constant residue sector remains gapless, contributing weight 1/12. In each nontrivial sector the relation $XY=e^{i\theta}YX$ up to sign forces strictly positive energy. For normalized f, with $s=|1-e^{i\theta}|$ and XY energy E, the commutator expectation gives $s|\langle f,YXf\rangle|\le E$ by Cauchy-Schwarz on the two differences. The real part of the overlap is at least $1-E$, so $E\ge s/(1+s)$.

Write $\ell(q)=4\sin^2(q/2)$. Graph 3 contributes $\ell(q)+\ell(Nq)\sim(1+N^2)q^2$ to squared frequency. The only zero in a Brillouin period is q = 0. Its additional heat factor has leading form $[2\sqrt{\pi(1+N^2)t}]^{-1}$. On graph 4 with the new energy each independent direction has leading factor $\Gamma(1/4)/(4\pi(\kappa t)^{1/4})$, by integrating $e^{-\kappa t q^4}$. Their product has exactly the same exponent as the single graph-3 factor, for any positive κ. Choosing
$$
\kappa=\frac{\Gamma(1/4)^4(1+N^2)}{64\pi^3}=367.97999\ldots
$$
also matches the leading amplitude. The ratio of the full local heat traces, with graph 4 in the numerator, is 1.00001625 at t = 65,536. The identical XY factor cancels. At t = 16 the ratio is 0.21664. A wider measurement range distinguishes the examples. Directional tests can also distinguish ordinary linear dispersion from the quadratic frequency in each modified direction.

This spectral coincidence is sensitive to ordinary stiffness. Add $\epsilon(L_W+L_U)$ on graph 4. For every positive ε the quadratic term dominates the quartic term sufficiently close to zero momentum. Spectral dimension returns to four at $t\gg\kappa/\epsilon^2$. For ε = 0.1, the measured contribution of the two extra directions, plus the limiting two from XY, grows from 3.04007 over t = 64 to 256 to 3.99994 over t = $4^{15}$ to $4^{16}$. The script quotes these exponents using the exact numerical extra-coordinate factors and the asymptotic XY exponent. It does not approximate a finite-time XY correction by direct simulation.

Angular integrals use midpoint quadrature twice at resolutions differing by a factor of about two. The relative discrepancies are below $10^{-10}$. For the long-step model and ordinary stiffness the discarded tails have exponent at least 50 by the linear lower bound on the half-angle sine. Run python3 run.py to regenerate results.json using the standard library.
