# Two static sources test the equations that scalar measurements miss

Two independent harmonic functions reproduce a static spherical vacuum exterior. With two distinct centers the same construction passes both scalar equations while failing the remaining tensor equation. For the spatial geometry tested here, even an arbitrary smooth positive clock rate cannot repair the failure. This result concerns a static vacuum model. Two gravitating bodies can move, and additional forces can support a static configuration. Neither option is included in this test.

## Assumptions

We move to a continuum metric with three spatial dimensions, no shift, zero cosmological constant, and time-independent coefficients
$$
ds^2=-N^2dt^2+g_{ij}dx^idx^j,\qquad
g_{ij}=\psi^4\delta_{ij},\quad A=\psi^2,\quad N=\chi/\psi.
$$
We take the static vacuum Einstein equations as the benchmark. For background see [Bartnik and Tod, A Note on Static Metrics](https://arxiv.org/pdf/gr-qc/0512097#page=2). We have supplied the metric ansatz and the equations to be tested. There is no microscopic derivation of either in this experiment. The two potentials here have different meanings from the complex field in the preceding lattice study.

Assume the spatial scalar curvature vanishes and the lapse is harmonic in the spatial metric. In terms of the flat Laplacian,
$$
R(g)=-8\psi^{-5}\Delta\psi,\qquad
\Delta_g N=\psi^{-5}(\Delta\chi-N\Delta\psi).
$$
Consequently both scalar equations follow from choosing harmonic functions $\psi,\chi$ outside the sources. The remaining equation is
$$
H_{ij}=N\,\mathrm{Ric}_{ij}(g)-\nabla_i\nabla_j N=0.
$$
Its trace already vanishes. The other components compare directional variations of the rate to spatial curvature. For a static metric $H_{ij}$ equals N times the spatial block of the four-dimensional Ricci tensor.

## Exact solution and failure of superposition

Put two centers at $(-D/2,0,0)$ and $(D/2,0,0)$ and call the two distances r and s. Take
$$
\psi=1+a/r+c/s,\qquad \chi=1+b/r+d/s,
$$
where $a,c$ are positive for two sources. Restrict to an exterior with $N>0$. When $c=d=0$ and $b=-a$, this is precisely the Schwarzschild exterior of gravitational length $2a$ in isotropic radius. For harmonic functions, direct differentiation gives
$$
\psi^2H_{ij}=-\chi\psi_{ij}-\psi\chi_{ij}
+3(\psi_i\chi_j+\chi_i\psi_j)-2\delta_{ij}\nabla_{\!0}\psi\cdot\nabla_{\!0}\chi ,
$$
where derivatives on the right are flat. Set $v=(x-x_1)/r^2$, $w=(x-x_2)/s^2$ and $Q(v)=3vv^T-|v|^2 I$. Substitution yields
$$
\psi^2H=-\frac{a+b}{r}Q(v)-\frac{c+d}{s}Q(w)-\frac{ad+bc}{rs}Q(v-w).
$$
For $b=-a,d=-c$ each isolated source satisfies all the equations. The remaining term is proportional to the product ac, so a first-order weak-field comparison misses it. Since $|v-w|^2=D^2/(r^2s^2)$, the invariant norm is
$$
|H|_g=\frac{2\sqrt6\,acD^2}{\psi^6 r^3s^3}.
$$
It is positive everywhere in the regular exterior for two separated positive poles. It vanishes for one source or coincident centers.

Allowing independent weights b and d does not help. On the outer axis, vanishing would require
$$
(a+b)s^3+(c+d)r^3+(ad+bc)D^2=0
$$
throughout an interval with $r=s+D$. The cubic and quadratic coefficients force $c+d=a+b=0$. The constant then requires $-2acD^2=0$, a contradiction.

## Why an arbitrary lapse also fails

This uses the static integrability argument from [Bartnik and Tod](https://arxiv.org/pdf/gr-qc/0512097#page=2) applied to this specific geometry. In three dimensions conformal flatness gives zero Cotton tensor. At zero scalar curvature this means $\nabla_k R_{ij}=\nabla_j R_{ik}$ for the spatial Ricci tensor. Differentiate $\nabla_i\nabla_j N=NR_{ij}$ and commute the derivatives. In a spatial orthonormal Ricci eigenframe, setting $j=i$ with $k\ne i$ gives, without summation,
$$
(2\lambda_i+\lambda_k)\nabla_k N=0.
$$
Indeed the sectional curvature in the ik plane is $\lambda_i+\lambda_k$ at zero scalar curvature. If the three eigenvalues are distinct, a nonzero component of the gradient would force the other two eigenvalues to be equal. Thus on any open region of distinct eigenvalues N has zero gradient and hence zero Hessian. For positive N, the static equation then forces the Ricci tensor to vanish, contradicting distinctness.

To check distinctness take the point $(0,D/2,0)$ where both distances are $R=D/\sqrt2$ and the radial unit vectors are orthogonal. Use those vectors as the first two basis directions. Write $u=a/R,\ v_0=c/R$ and $P=1+u+v_0$. The matrix of the spatial Ricci endomorphism, after subtracting its normal eigenvalue times the identity, is
$$
\frac{6}{P^6R^2}\begin{pmatrix}
u(u-P)&uv_0&0\\
uv_0&v_0(v_0-P)&0\\
0&0&0
\end{pmatrix}.
$$
This follows from $\mathrm{Ric}_{ij}=-2\psi_{ij}/\psi+6\psi_i\psi_j/\psi^2-2\delta_{ij}|\nabla_{\!0}\psi|^2/\psi^2$. The two-dimensional block inside the matrix has determinant $uv_0P>0$, negative trace and nonzero off-diagonal component. Its eigenvalues are distinct and negative, separate from the third zero eigenvalue. The discriminant of the Ricci characteristic polynomial is real analytic on the connected punctured space. Being nonzero at this point, it cannot vanish throughout any open exterior, even if the chosen point lies outside the region where a lapse is sought. Every open exterior therefore contains an open subset of distinct eigenvalues.

This argument excludes any positive smooth static lapse for the specified spatial metric. It does not rule out the metric as initial data for time-dependent evolution.

## Numerical checks

Run python3 run.py. We compute all first and second coordinate derivatives of the diagonal spacetime metric by centered finite differences, with time derivatives exactly zero. From these we construct the Christoffel symbols and their derivatives, then independently contract the three- and four-dimensional curvature tensors. The analytic residual formula is used only for comparison.

The 23 configurations include one pole, two poles, unequal lapse weights and coincident poles. Reducing the derivative step from 0.04 to 0.0025 reduced each tensor error by at least a factor of 255. The maximum final tensor error was below $8.6\times10^{-7}$ in the spatial norm. Across all configurations the final scalar-curvature and harmonic-lapse residuals were below $2.0\times10^{-6}$ and $4.1\times10^{-7}$ in absolute value.

For $a=0.2,c=0.15,D=4,b=-a,d=-c$, the midpoint residual norm was 0.01396172 against 0.01396174 analytically. The single-source midpoint control was $2.75\times10^{-7}$ against zero. At the orthogonal point the two-center spatial Ricci eigenvalues were approximately −0.011723, −0.004571 and 0.016294. At derivative step 0.001 the computed eigenvalues agree with the explicit matrix within $10^{-7}$ for three checks including equal masses and the single-source control.
