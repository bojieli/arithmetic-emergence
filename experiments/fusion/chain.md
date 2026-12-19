# Exact tradeoff for redundant continuous phase addition

The impossibility of perfect closure leaves a practical question. How good can a device be if it consumes r copies of each of two independent phases to deliver one sum? The following solution holds for continuous uniform phases and also for every equally spaced alphabet with $q\ge r+2$. It gives the optimal uniform guarantee as well as the uniform-input optimum. All copies on one side share the same phase. This differs from adding $2r$ independent phases.

In the symmetric Hamming basis, input components have squared masses
$$
m_{ij}=4^{-r}\binom ri\binom rj,\qquad 0\le i,j\le r .
$$
Split this square into paths of fixed $d=i-j$, ordered by increasing i. Write $A_d,B_d$ for the sums of masses on the two alternating vertex sets, ordered with $A_d\ge B_d$. Then
$$
P_{\mathrm{exact}}=1-2^{-r},\qquad
F_{\mathrm{det}}=\tfrac12+\sum_d\sqrt{A_dB_d}.
$$
In particular at q=11 with five copies each, an exact sum can succeed with probability 0.96875 on **every** pair. The best exact product at this same resource succeeds on its hardest pair with probability about 0.00008142. The input geometry and alphabet are identical.

## Why a path appears

Let U and V be the two output rows of the accepted dilation, with vector entries in its environment. Average the signed score against the target sum phase. Only neighboring vertices $(i,j)$ and $(i+1,j+1)$ survive. At $q\ge r+2$ there is no wraparound at this displacement. Each edge contributes at most twice the geometric mean of the masses allocated to its endpoints, by Cauchy–Schwarz on the corresponding environment vectors. At a vertex of mass m the two allocations are $m\|U_{ij}\|^2$ to the next edge and $m\|V_{ij}\|^2$ to the previous one. Their sum is at most m. Missing edges give no score.

Let $a_d,b_d$ be accepted masses on the two respective parities, including any allocations to missing edges. Another Cauchy–Schwarz bound across edges gives
$$
p=\sum_d(a_d+b_d),\qquad
p(2F-1)\le 2\sum_d\sqrt{a_db_d},\qquad
0\le a_d\le A_d,\quad 0\le b_d\le B_d.
$$
For deterministic operation all masses are used. For exact acceptance every path must have equal accepted masses on its two sides, by the arithmetic-geometric mean inequality. The maximal exact rate is therefore at most $2\sum_d B_d$.

## Attainment by a proportional splitting rule

The positive masses along each path are log-concave, from the successive binomial ratios. There is a probability distribution on the edges whose vertex marginals on either parity are the original masses normalized separately on that parity. To see this write $E_k=m_{2k}, O_k=m_{2k+1}$ along the path starting at vertex zero. The ratios $O_k/E_k$ decrease and $O_{k-1}/E_k$ increase wherever defined. With zero extension at the ends this implies the normalized cumulative inequalities
$$
F_O(k-1)\le F_E(k)\le F_O(k).
$$
Indeed a decreasing likelihood ratio crosses one at most once from above after normalization, so its cumulative difference is nonnegative. The increasing ratio gives the reverse comparison, including any end mass supported only on the shifted side. Sample both indices with the same uniform quantile. An even index k pairs only with odd index k or $k-1$, precisely the adjacent edges.

For each edge of probability t allocate $ta_d$ from its A vertex and $tb_d$ from its B vertex. This respects every capacity. Use a distinct Kraus operator per edge, mapping the earlier basis vector to zero-bit output and the later one to one-bit output, each amplitude scaled by the square root of allocated mass divided by original mass. The sum of the Kraus effects is diagonal and at most identity. Every contribution has the desired relative phase, so the bound is attained with identical score and acceptance on every tuple. A singleton can be accepted into a fixed basis state if needed. This proves both optima.

For the **full tradeoff**, accept equal masses up to $p_*=2\sum_d B_d$. Above that rate put $b_d=B_d$ and $a_d=\min(A_d,tB_d)$ on nonsingletons, increasing $t\ge1$ to reach the desired p. Fill isolated vertices only after these paths are full. To verify optimality, at fixed accepted path mass x the best contribution is x up to $2B_d$ and $2\sqrt{B_d(x-B_d)}$ afterwards until capacity. This is concave. Equal marginal gain $1/\sqrt t$ gives exactly the displayed allocation, with zero marginal gain for isolated vertices. Rejected probability can always be completed by a failure flag.

## Exponential accuracy with a sharp leading term

Write $M_d=A_d+B_d$, $\Delta_d=A_d-B_d$. Vandermonde convolution gives $4^r M_d=\binom{2r}{r+d}$. The alternating coefficient identity from the redundant addition proof gives $4^r\Delta_d=\binom r{(r+d)/2}$ when $r+d$ is even and zero otherwise. Thus $\sum_d\Delta_d=2^{-r}$, proving the exact acceptance formula. The deterministic loss is
$$
1-F_{\mathrm{det}}=\sum_d\frac{\Delta_d^2}{2M_d(1+\sqrt{1-(\Delta_d/M_d)^2})}.
$$
The sum of $\Delta_d^2/M_d$ is $1/\binom{2r}r$. Indeed for $r+d=2k$, cancel factorials and sum the convolution of $\binom{2k}k$ and $\binom{2(r-k)}{r-k}$, whose generating function is $(1-4x)^{-1}$.

On the two singleton diagonals $\Delta_d/M_d=1$. On all interior diagonals the ratio is at most $1/(2r-1)$, since the successive nonzero ratio values change by the factor $(2k+1)/(2r-2k-1)$ and are symmetric. Expanding the preceding expression on the interior and accounting for the singleton correction exactly gives
$$
1-F_{\mathrm{det}}=\frac{1}{4\binom{2r}r}+\frac{1}{2\cdot4^r}
+O\left(\frac{1}{r^2\binom{2r}r}\right)
\sim\frac{\sqrt{\pi r}}{4^{r+1}} .
$$
This sharpens what one would infer by independently trying r two-qubit projections and outputting a random state if they all fail. Such repetition is optimal for exact heralded success. It loses $2^{-r-1}$ in deterministic fidelity. Joint processing uses the remaining coherence more effectively.

|Copies each|Exact acceptance|Optimal deterministic fidelity|Independent retry fidelity|
|---:|---:|---:|---:|
|1|0.5|0.75|0.75|
|2|0.75|0.926777|0.875|
|3|0.875|0.979640|0.9375|
|5|0.96875|0.998519|0.984375|
|10|0.999023|0.99999817|0.999512|

The replication script chain.py checks exact integer edge allocations, independent greedy matching and both binomial identities for 43 copy counts through 128. A separate dynamic program maximizes the deterministic path score over 161 allocation angles per vertex for r through ten. Its worst absolute discrepancy is below $0.000004$. These are consistency checks. The continuum optimum follows from the proof.
