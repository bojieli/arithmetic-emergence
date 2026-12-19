# Which inputs pay for an early exact answer?

Take odd $q=2r+1$ at the first possible heralded copy count r. Let K denote the unscaled two-row matrix from the coverage proof, before division by its Frobenius norm. Write $L=\|K\|_{\mathrm{op}}^2$. The optimum success probability at **each** input, simultaneously, is
$$
P_{ab}=\frac{2|A(a,b)|^2}{L},\qquad
P_{\min}=\frac{2q}{L}.
$$
This is computable from a two-by-two matrix $KK^\dagger$. The accepted outcomes are pure and exact. The success profile is rigid up to an overall factor. The dimension formula gives a one-dimensional space of success operators on the occupied subspace. Their squared scalar coefficients can sum to at most $1/L$ by contraction, attained by the single operator $K/\sqrt L$. Arbitrary additional ancillas and classical feedback leave that bound intact.

**Locating the minimum.** In the preceding recurrence $\delta=0$ and $D_j=2c_b s_j$ is real and positive for $0\le b\le r$. Hence for fixed a, $R_a/R_r$ is a polynomial in $c_b$ with nonnegative coefficients, obtained by descending from the top. Its minimum occurs at $b=r$. The modulus of $R_r$ is independent of b, and $A(a,r)=p_0g_r$ is constant. Here the symbols $p_i$ denote the coefficients of P in the coverage proof. We have $|p_0|=1$ and $|g_r|=\prod_{i=1}^r2\sin(\pi i/q)=\sqrt q$ by pairing conjugate roots in the derivative of $X^q-1$ at one. Reflection gives the same lower bound everywhere. The entire slice with multiplier r realizes the minimum.

**How fast the probability falls.** Define
$$
G=\int_0^{\pi/4}\log(\cot u)\,du,\qquad
T=\sum_{i=0}^r\frac{2^r |p_i|^2}{\binom ri},\qquad M=\sum_{i=0}^r |p_i|^2.
$$
The coefficient relation for P and the product expression for g give
$$
\frac{|g_i|}{|g_{i-1}|}=\frac{|p_i|}{|p_{i-1}|}
=\frac{\cos(\pi(i-1/2)/q)}{\sin(\pi i/q)},\qquad |g_0|=\sqrt q .
$$
Consequently the two rows have identical entrywise moduli and squared norms $T^2$. Thus $T^2\le L\le2T^2$. Parseval on the label square gives mean success $\overline P=2M^2/L$. In particular $\overline P/P_{\min}=M^2/q$ exactly.

For $x=i/q$ put $J(x)=\int_0^x\log(\cot(\pi t))\,dt$ and write $H$ for binary entropy in natural units. The ratio product yields $\log |p_i|=qJ(x)+O(\log q)$ uniformly. Indeed sum the decreasing log cosine at midpoints and the increasing log sine at right endpoints. Outside the first cell the upper and lower sums differ, after rescaling, by at most each function's endpoint variation $O(\log q)$. The first log sine cell has bounded rescaled discrepancy by comparison with $\log t$. The other endpoint is at least $1/(2q)$ from the cosine zero. The binomial entropy estimate likewise gives $\log\binom ri=(q/2)H(2x)+O(\log q)$, since changing the total from r to $q/2$ at fixed i changes the entropy exponent by $O(\log q)$ even at the endpoint, by integrating $\log(n/(n-i))$.

Thus $\log M=2qG/\pi+O(\log q)$ by the maximum of J at $1/4$. For T the exponent per q is
$$
\tfrac12\log 2+2J(x)-\tfrac12 H(2x).
$$
It too is maximized at $1/4$. Its derivative has the sign of $2x-\sin^2(\pi x)$, positive before $1/4$ by strict convexity of the squared sine there, negative afterwards by reflection. A nearest lattice point loses only bounded log mass and each sum has at most q terms. Hence
$$
\log P_{\min}=-4Gq/\pi+O(\log q),\qquad
\log\overline P=O(\log q).
$$
The first exponent is approximately $-1.16624q$. The average is at worst polynomially small. This explains why random trials can be a poor measure of reusability.

|q|Copies each|Best guaranteed probability|Uniform mean|
|---:|---:|---:|---:|
|5|2|0.042624|0.181802|
|11|5|0.00008142|0.069031|
|17|8|$1.1481\times 10^{-7}$|0.043076|
|23|11|$1.4198\times 10^{-10}$|0.031322|

These are numerical evaluations from bounds.py. The exponent and the position of the minimum follow from the proof. For even q the threshold space has dimension four, so this optimality argument does not apply.

**A direct falsification attempt.** At q=11 preassign two blinded arms, one uniform over pairs and the other uniform over a with $b=5$. Use the same processor and five copies each in both arms. At 100,000 independent trials per arm the optimal exact model predicts about 6,903 and 8.14 accepted shots respectively. The success flag must precede target disclosure. Use an exact binomial upper tail for the hard arm against the displayed formula evaluated without rounding. Audit accepted outputs by target projection and record every loss. A device allowed any error can fake extra successes, so an excess alone cannot disprove the exact theorem in a finite experiment. The signed-score bound earlier remains valid with errors. The next section gives a tighter noise-tolerant benchmark on this slice.
