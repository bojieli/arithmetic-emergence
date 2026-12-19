# Can the arithmetic refinement and the moving pair keep the same internal frequency differences?

The mobile pair in the interactions study used fixed period 12. The arithmetic embedding in rigidity instead gives $P_n=12n^2$ when all marked refinements are retained without extra turns, with spacing $h=1/n$. A period-12 model at every resolution cannot preserve the marked arithmetic even under doubling. Here we impose the quadratic period on the pair and use the same binding $U=8/h$ and shared energy subtraction.

## Three choices of what to hold fixed

A constituent in harmonic $j_n$ has phase per unit cell $B_n=2\pi j_n/P_n$. The other carries the opposite phase. Write $s_n$ for the pair's squared rest frequency minus the neutral pair's squared rest frequency. The expansion in interactions gives
$$
s_n=1-\cos B_n+O(h^2).
$$
The bound on the remainder is uniform in phase from the closed-walk series with absolute hopping norm at most 12. This formula alone cannot resolve an order $h^4$ signal.

* Keeping harmonic one gives a narrowing split. At resolutions 4, 8, 16, 32, 64 and 128 the ratio $s_n/[1-\cos(2\pi/P_n)]$ falls from 1.10193 to 1.000092. The split at 128 is $5.1070\times10^{-10}$. These values support the fourth-power law.
* Keeping phase $2\pi/12$ instead gives $s_{128}=0.133986$. Its continuum splitting survives, but this changes the phase of a coarse rectangle after doubling.
* A genuine exception on a restricted refinement chain is $j_n=P_n/3$. Under doubling the phase on a coarse square is multiplied by 4, leaving it unchanged modulo a full turn. The split tends to 1.5. Tripling breaks this identification.

## Obstruction for all integer refinements

Require an observer to track the same constituent character on every marked coarse rectangle. Replacing each edge by r copies requires $r^2 B_{nr}=B_n$ modulo $2\pi$. Assume the splitting converges along the complete sequence. Then $\cos B_n$ converges to some $\cos a$. Since $\cos(r^2 B_{nr})$ is a continuous polynomial in $\cos B_{nr}$, one obtains $\cos(r^2a)=\cos a$ for every r. Doubling already implies that $a/(2\pi)$ has reduced denominator dividing 3 or 5. Applying the refinement with r equal to that denominator forces $\cos a=1$. Thus **every convergent split under these hypotheses vanishes**. Allowing the sign of the character to reverse leaves the cosine argument unchanged.

This constraint concerns the constituent phase, which is measurable only if individual constituents can be probed. A neutral pair alone sees no common rectangle phase. Preserving the arithmetic of the graph does not by itself impose preservation of this particular observable.

## Direct bound for fixed harmonic

At zero momentum the neutral relative ground state f is real, positive, normalized and even. Its eigenvalue lies below −U, and the orthogonal spectral gap is at least $U-12$. The commutator of the X position with the hopping Hamiltonian has norm at most 4. Applying the gap inequality to Xf gives $\|X f\|\le4/(U-12)$, and similarly for Y. Exponential decay of the bound state follows from the convergent hopping series below the free spectrum, justifying these moments.

The absolute hopping bound gives $E_B\ge E_0$. Evaluating $H_B-H_0$ on f and using $1-\cos t\le t^2/2$ on the X and Y bonds gives
$$
0\le E_B-E_0\le \tfrac12 B^2(\|Xf\|^2+\|Yf\|^2)\le16 B^2/(U-12)^2.
$$
For the prescribed scaling this already proves vanishing. A sharper estimate follows from the first-return series. Every length-l return contains l cosine factors with arguments at most $l |B|/2$. The difference of their product from one is at most $l^3B^2/8$ by telescoping. Length two has no difference, and the coefficient at length four gives exactly $128(1-\cos B)$. For the remaining lengths the absolute tail in the binding shift is $O(B^2/U^5)$ as U grows, using at most $12^l$ total absolute weight. The implicit equation for the energy contributes a relative $O(U^{-2})$ through its derivative. Hence $s_n=(1-\cos B_n)+O(h^2B_n^2)$ for small phases, giving $s_n\sim \pi^2/(72n^4)$ for harmonic one.

## Independent computation

The program eliminates the contact site and accumulates paths from the origin until their first return. Reflection and exchange symmetry permit folding X and Y. At binding energy magnitude s the shift satisfies $s-U=\sum_l C_l/s^{l-1}$ with $C_l$ the weighted first returns. After even length L the omitted contribution is bounded by $24(12/U)^L/[U(1-12/U)]$ since the squared contact hopping norm is 24. The full resolvent shift decreases with s, so the residual bounds the root error. The saved tail is a truncation bound for the splitting, excluding rounding. We used 48-digit decimal arithmetic, a cosine series, and lengths 20 through 50. The code checks the variational bound, positive splits and modular consistency controls. It uses no finite relative-coordinate box.
