# Can the clock tolerate changes in the force law?

The earlier oscillator required a specific strength. We changed the local force and can now prove that the center keeps time for an interval of slopes, intercepts and offsets. This is a stronger existence result in a newly designed model. We still supply a discrete clock, the graph and the shape of the force. We do not obtain a freely moving particle.

## A family of reversible updates

Use the same graph and recurrence as in the single-site study, replacing the extra force at every vertex by the same odd continuous function F. For nonnegative r use zero through 0.31, $kr+b/2+e$ on [0.42,0.58] and $kr+b$ from 0.84 on. Interpolate linearly in the two gaps. The extra parameter e disturbs the ratio of the two offsets.

Use the earlier localized profile a at resonance $V_*$ and write $P$ for the projection at its center o. The earlier inverse series gives $7.473<V_*<7.475$ (use 16 terms with error at most $2^{-16}$ in the strength), $\|a\|_2\le\sqrt{1.25}$, and $|a(x)|\le1/4$ away from o. For
$$
5.97\le k\le 6.03,\quad 1.40\le b\le1.54,\quad |e|\le0.002
$$
put $A=b/(V_*-k)$, so $0.930<A<1.068$. At zero mismatch the exact trajectory is $Aa\cos(2\pi t/3)$ because the two different excursions have force-to-amplitude ratio $V_*$. Thus the amplitude adapts to the force coefficients. This first construction assumes a prepared profile.

## Uniform bound at every integer time

Let $M=L+kP$, $C=I-M/8=\cos\Omega$. Initialize with $u_0=Aa+h$ and $u_{-1}=-Aa/2+Ch-p$, where the two error norms satisfy $\|h\|_2\le0.015$ and $\|p\|_2\le0.004$. Consider the comparison dynamics retaining the prescribed sequence of force intervals. The homogeneous error is bounded pointwise by $0.015+5.1(0.004)=0.0354$ by the clock proof, since $0\le M\le L+V_*P\le12I$.

Write $c_t=\cos(2\pi t/3)$ and $C_t=\cos(t\Omega)$. Mismatch drives the error recurrence by $(2e/3)(1-c_t)\delta_o/4$. Its zero-start contribution is exactly
$$
\frac{2e}{3}\left[(I-C_t)M^{-1}-(c_t I-C_t)(M-12I)^{-1}\right]\delta_o.
$$
This follows by substituting constant and cosine forcing. At zero spectral value the first quotient has a removable singularity for every integer t. Pointwise, the first term inside the brackets is bounded by $2\sqrt{(9\sqrt3\pi/8)/k}<2.04$ using the clock proof and Cauchy–Schwarz with inverse forms. Indeed $M\ge kP$ bounds the inverse diagonal at o by $1/k$ using a positive regularizer. For the second term, $(12I-M)a=(V_*-k)\delta_o$. The spectral top of M is strictly below 12 since its spectrum above eight is at most one eigenvalue, and equality would require the top eigenvector a of the larger operator to vanish at o. The second term is thus bounded by $2\sqrt{1.25}/1.443<1.56$.

The total pointwise error stays below 0.041 for all integer times. The center thus stays in the two specified affine intervals with signs positive, negative, negative. The exterior remains below $1.068/4+0.041=0.308$. This verifies the assumed sequence of intervals and proves the nonlinear claim. For nonzero mismatch the signs repeat, while the entire field need not be periodic. The proof gives no guarantee for an arbitrary shape of the force in the visited intervals.

## Numerical checks and failure cases

For each of three periodic quotients (sides 7, 9, 11) we ran 27 combinations of slopes, offsets and mismatches with displacement and velocity perturbations simultaneously at their norm bounds. A shared seeded pair per size controls variation across parameters. Through tick 256 the worst profile error was below 0.003. These finite runs check the implementation independently of the infinite-graph argument. We also held the slope at 6, b at 1.47 and initialized without noise. At mismatch −0.15 the amplitude interval condition first failed at tick 10 and the sign clock failed at tick 22 on all sizes. At +0.15 the same interval failure did not cause a sign error through the observation window.
