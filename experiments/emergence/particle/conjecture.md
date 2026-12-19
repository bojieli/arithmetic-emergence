# Provisional extension for review — arbitrary moving centers

The following argument awaits independent review. It strengthens the class of paths, with a stronger localization hypothesis than the moving-ball result in particle.md.

**Proposed theorem.** No nonzero real free trajectory can be uniformly tight in the following absolute two-frame sense. For every $\epsilon>0$ there is a common finite ball such that each pair $(u_t,u_{t+1})$, $t\ge0$, has $\ell^2$ norm less than $\epsilon$ outside some translate of the ball. Assume the global pair norms are bounded. This includes tightness of the normalized two-frame distribution for bounded solutions. Retaining only a fixed small fraction in an arbitrary moving ball is a separate question.

### Reduction to a compact orbit modulo translations

Use $U=e^{i\Omega}$ and $a=u_1-U^{-1}u_0$. Then $U^t a=u_{t+1}-U^{-1}u_t$ by the recurrence. Real data ensure $a\ne0$ since otherwise $\sin(\Omega)u_0=0$ and $L$ has no zero eigenvector. If the pairs are tight and bounded then, at any tolerance, they admit a finite net modulo translations. Truncate to a finite ball after translation and use finite-dimensional boundedness. The bounded map $(b,c)\mapsto c-U^{-1}b$ commutes with translations, so $U^t a$ has the same finite-net property. Net representatives may be chosen among orbit points by doubling the tolerance.

### Accurate returns must commute

For left translations define $\delta=\inf_{g\ne e}\|\tau_g a-a\|>0$. Indeed no nontrivial translation fixes a nonzero square-summable vector on this torsion-free group, and the overlap with its translate tends to zero at infinity by finite support approximation. Fix $0<\eta<\delta/4$. Choose finite representative times $S$ so every $n\ge0$ has $r_n\in S$, $h_n\in H$ with
$$
\|U^{n-r_n}a-\tau_{h_n}a\|<\eta.
$$
Applying two such approximations in either order shows $\|\tau_{h_n h_m}a-\tau_{h_m h_n}a\|<4\eta$, since $U$ commutes with each translation. Thus all $h_n$ commute. Their horizontal integer projections have pairwise zero determinants, so they all lie on a common primitive integer line. If all projections vanish, choose any primitive line. Pick a lift $d$ of its primitive generator and put $c=(0,0,1)$. Each $h_n=d^{p_n}c^{q_n}$ has unique coordinates $b_n=(p_n,q_n)\in\mathbb Z^2$.

### The return displacement has bounded additive error

The approximations at $m,n$ give $U^{n+m}a$ within $2\eta$ of $\tau_{h_nh_m}U^{r_n+r_m}a$. Comparing with the approximation at $n+m$ gives
$$
\|\tau_{h_{n+m}^{-1} h_n h_m}a-U^{r_{n+m}-r_n-r_m}a\|<3\eta.
$$
For each of the finitely many exponents on the right at most one group element can satisfy this inequality if $6\eta<\delta$, which we now require from the outset. Hence $\|b_{n+m}-b_n-b_m\|\le D$ for some finite $D$. The sequence $2^{-j}b_{2^j n}$ converges since successive differences are at most $2^{-j-1}D$. Its limit is additive in $n$ and differs from $b_n$ by at most $D$. Therefore $\|b_n-nv\|\le D$ for a single $v\in\mathbb R^2$.

### The moving frame for real velocities

Take bounded self-adjoint angle operators $P,Q$ by applying principal argument to $\tau_d,\tau_c$. All these operators commute with $U$ and each other. Put $W_v=e^{-i(v_1P+v_2Q)}U$. Then every $W_v^n a$ lies within $\eta$ of the compact set
$$
K=\{e^{i(\alpha P+\beta Q)}U^r a:\ \|(\alpha,\beta)\|\le D,\ r\in S\}.
$$
Compactness follows from norm continuity on a compact parameter domain.

Yet $W_v$ has no eigenvector. Apply the fixed central frequency decomposition in particle.md, where $Q$ is scalar and $U$ has null phase spectrum for almost every central frequency by the [critical almost Mathieu zero-measure theorem](https://arxiv.org/abs/math/0306382). If $v_1=0$ the fixed-frequency absence of point spectrum of $U$ suffices. Otherwise $\tau_d$ is a sum of weighted bilateral shifts and $P$ has absolutely continuous spectral measures. Their images under $s\mapsto e^{iv_1s}$ are still absolutely continuous by piecewise smooth invertibility on the bounded angle interval. An eigenvector of $W_v$ would give the same nonzero spectral measure to commuting $U$ and a scalar multiple of $e^{iv_1P}$, impossible by singularity.

Finally choose $\eta<\min(\delta/6,\|a\|/4)$ throughout. Approximate $K$ within $\eta$ by a finite-dimensional subspace. Every $W_v^n a$ then has projection onto that subspace of norm at least $\|a\|-2\eta>0$, contradicting the atomless Cesàro argument of particle.md applied to a finite orthonormal basis. This would exclude tightness even without any assumed law of motion.
