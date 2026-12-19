# How much can near-optimal performance reveal?

An exact equality is rarely observable. There is a quantitative inverse statement for the unknown phase encoding, including the case in which it folds back on itself. This concerns a uniform performance guarantee across the full torus. An average score alone does not provide that guarantee.

Let $N\ge2$, $A=2^{1-N}$, and suppose the worst signed score for the preceding encoding g is at least $\mu=A-\eta>0$. Let d be its nonzero degree. Then there is a constant phase $\alpha$ such that
$$
\sup_t \operatorname{dist}_{S^1}\bigl(g(e^{it}),e^{i(\alpha+dt)}\bigr)
\le \arccos(1-4^N\eta/A)
$$
whenever $4^N\eta/A<2$. Distance here is the shorter angular separation in radians. This bound is conservative and most useful at small N. It concerns the observable phase law. Different instruments can have identical transverse responses.

**Stability of coefficient extraction.** The ellipse argument applies because the signed score is positive, and $|f|\ge\mu$ throughout. On every extraction step the leading coefficient a obeys $|c|\le |a|-\mu$. The disk of radius $\mu$ at the origin lies inside the filled ellipse centered at b, which itself lies inside the disk of radius $|a|+|c|$ centered at b. Hence $|b|\le |a|+|c|-\mu\le 2(|a|-\mu)$. Restoring one variable adds an error of at most $3(|a|-\mu)$ to the leading monomial.

Write C for the final complex coefficient. It satisfies $\mu\le|C|\le A$. Reverse the extractions. If the partially restored function differs from the corresponding C monomial by at most E, then $|a|-\mu\le\eta+E$ and the new error is at most $4E+3\eta$. Starting at zero yields
$$
\sup_z\left|f(z)-C\prod_j z_j\right|\le(4^N-1)\eta.
$$
For the phase comparison use the slightly sharper version with $|C|-\mu$ replacing $\eta$ in this recursion. With $\gamma=\arg C$, the signed score then implies
$$
\operatorname{Re}\left(\overline w e^{i\gamma}\prod_j z_j\right)
\ge 1-4^N\frac{|C|-\mu}{|C|}
\ge 1-4^N\eta/A .
$$

**From a near addition law to a near character.** Write $g(e^{it})=e^{i(dt+u(t))}$ with u continuous and periodic. The displayed estimate implies that $\gamma+\sum_j u(t_j)-u(\sum_j t_j)$ stays within the stated angle of a single multiple of $2\pi$, by connectedness and an angle strictly below $\pi$. Average over all variables except the first. Translation invariance of the uniform measure makes the average of the last term the mean of u. We conclude that $u(t_1)$ lies within that angle of a constant, as claimed.

**Example and stress test.** For two inputs a certified worst-case deterministic fidelity at least 0.7499 means $\eta=0.0002$. The unknown phase must be within 0.114 radians of some rotated integer power at every point. Conversely take $g(e^{it})=e^{i(dt+\kappa\sin t)}$ with $0\le\kappa\le\pi/2$. The best constant angular offset has worst error $\kappa$, because the deviations fill the arc from $-\kappa$ to $\kappa$. Thus every two-input processor loses at least $(1-\cos\kappa)/64$ in worst-case fidelity relative to $3/4$. The ordinary phase combiner loses at most $9\kappa^2/8$, since its target phase error is at most $3\kappa$ and $1-\cos x\le x^2/2$. The two bounds prove that the optimal loss for this distortion is of quadratic order at small amplitude, although the constants differ.

The finite-grid experiment following this section certifies winding under known preparation angles. Certifying a worst-case score for an unknown g additionally needs a bound on its variation between samples. Continuity without a known modulus permits a narrow undetected phase excursion.

The combiner's loss can be evaluated exactly. The extrema of $\sin x+\sin y-\sin(x+y)$ require $\cos x=\cos y=\cos(x+y)$. If $y=-x$ the expression is zero. If $y=x$ the nontrivial solution is $\cos x=-1/2$. The image is thus the full interval $[-3\sqrt3/2,3\sqrt3/2]$. For $0\le\kappa\le 2\pi/(3\sqrt3)$ the worst combiner loss is $(1-\cos(3\sqrt3\kappa/2))/4$. A $384\times384$ grid in distortion.py includes the extrema and checks the predicted bounds over nine amplitudes. This check evaluates one available processor. The lower bound on all processors comes from the inverse theorem.
