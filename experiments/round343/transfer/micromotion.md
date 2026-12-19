# Why the potential in the energy estimate can need a correction

This secondary prediction was fixed after calculating the signed finite-order forecast and before acquiring long GPU7 data. The short CPU comparison of direct force projection at q does not measure total energy. Keep the original estimator. Compare it with one coefficient derived from the given drive. No parameter is estimated from a trajectory.

Let $P$ be the free four-tick map, $G=4h^2 Q$ the normalized generator, and $R_j$ the free map from the initial slices to tick j of the period. Work in the spatial-average site inner product. In current and predecessor coordinates use Hamilton's equations $\dot X=-\partial_Y G, \dot Y=\partial_X G$. They exponentiate to P over one unit of this auxiliary continuous parameter. On each elliptic spatial mode their matrix is $\theta(P-\cos\theta I)/\sin\theta$. Use $P-I$ at zero.

One nonlinear kick acts before the corresponding free tick as $Y\mapsto Y+.04\nabla U(X)$. To first order in this interaction, pull each kick back to the initial coordinates by the symplectic map $R_j$. Its contribution to the free energy change over one period is

$$
-\frac{n^2}{4}\,\partial_t U(R_j P^t z)\big|_{t=0}.
$$

For the cubic term in U this identity gives an exact cubic-order cancellation on any finite superposition of elliptic modes away from nonzero temporal aliases. A monomial with three signed angles summing to D is multiplied by $\exp(-iDt)$ under free interpolation. Therefore the cubic energy correction has coefficient

$$
\frac{n^2}{4}\,\frac{-iD}{e^{-iD}-1}\sum_{j=0}^3 U_{3,j},
$$

where $U_{3,j}$ is the coefficient in $U_3(R_j z)$. Its change under P cancels the calculated free energy change. At D zero take the continuous extension. At a nonzero multiple of $2\pi$ there is an obstruction if the numerator multiplying the monomial is nonzero. The expression is not a global conservation law. This construction uses the free interpolation solely as a calculation device.

For long elliptic waves with bounded branch amplitudes, predecessor ratios approach one. The free within-period profile tends to $(1,1+.04 f_0,1+.04 f_0,1)$ and the fraction multiplying the sum tends to one. Thus the leading local correction is

$$
n^2\beta U_3(X),\qquad \beta=\frac{1+(1+.04 f_0)^3}{2}.
$$

The zero mode with arbitrary nonzero velocity need not follow this profile. The limit concerns small wave numbers at fixed branch amplitudes. The exact cubic statement gives no uniform bound for the finite-amplitude long-time records, including the generated uniform velocity. As a diagnostic use the same factor on the whole measured potential, which also contains terms of order five and higher. Compare both residuals to the q-band transfer, raw and for the aligned-minus-random contrast. In the main aligned ensemble test for at least a tenfold absolute improvement of the endpoint mean residual. Retain detuned and lower-amplitude comparisons independently, including failures.
