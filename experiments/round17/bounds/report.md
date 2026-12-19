# When does a local scalar wave law force the relativistic clock formula?

Let $K_h$ be the positive six-neighbor graph Laplacian divided by $h^2$. Consider a scalar linear wave equation $u_{tt}=-F_h(K_h)u$. Assume a polynomial degree uniformly bounded by d, nonnegative spectrum, $F_h(0)=0$, $F_h'(0)=1$ and a uniform finite group-speed bound V on the entire neutral W branch. This is a restriction on the dynamics in addition to arithmetic. Merely calibrating the speed near zero gives the counterexample in laws.

## A sufficient condition

Write $P_h(t)=h^2 F_h(t/h^2)$. For neutral waves $t=4\sin^2(q/2)$, with q the dimensionless W momentum. Then $\sqrt{P_h(t(q))}$ vanishes at zero and its derivative in q is the physical group velocity. Integrating the speed bound on $[0,\pi]$ gives $0\le P_h(t)\le\pi^2 V^2$ throughout $[0,4]$. Piecewise differentiation suffices at isolated zeros. Evaluating at d+1 fixed distinct nodes in this interval and inverting their fixed Vandermonde matrix bounds every polynomial coefficient independently of h. Hence
$$
F_h(K)=K+\sum_{j=2}^d a_{j,h} h^{2j-2}K^j,\qquad |a_{j,h}|\le C(d,V).
$$
On bounded physical eigenvalues both the value and the first derivative converge to the identity law and its derivative, with error of order $h^2$. The same holds for the second derivative converging to zero. See audit for a stronger range condition.

Suppose a transverse eigenvalue in physical units tends to $m^2>0$. Along the independent W direction the additional term is $4\sin^2(hk/2)/h^2$. For bounded physical momentum k the limiting dispersion is $\omega^2=m^2+k^2$. For any fixed $|v|<1$, the group velocity on the low-momentum branch determines $k=mv/\sqrt{1-v^2}$ in the limit. Therefore
$$
\frac{\omega-kv}{\omega(0)}\longrightarrow\sqrt{1-v^2}.
$$
This proves a statement about one direction and free linear phases. We assume a second time derivative, a single scalar function of the Laplacian and a bounded-momentum branch. It implies neither transverse mobility nor relativity of arbitrary material clocks.

## Numerical checks

Use convex mixtures of $3(2-2\cos(lq))/(l^2h^2)$ with $2-2\cos q=K h^2/3$, for $1\le l\le M$. These are polynomials by the cosine multiple-angle identities. The interval $0\le K h^2\le12$ makes each term nonnegative. On a neutral axis the derivative of $\sqrt{3}\,2\sin(lq/2)/l$ in the physical lattice angle has magnitude at most one because $\sqrt3\,|dq/d(hk)|\le1$. The derivative of the weighted Euclidean norm is bounded by the same constant. Mixtures of different harmonics can have extra ultraviolet zeros.

We held the transverse contribution at its limiting value $j\pi/6$ to isolate the field law. We tested 40 weight choices per grid, six modes and two speeds, 480 cases per grid. Each grid includes the endpoint weight on the highest harmonic and independent seeded mixtures. Every bisection found a velocity match in the chosen interval. The worst rate discrepancy fell from 0.013651 at step 1/16 to 0.00004889 at step 1/256. These are samples of a class with an analytical bound, not independent observations of a physical system.

## A second field changes the conclusion

Use a two-field squared-frequency matrix
$$
D(K)=\begin{pmatrix}K&0.4K\\0.4K&1+K\end{pmatrix}.
$$
It is positive semidefinite and local. Both squared-frequency slopes at zero equal one. The larger eigenvalue is $K+1/2+\sqrt{1/4+0.16K^2}$. At speed 0.8 the corresponding massive mode in the continuum neutral sector gives a rate of 0.66048 instead of 0.6. A finite speed bound remains since the gradient matrix has largest eigenvalue 1.4. This example permits a speed greater than the calibrated low-frequency speed.

An additional restriction would rule out this particular mixing. For a finite-dimensional system $D=M^2+KA$, with symmetric positive gradient matrix A, keeping every limiting high-frequency speed at most one implies $A\le I$. If every rest eigenspace also has all its squared-frequency slopes equal to one, the trace of A equals its dimension by first-order perturbation theory, forcing $A=I$. The speed ceiling and complete calibration are substantive assumptions.
