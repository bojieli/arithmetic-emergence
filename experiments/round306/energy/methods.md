# Modal phase transfer

The explicit field equation, free modes and Fourier conventions are in [R290](../../round290/late/methods.md). The moving-mean approximation is derived in [R291](../../round291/drift/methods.md). This experiment uses the same direct measurement procedure as [R296](../../round296/phase/methods.md), recomputing the full free propagation on each new ring.

For spatial mode k, let $X(P)$ and $Y(P)$ be the current and predecessor Fourier coefficients at period P, normalized by the number of sites. Let $r_k$ denote the predecessor-to-current ratio of the positive-frequency free branch. Define

$$
Z_k(P)=\frac{Y(P)-\bar r_k X(P)}{r_k-\bar r_k},\qquad
R_k(P)=\frac{Z_k(P)}{Z_k(0)}e^{iP\theta_k}.
$$

An uncoupled positive-branch input has $R_k=1$. A predicted excess advance $D_k(P)$ gives the unit phase factor $\exp(-iD_k(P))$. We measure the circular error by the principal argument of $R_k\exp(iD_k)$, with a minus sign for the positive-advance convention. The combined ratio multiplies the three normalized phase factors, counting the soft input twice. No inference of integer rotations between observations enters this score.

The spatial average of the quadratic acceleration, evaluated on the free inputs, gives the leading mean acceleration. Holding the resulting displacement fixed over one period gives the derivative of the free frequency with respect to a homogeneous displacement. Integrating this derivative against the quadratically growing displacement gives

$$
D_k(P)\simeq \frac{.32}{3}\bar d G P^3\,s_k .
$$

The coefficient .32 comes from the time-step scaling, $\bar d$ is the average inverse neighboring product of the homogeneous free profile, G is the mean source and $s_k$ the free frequency derivative. All are computed at the chosen n and on the actual finite ring. The coupling also equals .32. Its occurrence in G and the derivative is independent of the tick coefficient.

The displacement prediction uses $.32\bar d G P^2$. Modifying only the spatially averaged nonlinear acceleration by a factor M replaces G by MG. Only M=1 preserves the original law. The zero-coupling control turns off the quadratic acceleration term and retains the sixth-power potential. Differences in these observables are tested at fixed ring and initial conditions within each resolution.

The two grid sizes also change the observation duration and temporal mismatch. They are a transfer test with new predictions. They do not isolate a discretization error by changing one parameter at a time.
