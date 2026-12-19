# Can the field change how a probe travels?

A localized change in the background altered the differential response by 23.63% after 28 ticks. Yet every first arrival had exactly the same time and coefficient. The microscopic update explains both observations. The background changes the local restoring force while every link keeps its original weight. This test finds no source-dependent change to the bare propagation operator.

## Shared rule and backgrounds

Take coordinates $(x,y,z,w)$ with periods $(10,10,5,9)$. The three forward edges advance $x$, advance $y$ while adding $x$ to $z$, or advance $w$. Their inverses give six neighbors. With unit spacing, time step $0.2$ and $a=0.04$, evolve the real field
$$
U_{n+1}=2U_n-U_{n-1}+a\big[\Delta_G U_n-U_n+0.1U_n\log U_n^2\big],
\qquad (\Delta_G U)_i=\sum_{j\sim i}(U_j-U_i).
$$
The nonlinear term is zero at zero. Initialize both time slices to the same profile. Use uniform amplitudes 0.5 and 2 and a localized excess $0.5+1.5\exp(-d^2/6)$, where $d$ is distance from the origin. All three evolve freely. The localized excess is an initial condition, with no external mass or prescribed gravitational potential.

## First arrival and the next tick

Compare two runs with identical previous slices, differing initially only by $\epsilon$ at the origin. At vertex $i$ of distance $d$, let $N_i$ count shortest paths. Before tick $d$ the difference vanishes. At tick $d$ it equals
$$
\delta U_d(i)=\epsilon a^d N_i .
$$
At that earliest tick, both onsite histories still agree at the preceding times. Only neighbors a step closer to the origin can transmit the difference. Summing their contributions proves the formula by induction for any finite perturbation, even across zeros. The time of earliest nonzero support need not be a detectable arrival time. The coefficient contains the small factor $0.04^d$.

For differential probes on nonzero backgrounds the exact tangent equation is
$$
v_{n+1}(i)=a\sum_{j\sim i}v_n(j)+b_n(i)v_n(i)-v_{n-1}(i),\qquad
b_n(i)=2-a[6+\mu_n^2(i)],\quad \mu_n^2=0.8-0.1\log U_n^2.
$$
The derivative is singular at zero. The smallest sampled absolute background amplitude was 0.000293 to three significant figures. Set $v_0$ to a unit impulse and $v_{-1}=0$. At the next tick,
$$
v_{d+1}(i)=a^{d+1}(A^{d+1})_{i0}
+a^d\sum_{\text{shortest paths }P}\sum_{k=0}^d b_k(P_k),
$$
where $A$ is the adjacency matrix. The first term counts walks using only links, including those allowed by the odd W cycle. The second counts paths with a single onsite update. The previous-slice term costs two ticks and cannot contribute yet. This isolates the first dependence on the source.

## Numerical and positive controls

Run `python3 run.py` using the standard library. On all 4,500 sites across three backgrounds the maximum relative first-arrival error in the tangent solver was $2.3\times10^{-16}$ or less. The next-tick error divided by $a^dN_i$ stayed below $10^{-14}$. For an independent check we evaluated the full nonlinear rule with positive and negative perturbations of sizes $10^{-4},10^{-5},10^{-6}$. At $10^{-5}$ the centered difference agreed with the tangent field within $2.2\times10^{-9}$ relative Euclidean error through tick 28. This check concerns the whole response. Tiny individual distant arrivals can be lost in subtraction. Repeated runs produced identical JSON.

At tick 28 the response for the localized excess differed from the low uniform case by 23.63% in Euclidean norm relative to the low case. The high uniform case differed by 34.60%. The earlier calculation returned the state one update after the last recorded sample. Its 22.96% and 36.39% figures apply at tick 29, now stored separately. The graph diameter is 14, so these late responses include propagation around the finite graph.

For a deliberately modified probe, replace each Laplacian link weight with
$1-0.1[U_i^2/(1+U_i^2)+U_j^2/(1+U_j^2)]$ on the same histories. The earliest tick remains unchanged but the first-arrival coefficients at distance 14 fall to 74.31%, 21.20% and about 54.43% of baseline for the low, high and localized cases. Thus timing alone would miss a link change which the coefficient detects.

## Dispersion and scope

On a uniform slice of amplitude $F$, measure the one-step tangent eigenvalue by finite differences of the nonlinear update on W harmonics. The frozen dispersion relation is
$$
4\sin^2(\omega\,\Delta t/2)/\Delta t^2
=\mu^2(F)+4\sin^2(k/2),\qquad k=2\pi j/9 .
$$
Fit the intercept and slope in this lattice variable with $j=0,1$. For $F=0.5,1,2$ the intercepts are 0.93863, 0.8 and 0.66137. Every slope is one to within $10^{-9}$. The three held-out harmonics per case give maximum absolute residual below $3.4\times10^{-9}$. The continuous interpolation of this frozen dispersion gives group speed at $j=1$ increasing from 0.546 to 0.608. Those speeds describe a local dispersion estimate. The actual evolving backgrounds do not have time-independent normal frequencies.

The source-dependent mass term is sufficient to explain these signals. A conformal geometry can preserve causal cones, and effective dynamics of coarse-grained modes could differ from the single-step rule. This experiment cannot settle those alternatives, universal clock behavior or gravitational field equations. It specifically excludes a background-dependent microscopic link coefficient for the shared rule.
