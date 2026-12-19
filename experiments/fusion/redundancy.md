# When redundant phase records allow exact addition

Let $q\ge 2$, $\omega=e^{2\pi i/q}$ and $|\psi_a\rangle=(|0\rangle+\omega^a|1\rangle)/\sqrt{2}$. One fixed deterministic completely positive trace-preserving channel receives $r$ independent copies **of each** input and must return one exact $|\psi_{a+b}\rangle$ for every pair modulo q. The channel may use arbitrary joint operations with a known phase reference. No label access, heralding, or reuse of discarded inputs is allowed.

**Result.** Two labels need one copy per side. Even $q\ge4$ admit no finite r. For odd q the exact minimum $r_*(q)$ is computable by the integer test below, and

$$
r_*(q)=c_*q+O(\log q),\qquad c_*=(2p_*-1)^{-1}=1.28214288767\ldots,
\qquad H_2(p_*)=1/2,\quad 1/2<p_*<1.
$$

Here $H_2$ is binary entropy in bits. The argument uses standard Gram matrix conversion, Fourier analysis and elementary binomial estimates. The asymptotic estimate below is a derivation for this model, with no claim of priority.

## Exact criterion and the parity obstruction

Let $p_i=2^{-r}\sum_{k\equiv i\pmod q}\binom rk$, taking k from 0 to r. Feasibility is equivalent to a nonnegative array on the cyclic square satisfying

$$
p_i p_j=(w_{ij}+w_{i-1,j-1})/2 .
$$

To see this, dilate a channel to an isometry. Pure outputs force every image vector to factor as that output times a normalized environment vector, absorbing phases into the latter. Thus the input Gram matrix must equal the entrywise product of the target Gram matrix and a positive semidefinite environment Gram matrix with unit diagonal. Conversely, identical Gram matrices give an isometry between the two spans, extendible after enlarging the environment. Tracing it out implements the channel. See [Chefles, Jozsa and Winter](https://arxiv.org/abs/quant-ph/0307227).

Average the environment matrix over simultaneous translations of its two pair-label indices by the same element of $(\mathbb Z/q)^2$. Both other Gram matrices depend only on label differences, so this preserves the factorization and positivity. A translation-invariant environment matrix is diagonal in the Fourier basis, with kernel $\sum w_{ij}\omega^{iu+jv}$ at label difference $(u,v)$. Its coefficients are the eigenvalues divided by $q^2$ and sum to one. The input kernel is $[(1+\omega^u)(1+\omega^v)/4]^r$. The target kernel is $(1+\omega^{u+v})/2$. Comparing Fourier coefficients gives the stated equation. Conversely the equation ensures normalization, so any nonnegative solution supplies the required environment.

At even $q\ge4$, the labels $(0,0)$ and $(1,q/2-1)$ have nonorthogonal inputs for every finite r and orthogonal targets. The Gram equation forbids this. At q=2 the input letters themselves are orthogonal, making classical XOR available.

For odd q the cyclic diagonal shift has odd order. Alternating inversion gives the unique solution

$$
w_{ij}=\sum_{k=0}^{q-1}(-1)^k p_{i-k}p_{j-k}.
$$

Feasibility persists with extra copies by discarding them. For fixed q the binomial residue distribution tends to uniformity, since all nonconstant Fourier coefficients decay geometrically. The limiting weights are strictly positive. This proves finite eventual feasibility. No finite number of copies permits perfect classical label identification for odd q, so a successful exact channel here cannot first measure and then prepare. Indeed outcomes used to prepare different pure targets must be disjoint, which would perfectly discriminate nonorthogonal inputs.

## Sharp leading-order threshold

Write $B_i=\binom ri$ on $0\le i\le r$ and zero elsewhere. Work with unnormalized masses $M_{ij}=B_iB_j$, folded by summing over equal residues. Write W for the scaled solution $4^r w$. Its recurrence is $W_{ij}+W_{i-1,j-1}=2\overline M_{ij}$, with a bar denoting folding. A key identity on the unfolded diagonal $i=j+d$ is

$$
\left|\sum_j(-1)^j B_{j+d} B_j\right|
=\left|x^d (`1+x`)^r(1-x^{-1})^r\right|
=\begin{cases}\binom{r}{(r+d)/2}& r+d\text{ even},\\0& r+d\text{ odd}.\end{cases}
$$

The last Laurent polynomial is $(x-x^{-1})^r$. In particular the sum of these absolute imbalances over all diagonals is $2^r$.

**Sufficiency.** Before folding, construct a nonnegative provisional solution U. On each diagonal write $m_j=B_{j+d}B_j$, with mode at the real midpoint $(r-d)/2$, and $h=\lfloor(r-d)/2\rfloor$. Put

$$
U_{j+d,j}=\begin{cases}
2(m_j-m_{j-1}+m_{j-2}-\cdots),&j\le h,\\
2(m_{j+1}-m_{j+2}+m_{j+3}-\cdots),&j>h .
\end{cases}
$$

The finite alternating sums are nonnegative by monotonicity away from the center. The recurrence holds except at $j=h+1$, where the defect has magnitude twice the absolute imbalance above. Folding sums the defects with total absolute mass at most $2^{r+1}$. The inverse of identity plus the cyclic shift has entries of magnitude at most $1/2$, so correcting the defective recurrence changes each folded weight by at most $2^r$.

For $r\ge q+2$, each residue pair has a lift i,j with both coordinates within $q/2$ of $(r-1)/2$. The leading mass in U there uses either $(i,j)$ or $(i+1,j+1)$, both within $(q+1)/2$ of the binomial center coordinatewise. The leading term exceeds the next by at least a fraction $1/(r+1)^2$ of itself. Indeed on the left the ratio is $ij/[(r-i+1)(r-j+1)]<1$, and on the right use the analogous forward ratio starting strictly beyond the center. Both have integer denominators at most $(r+1)^2$. The remaining alternating terms contribute nonnegatively in pairs. With $p_+=1/2+(q+1)/(2r)$ this yields

$$
\overline U_{ij}\ge \frac{2}{(r+1)^4}2^{2rH_2(p_+)}.
$$

We used $2^{rH_2(k/r)}/(r+1)\le B_k\le 2^{rH_2(k/r)}$, obtained by bounding the mode probability of a binomial with parameter k/r between $1/(r+1)$ and 1. Whenever the lower bound on U exceeds $2^r$ all corrected weights are positive.

**Necessity.** Let $d=0$ for even r and $d=1$ for odd r. The unfolded alternating mass is then at least $2^r/(r+1)$. Choose q consecutive j from $L=\lfloor(r-q+1)/2\rfloor$ through $H=L+q-1$. For odd q the alternating sum of the folded recurrence from L through H cancels all interior terms and leaves twice the same boundary weight. Thus the absolute alternating sum of folded masses on this window is $W_{H+d,H}$, at most $2\overline M_{H+d,H}$ if W is nonnegative.

For $r\ge q+2$, $q\ge5$, define $p_-=1/2+(q-4)/(2r)$ and $D=2^{2rH_2(p_-)}$. Each boundary mass contribution is at most D because all lifts of the two boundary coordinates are at least $(q-4)/2$ from the center. Each omitted diagonal term outside the window obeys the same bound. Each off-diagonal alias has $i-j\equiv d\pmod q$ but $i-j\ne d$, hence $|i-j|\ge q-1$. Its mass is at most D by concavity and symmetry of entropy, since at a fixed separation the sum of the two entropies is maximized at a centered pair. The boundary, omitted terms and aliases each count at most $(r+1)^2$ contributions. Consequently feasibility requires

$$
2^r/(r+1)\le 4(r+1)^2\,2^{2rH_2(p_-)} .
$$

**Combining the bounds.** The exponent difference $2rH_2(1/2+q/(2r))-r$ vanishes at $r=c_*q$. Its derivative in r there is $-H_2'(p_*)/c_*>0$. Replacing q by $q+1$ or $q-4$ shifts the exponent by a bounded amount near that ratio. Taking r to be the nearest integer to $c_*q\pm K\log_2 q$ for sufficiently large fixed K therefore dominates all polynomial factors on the corresponding sides. Both test values eventually exceed $q+2$. Monotonicity in r gives the claimed two-sided asymptotic, including smaller untested r.

## Exact checks and the resource caveat

|Odd q|3|5|7|9|11|13|15|17|19|31|63|127|255|511|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Minimum r per side|3|5|9|11|14|16|19|21|25|40|81|163|327|657|

Run python3 redundancy.py to regenerate redundancy.json. For each modulus the file stores an exact negative witness at the preceding r and the minimum scaled weight at the first feasible r. The script checks normalization, cyclic closure, direct alternating inversion for small instances, and the diagonal identity for r up to 50. Larger moduli use monotonicity and binary search. The thresholds are exact integer calculations. The asymptotic argument above is separate.

This experiment consumes r copies of each input to produce **one** output. It does not supply r fresh copies for the next gate. In fact a channel trying to keep all r copies on output is impossible for odd $q\ge3$. In a Gram factorization compare labels differing only in the first coordinate by 1. Their target overlap then equals their nonzero input overlap, forcing the corresponding environment vectors to agree. The same argument holds along the second coordinate. Connectivity forces a constant environment. But the labels $(0,0)$ and $(1,-1)$ have the same target and distinct nonparallel inputs, a contradiction. The same reasoning applies to equal-rate conversion at any positive r. A finite threshold for one exact sum and the ability to close a reusable arithmetic interface are logically different claims.
