# The asymptotic cost of an exact phase product

**A refinement for odd moduli.** In the same one-output model as the certificate chapter let $r_\times(q)$ be the least per-side copy count. The following argument gives a second-order term, with natural logarithms,

$$
r_\times(q)=\frac{2q^2}{\pi^2}\left[\log q+\log(2\lambda/\pi)\right]+O(q),
\qquad 2.78047778<\lambda<2.78047780.
$$

The additive constant inside brackets is approximately 0.57104007. The finite error estimates below are intentionally conservative. Small-q exact thresholds come from independent sign tests. This derivation is an internal mathematical result for the specified model, with no priority claim.

## Why local couplings matter

Write $c=\cos(\pi/q)$, $m=\sin(\pi/(2q))$, $u=c^r$, $s=u/m$. The two-label principal minor comparing $(0,(q-1)/2)$ with $(1,(q-1)/2)$ requires $s\le1$. This gives the leading lower bound. The more demanding test is collective positivity of the full environment matrix W.

Index W by $x=a-q/2$, $y=b-q/2$, using integer labels from 0 through q−1. Its diagonal is one. Adjacent horizontal labels have entry $-u/\sin(\pi y/q)$, and vertical labels interchange x,y. Retain all nearest neighbors including periodic seams and write

$$
W=I+sK_q+D .
$$

Horizontal entries of $K_q$ are $-m/\sin(\pi y/q)$ away from the seam. Multiply this by $(-1)^{r+b}$ across the horizontal seam because the difference of the lifted labels is q−1 instead of 1. The vertical rule interchanges a,b and x,y. All magnitudes are at most one.

For $s\le1$ and odd $q\ge129$, the symmetric residual obeys $\|D\|\le8/q$. Indeed, for cyclic distance $k\le(q-1)/2$, $\cos^r(k\pi/q)\le u^{k^2}$. This follows by integrating the increasing function $\tan(t)/t$ against t to bound $-\log\cos(t)$. A coordinate's contribution at distances at least two is at most $2L$ with $L=u^4/(1-u)$. All target denominator magnitudes are at least m. The absolute residual row sum is bounded by

$$
\frac{4u^2+4(1+2u)L+4L^2}{m}\le 8/q,
$$

using $u\le m\le\pi/(2q)$. This estimate also proves eventual feasibility at each fixed odd q by letting r grow and the off-diagonal entries decay.

## Limiting operator and a uniform error bound

On the half-integer square lattice $(\mathbb Z+1/2)^2$ let K have symmetric nearest-neighbor edge weights $-1/(2y)$ horizontally and $-1/(2x)$ vertically. Its absolute row sums are bounded by four. Parity of the sum of the coordinates conjugates K to −K, so $\lambda=\|K\|$ is also the top Rayleigh supremum of −K. Define $\lambda_q$ as the largest eigenvalue of $-K_q$.

For nonseam interior edges the difference of the two weights is bounded by $\pi^3/(48q)$: with $t=\pi|y|/q$ and $t_0=\pi/(2q)$ their unsigned ratio is $\operatorname{sinc}(t_0)/\operatorname{sinc}(t)$, where $\operatorname{sinc}(t)=\sin(t)/t$. This ratio lies between 1 and $1+\pi t^2/12$ by $\operatorname{sinc}(t)\ge2/\pi$ and $1-\operatorname{sinc}(t)\le t^2/6$. Multiply by $1/(2|y|)$ and use $|y|\le q/2$. The comparison on any interior square therefore costs at most $\pi^3/(12q)$ in norm.

For either operator and a normalized test vector, consider cuts around the square $|x|,|y|<R$ with integer $\lceil q/8\rceil\le R\le \lfloor q/4\rfloor$. There are at least $q/16$ choices. Each site belongs to the incident boundary layers of at most two cuts, hence some cut has total squared mass on those layers at most $32/q$. Removing the crossing edges changes the quadratic form by at most $64/q$: each site has at most two crossing edges, all weights have magnitude at most one, and $2|ab|\le|a|^2+|b|^2$. The outer block on either lattice has norm at most $2+4\pi/q$ by absolute row sums. At least one coordinate has magnitude at least $q/8$, making the two edges controlled by this coordinate at most $2\pi/q$ each, including the seams.

Apply the comparison in both directions, extending central test vectors by zero. Each Rayleigh supremum is at most the larger of the other supremum plus $\pi^3/(12q)$ and the outer bound, plus $64/q$. The numerical lower certificate $\lambda>2.78$ below exceeds $2+(4\pi+64)/q$ for $q\ge129$. Consequently

$$
|\lambda_q-\lambda|\le 67/q,
\qquad |\lambda_{\min}(W)-(1-s\lambda)|\le75/q .
$$

No convergence assumption about seam signs or a unique extremal eigenvector is needed.

## Threshold and the certificate for λ

For odd $q\ge129$, success requires $s\le(1+75/q)/\lambda$ and is guaranteed when $s\le(1-75/q)/\lambda$. Both comparison values are below one. Therefore the exact threshold lies between the ceilings of

$$
\frac{\log(\lambda/m)-\log(1+75/q)}{-\log c}
\quad\text{and}\quad
\frac{\log(\lambda/m)-\log(1-75/q)}{-\log c}.
$$

Expanding $m$ and $-\log c$ gives the claimed $O(q)$ remainder.

For the numerical constant, let $K_R$ denote the compression of K to $|x|,|y|<R$. Let B be diagonal there, containing at each site the sum of absolute edge weights crossing outside. Bounding each crossing by the sum of its two endpoint squares gives

$$
\lambda_{\max}(K_R)\le \lambda\le
\max\left\{\lambda_{\max}(K_R+B),2+\frac{2}{2R+1}\right\}.
$$

The second quantity in the maximum bounds the exterior block with its own added boundary diagonal: its row sums are no greater than the original absolute row sums there. On this lattice the two exterior directions controlled by the large coordinate each have magnitude at most $1/(2R+1)$.

At R=12, python3 spectral.py checks that $2.78047778 I-K_R$ has a negative pivot after 563 positive ones, while $2.78047780 I-K_R-B$ has all 576 strictly positive pivots. It uses exact rational entries enclosed by the certificate chapter's 192-bit dyadic arithmetic. The leading Schur eliminations preserve the half-bandwidth 24 because the pivot row has no entries further to the right. The archive spectral.json stores every pivot interval. This verifies the bracket for the infinite operator with no fitted extrapolation.
