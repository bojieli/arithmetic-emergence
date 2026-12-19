# A logarithmic correction to the exact addition threshold

For odd q, let $r_*(q)$ denote the least number of copies **per operand** permitting one exact deterministic output in the phase-addition model. Let $H$ denote binary entropy in bits, let $p_*>1/2$ solve $H(p_*)=1/2$, and set $c=(2p_*-1)^{-1}$. Then

$$
\boxed{r_*(q)=c q+\beta\log_2 q+O(1),\qquad
\beta=\frac{c}{2\log_2(p_*/(1-p_*))}.}
$$

Here $c=1.2821428876704\ldots$ and $\beta=0.21256451034745\ldots$. This strengthens the leading-order estimate in the preceding proof. The bounded remainder is not asserted to converge. The mechanism is a competition between a central binomial imbalance, of order $2^r/\sqrt r$, and a product of two boundary masses, of order $2^{2rH(p)}/r$. Their different powers of r force the logarithm.

## Two scales

Use the exact Fourier positivity criterion of the addition chapter. Write $B_i=\binom ri$ on $0\le i\le r$ and zero elsewhere, $M_{ij}=B_iB_j$, and let a bar denote summation over all lifts of a residue pair modulo q. Feasibility is equivalent to nonnegativity of the unique cyclic solution
$$
W_{ij}+W_{i-1,j-1}=2\overline M_{ij}.
$$
It suffices to investigate $5/4\le r/q\le 4/3$, since the two test points used below eventually lie in this interval and extra copies can be discarded. All implicit constants are uniform there for sufficiently large odd q. Put
$$
p=\frac12+\frac{q}{2r},\qquad
A=\frac{2^r}{\sqrt r},\qquad D=\frac{2^{2rH(p)}}{r}.
$$
We prove that feasibility requires $A\le K_1D$, and $D>K_2 A$ suffices, for fixed positive constants.

By Stirling's estimates, for $k/r$ bounded away from zero and one, $B_k$ lies between constant multiples of $2^{rH(k/r)}/\sqrt r$. In particular moving either boundary index $r/2\pm q/2$ by a bounded number of lattice units changes this scale by at most a constant factor. By symmetry and unimodality, $B_i B_j=O(D)$ whenever both indices have distance at least $q/2-O(1)$ from $r/2$. The same bound holds if $|i-j|\ge q-1$. Indeed, at fixed separation the product is maximized when the indices straddle the midpoint as symmetrically as possible, by log-concavity and symmetry. At such a maximizer both distances are at least $q/2-1$. These arguments avoid applying a uniform interior Stirling estimate at an endpoint.

For each diagonal the imbalance
$$
I_d=\sum_j(-1)^j B_{j+d}B_j
$$
has magnitude $\binom{r}{(r+d)/2}$ when $r+d$ is even and zero otherwise, by expanding $(x-x^{-1})^r$. Thus every $|I_d|=O(A)$ and choosing $d=0$ for even r or 1 for odd r gives $|I_d|$ bounded below by a positive constant times A.

## Necessity by signed cancellation

Fix that central d. Write $q=2k+1$, $L=\lfloor r/2\rfloor-k$, $J=L+q-1$. Summing the recurrence with signs $(-1)^{j-L}$ on $L\le j\le J$ cancels the interior and gives
$$
\sum_{j=L}^J(-1)^{j-L}\overline M_{j+d,j}=W_{J+d,J}.
$$
If feasible this belongs to $[0,2\overline M_{J+d,J}]$. Every lift of each boundary coordinate has distance at least $q/2-2$ from the binomial center. Each has only a bounded number of lifts in the support, so the right-hand side is $O(D)$.

Expand the left-hand side into intervals of terms $B_{j+d+nq} B_{j+mq}$ with integers n,m. Only boundedly many pairs contribute because $r/q$ is bounded. The primary interval $n=m=0$ agrees with $(-1)^L I_d$ up to two omitted tails. In either tail both coordinates are at distance at least $q/2-2$ from the center. The same is true for $n=m\ne0$ within the chosen window. For $n\ne m$ the separation is at least $q-1$. Thus every individual term in these error intervals is $O(D)$.

Crucially, each interval is alternating in sign with unimodal absolute values. The products are log-concave on an interval of support. Splitting at a mode and pairing terms on each side bounds the absolute sum by twice the maximum term, with no factor of q. There are only boundedly many intervals. Hence $|I_d|=O(D)$, proving necessity.

## Sufficiency by choosing lifts at the corners

On the unfolded diagonal $i=j+d$, put $m_j=B_{j+d}B_j$ and $h=\lfloor(r-d)/2\rfloor$. Use the nonnegative provisional solution
$$
U_{j+d,j}=\begin{cases}
2(m_j-m_{j-1}+\cdots),& j\le h,\\
2(m_{j+1}-m_{j+2}+\cdots),& j>h.
\end{cases}
$$
Its recurrence defect is confined to $j=h+1$ and has magnitude $2|I_d|$. **Only diagonals in one residue class can affect a given folded weight.** There are at most $1+\lfloor2r/q\rfloor$ such diagonals with $|d|\le r$. The inverse on an odd cyclic diagonal has entries of magnitude $1/2$. Hence $|W_{ij}-\overline U_{ij}|=O(A)$ uniformly.

We show that every folded U is bounded below by a positive constant times D. First choose lifts i,j nearest $r/2$, breaking ties arbitrarily. Write
$$
s=q/2-|i-r/2|,\qquad t=q/2-|j-r/2|.
$$
These numbers lie in $[0,q/2]$. The leading term of U uses either $(i,j)$ or $(i+1,j+1)$. All candidate indices stay uniformly in the interior of the binomial support, even after the alternative lifts below. A unit step changes masses by bounded factors in this region.

**Away from a corner.** Concavity along the chord from $p$ to $1/2$ yields
$$
rH(i/r)\ge rH(p)+\lambda s,\qquad
\lambda=2(r/q)(1-H(p)).
$$
The same holds with j,t. The infimum of $\lambda$ over the stated ratio range is positive. Therefore the leading mass is at least a constant times $D 2^{\lambda(s+t)}$. The first alternating difference retains at least a fraction $(r+1)^{-2}$ of that mass. On the left the second-to-first ratio is $ij/[(r-i+1)(r-j+1)]<1$ since $i+j\le r$. On the right it is $(r-i-1)(r-j-1)/[(i+2)(j+2)]<1$ since $i+j>r$. Both have integer denominators at most $(r+1)^2$, and all further terms contribute nonnegatively in pairs. If $s+t\ge K\log_2 r$ with $K>2/\inf\lambda$, this proves the desired lower bound.

**At a corner.** Otherwise both distances s,t are $O(\log r)$. For lifts on the same side of the center, both indices lie near the same edge. If they lie on opposite sides, translate the coordinate with the smaller of s,t by q toward the opposite edge, retaining its residue. After translation the two coordinates are on the same side. Their distances from the midpoint are $q/2+\min(s,t)$ and $q/2-\max(s,t)$. For either choice of same-side lifts, denote their signed inward displacements from that edge by $s',t'$. They satisfy $s'+t'\ge0$ and $|s'|+|t'|=O(\log r)$. By Taylor expansion and symmetry the sum of the two entropy exponents is
$$
2rH(p)-H'(p)(s'+t')+O((\log r)^2/r)\ge 2rH(p)-O(1).
$$
Since $H'(p)<0$, the linear correction cannot hurt. The leading mass is therefore bounded below by a constant times D. Both indices now lie near the lower edge or both near the upper edge. The second-to-first ratio in the appropriate alternating sum equals $((1-p)/p)^2+O(\log r/r)$, bounded uniformly below one. Thus a constant fraction of the leading mass survives. Since all lifts contribute nonnegatively, the same lower bound holds after folding. This finishes sufficiency.

## Extracting the threshold

Write $F(r,q)=2rH(p)-r$. Then
$$
\log_2(D/A)=F(r,q)-\tfrac12\log_2 r.
$$
At $r=cq$, F vanishes and its derivative in r is $b=-H'(p_*)/c>0$. Its second derivative is uniformly $O(1/q)$ in the ratio range. For $r=cq+(2b)^{-1}\log_2 q+u$ with bounded u,
$$
\log_2(D/A)=bu-\tfrac12\log_2 c+o(1).
$$
Choose a sufficiently large fixed positive and negative displacement, rounding outward to integer r. The two tests above give feasibility on the upper side and impossibility on the lower side. Monotonicity proves the announced expansion.

## Independent numerical check

The 59 entries in redundancy.json cover odd moduli from 3 to 511, with gaps beyond 101. I recomputed all 118 minima at the reported threshold and one copy below it. On each folded diagonal I propagated the recurrence backwards once starting with zero. The resulting affine map has slope −1, so its fixed point is half the output at zero. A second backward traversal from that exact integer fixed point recovered all weights. The minima matched the saved values exactly in every case. This verifies the numerical table independently of the forward traversal used by redundancy.py.

|q|Minimum r|Residual after subtracting both terms|
|---:|---:|---:|
|3|3|−1.183335|
|11|14|−0.838924|
|41|52|−1.706684|
|101|129|−1.911731|
|127|163|−1.317693|
|255|327|−1.645752|
|511|657|−0.087497|

The smallest and largest residuals were −2.201201 at q=81 and +0.010683 at q=447. Neither coefficient was fitted to these data. The observed range is not a certified bound for larger q. The coefficient of the logarithm is small, and a bounded remainder can mask it over this range. The proof, not the numerical trend, identifies the second term.

To repeat the check in the folder containing redundancy.json, save the following as a Python script or run it with standard Python 3.10+.

    import json, math
    rows = json.load(open('redundancy.json'))
    lo, hi = 0.5, 1.0
    for _ in range(52):
        p = (lo+hi)/2
        H = -p*math.log2(p)-(1-p)*math.log2(1-p)
        if H > 0.5:
            lo = p
        else:
            hi = p
    c = 1/(2*p-1)
    beta = c/(2*math.log2(p/(1-p)))
    residuals = []
    for row in rows:
        q = row['q']
        r0 = row['copies_per_side']
        residuals.append((r0-c*q-beta*math.log2(q), q))
        for r,key in [(r0,'minimum_numerator'),
                      (r0-1,'minimum_numerator_previous')]:
            P = [sum(math.comb(r,i) for i in range(j,r+1,q))
                 for j in range(q)]
            least = None
            for j in range(q):
                mass = [P[k]*P[(j+k)%q] for k in range(q)]
                w = 0
                for y in reversed(mass):
                    w = 2*y-w
                assert w%2 == 0
                start = w = w//2
                for y in reversed(mass):
                    w = 2*y-w
                    least = w if least is None else min(least,w)
                assert w == start
            assert least == row[key]
    print(len(rows), min(residuals), max(residuals))
