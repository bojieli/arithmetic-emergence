# Counting counter states from a single local impulse

**The first two returns of a scalar impulse can reveal the total counter size even when the weak links reach only a fraction of those states.** In the weak-field limit the ratio of two quadratic responses removes the unknown coupling. An exact rational calculation proves that this ratio is strictly decreasing in total size on the three tested geometries. The distinction is small, and a detector that ignores higher orders fails for stronger impulses.

The unit loop changes the counter by q modulo m. Its order is $\rho=m/\gcd(m,q)$. With every other term turned off, linear propagation stays inside one of the $\gcd(m,q)$ components. The nonlinear force in this law averages over **all m slots** at each spatial position. Its normalization is one reason the local signal depends on m. This is evidence for hidden cardinality given that force law and a calibrated impulse. It does not derive the averaging rule from the weak graph, distinguish arbitrary hidden structures or determine a group operation.

## Experiment and results

The three arrays are $12^3$, $14\times14\times10$ and $18\times18\times10$, before the counter dimension. The experiment includes the eleven R215 graph settings and separate $12^3$ cases spanning m=1…16. Change only a single real displacement to h with zero momentum. Read that same scalar after one and two ticks. The detector receives the spatial periods and the measured initial h. It receives no slot averages, q, m or actual coupling. The known-coupling comparator assumes γ=.032. The pulse is repeated with opposite sign only for the explicitly paired detector.

- **Weak field.** Subtract the predicted free return at each tick and divide the second residual by the first. At h=.01 and .1 this identified all 38 active cases at each strength. All eleven zero-coupling controls at each strength abstained. A fresh h=.01 control study removed the sixth-power potential, retained the bond interaction and independently varied γ. All 27 active sizes were recovered. All 27 controls with both nonlinear terms disabled stayed silent. Thus the quadratic bond response alone carries the information.
- **Higher amplitude.** The leading-order ratio gave zero correct accepted results among 38 active cases at h=1 and again at h=4. It returned 28 and 17 wrong answers respectively. The full nonlinear inversion below recovered 46 of 49 cases at h=1 and all 49 at h=4, including eleven γ=0 cases. All accepted h=4 coupling estimates were within $7.28\times10^{-13}$ of their inputs. Peak physical displacement was .5.
- **One-tick ambiguity.** At known γ=.032, one reading identified all eleven original graph settings at each strength. With unknown γ an exact confound is possible. For h=4 on the same spatial geometry, $(m,q,\gamma)=(3,1,.032)$ and $(6,2,.0442917882970\ldots)$ have the same loop order and the same first reading by construction. The two full simulations differed by $4.44\times10^{-16}$ there. Their second readings differed by $1.895\times10^{-6}$. At h=4 the median number of allowed sizes after the first reading was 13 of 16.
- **Measurement precision.** At h=.1 the smallest sufficient independent per-reading error bound for maintaining the ratio decisions was only $7.91\times10^{-14}$ in normalized displacement units. At h=.01 it was $8.22\times10^{-16}$. These are conservative margins on the recorded data with h exact. In the 27 random-coupling h=4 cases, independent Gaussian reading noise of standard deviation $10^{-11}$ left eight correct and nineteen silent under the full two-reading gate. Without abstention all 27 nearest choices were correct. At $10^{-9}$ all abstained and 24 nearest choices were correct. The candidate class and gate matter.

## Why two samples can remove the unknown coupling

Use the spatial weighted Laplacian L on means, with unit weight k and fifth weight J. Let $P=I-L/C$, $C=12(1+K)$, $k=K/64$, $J=1+K-k$ and $K=.20890894205034952$. Let $X_n$ be the free unit point response with spatial transport only. For these two ticks the return at the initial scalar equals $X_n(0)$ in the free model. The first charged shell is confined to the coordinate axes through the point. Two nonzero sites on this shell that are neighbors are collinear or include the origin. Their counter shifts agree under transport along the same axis. There is no enclosed mixed-axis loop on these paths. For y crossings, $m\mid qL_y$ ensures transport is consistent around a full period.

At fixed nonzero γ the one-site reading is
$$
u_i(h)=hX_i(0)+\frac{\gamma h^2}{m^2}\left[(m-1)A_i+B_i\right]+O(h^3),\qquad i=1,2.
$$
The first residual uses two groups of terms. The first reflects the charge variance and the deviation of the occupied slot from its mean. The second reflects the smoothed spatial mean alone. With $V=PX$, $\nabla_{ij} f=f_i-f_j$ and the positive bond weights $w_{ij}$ of .8k for unit steps and .2k for fourth steps, their unscaled forces are
$$
F_A(X)=P\left[\tfrac12\sum_j w_{ij}(\nabla_{ij}X)^2\right]
+\sum_j w_{ij}(V_i+V_j)\nabla_{ij}X,
$$
$$
F_B(X)=P\left[\sum_j w_{ij}\left((V_i+V_j)\nabla_{ij}V+\tfrac12(\nabla_{ij}V)^2\right)\right].
$$
Advance two zero-initialized forced fields with the same free recurrence, using $g_n F_A(X_n)$ and $g_n F_B(X_n)$ inside the kick. Their origin readings give A and B. In particular the response has two different contributions to its m dependence. If their time profiles were proportional, the ratio would be constant and the method would fail.

For $R=(u_2-hX_2)/(u_1-hX_1)$ the limit and its derivative are
$$
R_0(m)=\frac{(m-1)A_2+B_2}{(m-1)A_1+B_1},\qquad
R_0'(m)=\frac{A_2 B_1-A_1 B_2}{((m-1)A_1+B_1)^2}.
$$
On the three arrays $A_1,B_1>0$ and $A_1B_2-B_1A_2>2\times10^{-9}$. For example on $12^3$, the determinant is $2.34759\times10^{-9}$, and $R_0$ decreases from 3.33071 at m=1 to 3.22587 at 16. The smallest adjacent gap among those candidates is .00012585. As m increases the gap falls asymptotically as $1/m^2$. The detector accepts a nearest ratio only within 45% of its separation from the closest other candidate and requires a first residual above $10^{-14}$.

The determinant certificate uses rational arithmetic. Put $x=1/r$ for the known second carrier factor r, so $125/126<x<1$. Write $a=F_A(\delta)$, $b=F_B(\delta)$ for the spatial delta, $U=\delta-xL\delta/50$. The first responses are $xa/50,xb/50$. At the second tick their common multiple cancels in the determinant. With all quantities on the right evaluated at the origin,
$$
A_1B_2-B_1A_2=
\frac{aF_B(U)-bF_A(U)-x^2(aLb-bLa)/50}{1250}.
$$
This polynomial has degree at most two and vanishes at zero. Evaluating it exactly at ±1 determines both coefficients. The lower bounds in proof.txt and certificate.json use the written decimal K as an exact rational. This proves the sign for these three spatial geometries in the quadratic limit. Finite h changes the ratio.

## Exact first return and the second-reading test

Let $\alpha=P\delta$, $\mu=h/m$, $\varphi_i=\alpha_i/\sqrt{1+\mu^2\alpha_i^2}$ and $d_i=(1+\mu^2\alpha_i^2)^{-3/2}$. Let $\delta_i$ denote the source indicator. Direct slot averaging gives
$$
G=\mu^2\left[(m-1)\sum_j w_{0j}(\varphi_0+\varphi_j)
+\sum_i\alpha_i\sum_j w_{ij}
\left((\varphi_i+\varphi_j)\nabla_{ij}\alpha
+\tfrac12d_i[(\nabla_{ij}\alpha)^2+(m-1)(\nabla_{ij}\delta)^2]\right)\right].
$$
With $D=.02/r$ and $\ell=1-6D(k+J)$,
$$
u_1(h)=\ell h+D\gamma G-D\epsilon^4(h/m)^5\sum_i\alpha_i^6.
$$
The G term is even. Opposite launches isolate the odd residual, proportional to $m^{-5}$. This alternative uses two launches but only one postlaunch tick. It passed all 49 cases at h=4 and only five at .1. Its signal disappears when the sixth-power potential is removed.

For a single launch with unknown coupling solve the last equation for γ for every candidate size. Keep values in [0,.08] with $10^{-8}$ numerical slack. For each retained value predict the second reading using separate mean and one-slot deviation fields. The squared charge difference contributes variance $(m-1)(\nabla c)^2/m^2$ where c is the amplitude of the transported one-slot deviation. This reduction applies through the second return by the axial support argument above. It need not remain valid after the wave spreads around a loop. Require a second-reading residual below $10^{-11}$ and a gap above $10^{-13}$. The analytic first response and the independently reduced first two responses agreed with the full simulations to within $4.45\times10^{-16}$ and $8.01\times10^{-16}$ respectively.

## Reproduction

Run `sh replay.sh` to re-evaluate the stored records and repeat the quadratic control and exact proof. Run `sh replay.sh --fresh` to regenerate the primary shuffled trajectories as well. Files use C++17 and Python standard library only. The protocols are protocol.md and quadratic.md. The R215 simulator copies are adapted to variable m, replacing fixed modular padding and using the linear twist qx in all added tests. The first predictions are committed before using the key for scoring. The quadratic analysis followed the exact tests, and the additional validation uses newly drawn strengths. The code has no external blinding authority. The outputs summary.txt, ratio.txt and proof.txt retain both successful and failed settings. Each method in summary.txt lists correct, wrong, silent and correct if always choosing the nearest feasible candidate. Only the fixed panel supplies the nominal coupling assumed by the first method. Numerical hashes are environment-specific.

