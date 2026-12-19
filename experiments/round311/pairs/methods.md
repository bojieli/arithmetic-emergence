# Direct prediction of a generated Fourier component

Let the three free inputs in the [field equation](../../round290/late/methods.md) have amplitudes $A,B,C$ and wave numbers $q,k,\ell$ with $2q+k+\ell=0$. Real fields include their conjugates. Two different quadratic products therefore supply the initially empty $2q$ mode. The soft input contributes $A^2$, and the two negative-frequency high inputs contribute $\overline{BC}$. The modes probe this specific spatial resonance selected at each resolution. Their observed amplitudes are coefficients of the real field's complex Fourier decomposition, which divide out the ring length.

## One-period increments

For a pair with wave numbers $x,y$ and $x+y=2q$, let

$$
K(x,y)=\gamma T(x)T(y)T(2q)[L(x)+L(y)+L(2q)].
$$

The free four-tick profile of a wave r is denoted by $X_r(j)$, initialized at one and continued on its positive temporal branch. The soft source on tick j is $K(q,q)A^2 X_q(j)^2/2$. The factor one half accounts for identical inputs. The other source is $K(-k,-\ell)\overline{BC X_k(j) X_\ell(j)}$. Starting with zero current and predecessor values, propagate the driven linear $2q$ recurrence for four ticks with either source and the same .04 tick coefficient as the field equation.

Write $r_2$ for the free predecessor-to-current ratio on the positive temporal branch of $2q$ and $\theta_2$ for its phase per period. The projection on current and predecessor coefficients X and Y is $(Y-\bar r_2 X)/(r_2-\bar r_2)$. Multiply the single-period projected value by $\exp(i\theta_2)$. Call this increment S for the soft source or H for the high pair.

The free mismatch for S is $2\theta_q-\theta_2$. For H it is $-\theta_k-\theta_\ell-\theta_2$ reduced modulo $2\pi$. Denote either mismatch by d and the corresponding increment by U. In free rotating coordinates the leading contribution at period P is

$$
U\sum_{j=0}^{P-1} e^{-i d j}.
$$

## Moving mean

Let $D_r(t)$ be the predicted excess phase at elapsed period t in [R291](../../round291/drift/methods.md). Recompute the mean acceleration for the inputs present in each trial. For each pair define $D_{in}=2D_q$ or $D_{in}=-D_k-D_\ell$ as appropriate. The approximate response allowing for the changing mean is

$$
U e^{-i D_{2q}(P)}
\sum_{j=0}^{P-1}\exp\{-i[d j+D_{in}(j)-D_{2q}(j)]\}.
$$

This keeps the leading overlap and alters the propagation phases. The accumulated displacement and phase are predictions from the original inputs. The predictor uses no measured field. The approximation to the slowly varying sum uses 1,024 midpoint evaluations over $[-1/2,P-1/2]$ and a 512-point comparison. The fixed case uses the exact finite geometric sum. Integral convergence checks concern quadrature and supply no bound on neglected nonlinear effects.

## Separating the contributions

Multiply C by each $h\in\{1,-1,i,-i\}$. Let $Z_h$ be the directly observed projected amplitude at $2q$, multiplied by $\exp(iP\theta_2)$. The leading prediction has the form $Z_h=S_P+\bar h H_P$. Extract the two measured components by averaging $Z_h$ and $hZ_h$ respectively. Reconstruct each complex output and compare the largest residual with the measured high-pair peak. The separate soft-only and high-only runs also prevent a phase-selection identity from being mistaken for a test of the absolute magnitude.

This is an amplitude measurement on a single temporal branch of a generated spatial mode. A nonzero amplitude does not by itself imply net energy transfer, extractable work or a change in a total invariant.
