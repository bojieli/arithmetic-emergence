# Exact coverage of every multiplication label at the first nonzero copy count

**Proposition.** Let $q\ge2$, $r=\lfloor q/2\rfloor$, and $m=q-1-r$. For the witness in chirp.py there is a single heralded operation using r copies of **each** input that, for **every** pair of labels, has strictly positive probability of returning the equatorial qubit for their product modulo q. This holds for even, odd, prime and composite q. The proof is algebraic. Positivity alone offers no practical lower bound independent of q.

## Construction and threshold

Use $\omega=\exp(2\pi i/q)$ and for real t adopt $\omega^t=\exp(2\pi i t/q)$. Write

$$
P(x)=\prod_{s=1}^{m}(x-\omega^{-s})=\sum_{i=0}^{m}p_i x^i,
\qquad g_k=P(\omega^k).
$$

Pad p by zeros to length q. Both p and g vanish outside $S=\{0,\ldots,r\}$, and $g_r\ne0$. Define the two output amplitudes on inputs a,b by

$$
A(a,b)=\sum_{i,j}p_i p_j\omega^{ij+ai+bj}
=\sum_i p_i g_{b+i}\omega^{ai},\qquad
B(a,b)=\omega^{ab} A(a,b).
$$

In the Fourier convention $B(a,b)=\sum_{u,v}\widehat B_{uv}\omega^{au+bv}$, summing first over a gives $\widehat B_{uv}=q^{-1}\omega^{-uv}g_u g_v$. Hence both output functions have the allowed rectangular frequency support. In the normalized symmetric basis of r identical equatorial qubits the weight of frequency i is $v_i=\sqrt{\binom ri/2^r}$. Take the two rows of the success operator to be $\widehat A_{ij}/(v_i v_j)$ and $\widehat B_{ij}/(v_i v_j)$ on $S^2$, divided by their joint Frobenius norm L. This is a contraction, with success probability $2|A(a,b)|^2/L^2$.

To see the need for this many copies, take any success Kraus operator producing a pure exact target, including zero amplitude on rejected labels. Its two amplitudes satisfy the same relation between A and B. For a putative smaller r, let $H_{ij}=\omega^{-ij}\widehat A_{ij}$. The identity for the general B becomes

$$
q\,\omega^{uv}\widehat B_{uv}=\sum_{i,j} H_{ij}\omega^{iv+ju}.
$$

Thus the polynomial on the right has degree at most r in each variable and vanishes whenever $v\notin S$, for every u. If $r<\lfloor q/2\rfloor$, there are $q-r-1>r$ such roots. Interpolation first in $\omega^v$, then in $\omega^u$, forces $H=0$. This argument only uses distinct complex roots, so compositeness does not change the threshold. To attain the threshold on every label we still need to show that A never vanishes.

## Nonvanishing by a three-term recurrence

Set $\delta=r-m\in\{0,1\}$, $h=(q-1)/2$, $s_t=\sin(\pi t/q)$ and $c_t=\cos(\pi t/q)$. For each fixed b write $A_j=A(j,b)$ and $d_i=p_i g_{b+i}$. The identity

$$
(1-\omega x)P(\omega x)=(1-\omega^{m+1}x)P(x)
$$

follows by cancellation of common factors. Comparing coefficients, then evaluating at $x=\omega^{b+i-1}$, yields

$$
(1-\omega^i)(1-\omega^{b+i})d_i
=(\omega^{m+1}-\omega^i)(1-\omega^{m+b+i})d_{i-1}.
$$

This includes the endpoint identities $i=0,m+1$ with zero padding. No division by potentially vanishing factors was used. Multiply by $\omega^{(j-1)i}$ and sum. Using $2m+1=q-\delta$ gives

$$
(1-\omega^{m+j}) A_{j-1}
+\omega^b(1-\omega^{m+1+j}) A_{j+1}
=\big[1+\omega^b-\omega^j(1+\omega^{b-\delta})\big]A_j.
$$

**Reduction to half the grid.** Conjugating the coefficients of P gives $\overline{p_i}=\omega^{(m+1)(m-i)}p_i$ by transforming its roots. Also $\overline{g_k}=(-1)^m\omega^{m(m+1)/2-mk}g_k$ by conjugating its individual factors. Therefore $\overline{d_i}=\lambda_b\omega^{\delta i}d_i$ with $|\lambda_b|=1$ independent of i. It follows that $|A(j,b)|=|A(\delta-j,b)|$. Symmetry of A exchanges the labels. Modulo q these reflections let us restrict both labels to $0,\ldots,r$.

**Downward propagation.** For $0\le b\le r$ set $R_j=\omega^{-j(h-b)/2}A_j$. Substitution and $1-\omega^t=-2i\omega^{t/2}s_t$ give

$$
s_{m+j}R_{j-1}=D_jR_j+s_{m+1+j}R_{j+1},
\qquad
D_j=i\left(c_b\omega^{-(j-\delta/2)/2}-c_{b-\delta}\omega^{(j-\delta/2)/2}\right).
$$

For $1\le j\le r$ the first sine coefficient is positive, the second is nonnegative, and

$$
\operatorname{Re} D_j=(c_b+c_{b-\delta})s_{j-\delta/2}>0.
$$

The last inequality includes the even boundary $b=r$, where $c_b=0$ but $c_{b-1}>0$. By symmetry $A(r,b)=A(b,r)=p_0g_r\ne0$ because $g_{r+i}=0$ for $1\le i\le m$. At $j=r$ the second sine coefficient vanishes. Thus $R_{r-1}/R_r$ has positive real part. Descending inductively,

$$
\frac{R_{j-1}}{R_j}
=\frac{D_j+s_{m+1+j}/(R_j/R_{j+1})}{s_{m+j}},
$$

which has positive real part because inversion preserves the open right half-plane. No ratio can be zero. This proves nonvanishing on the restricted grid and hence everywhere. In particular the fixed witness works without randomizing over disjoint subsets of labels.

A conservative explicit bound for $0\le a,b\le r$ follows from the same argument,

$$
|A(a,b)|\ge |g_r|\prod_{j=a+1}^{r}
\frac{(c_b+c_{b-\delta})s_{j-\delta/2}}{s_{m+j}} >0.
$$

Use reflection for other labels. This bound may be far below the true minimum.

## Independent checks

Direct integer polynomial arithmetic verified all 11,479 unordered pairs across $2\le q\le40$. The test formed P over $\mathbb Z[t]/(t^q-1)$ with $\omega$ replaced by t, formed A by cyclic convolution, and divided the result by the cyclotomic polynomial $\Phi_q(t)$. Every remainder was nonzero. A separate complex-arithmetic check tested 2,480 downward recurrence steps for $2\le q\le30$. The largest absolute residual divided by $1+|R_{j-1}|+|R_j|+|R_{j+1}|$ was below $3.1\times10^{-10}$. These checks are secondary to the exact argument.

The following optional verifier reproduces the exact nonzero test using only Python integers.

~~~python
from functools import lru_cache

def divide(x, p):
    x = x[:]
    quotient = [0] * (len(x)-len(p)+1)
    for j in range(len(quotient)-1, -1, -1):
        v = x[j+len(p)-1]
        quotient[j] = v
        for i, c in enumerate(p):
            x[i+j] -= v*c
    return quotient, x[:len(p)-1]

@lru_cache(None)
def phi(q):
    x = [-1]+[0]*(q-1)+[1]
    for d in range(1, q):
        if q % d == 0:
            x, rem = divide(x, phi(d))
            assert not any(rem)
    return x

count = 0
for q in range(2, 41):
    p = [[1]+[0]*(q-1)]
    for k in range(1, (q-1)//2 + 1):
        t = [[0]*q for _ in range(len(p)+1)]
        for j, v in enumerate(p):
            for i, c in enumerate(v):
                t[j][(i-k)%q] -= c
                t[j+1][i] += c
        p = t
    pairs = []
    for i, u in enumerate(p):
        for j, v in enumerate(p):
            t = [0]*q
            for r, x in enumerate(u):
                if x:
                    for s, y in enumerate(v):
                        t[(r+s+i*j)%q] += x*y
            pairs.append((i,j,t))
    for a in range(q):
        for b in range(a,q):
            w = [0]*q
            for i,j,t in pairs:
                k = (a*i+b*j)%q
                w = [x+y for x,y in zip(w,t[-k:]+t[:-k])]
            assert any(divide(w, phi(q))[1]), (q,a,b)
            count += 1
assert count == 11479
~~~
