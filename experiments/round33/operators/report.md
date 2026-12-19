# An arithmetic character bends the clock

On the six-neighbor Heisenberg graph, a fixed nonzero harmonic carries a nonzero curvature under the area scaling. In the continuum this forbids sustained straight transverse motion of the **charge center** of any localized packet with nonzero total phase charge and bounded mechanical momentum. Longitudinal motion remains available. The two signs of a harmonic agree in the standing frequency and spatial spectrum but reverse a circular dipole response.

## The same rectangle in the spatial kinetic term

Let X advance the integer i, Y advance j while adding i to the residue z modulo p, and W advance l. The commutator S of X and Y shifts z by one. On the full graph evolve
$$
\phi_{tt}=\Delta_h\phi-(1-\alpha\log|\phi|^2)\phi,\qquad
\Delta_h=h^{-2}\sum_{T=X,Y,W}(T+T^{-1}-2),\quad\alpha=0.1.
$$
The force is continuously extended at zero. There is no independent central spring. Initial displacement and velocity in a single harmonic $e^{i\theta z}$, $\theta=2\pi r/p$, remain in that sector under the equation. The two Y neighbors acting on its envelope acquire factors $e^{\pm i\theta i}$. A rectangle of sides a,b has phase $e^{i\theta ab}$. Sitewise changes of phase cannot alter this product, so even a unit plaquette precludes a free scalar kinetic term when $r\ne0\bmod p$.

Set $h=1/n$, $p=12n^2$ and let r be fixed and signed. With $(x,y,w)=h(i,j,l)$ the smooth-envelope limit is
$$
u_{tt}=D^2u-(1-\alpha\log|u|^2)u,\qquad
D=(\partial_x,\partial_y+iBx,\partial_w),\quad B=\pi r/6 .
$$
Thus $[D_x,D_y]=iB$. A rectangle of fixed physical area retains its phase. A different scaling with $ph^2\to\infty$ would remove this field at fixed r. Adding a central Laplacian only adds a sector-dependent scalar and cannot cancel the curvature.

## A nonlinear obstruction to free transverse transport

Use sufficiently regular decaying solutions on infinite space, with integrable charge moments. Define
$$
\rho=2\operatorname{Im}(\bar u u_t),\quad J_i=-2\operatorname{Im}(\bar u D_i u),\quad
P_i=-2\operatorname{Re}\int \bar u_t D_i u,\quad
Q=\int\rho,\quad R_i=\int x_i\rho .
$$
The local continuity equation gives $\dot R_i=\int J_i$. Differentiating P and integrating by parts, the time-derivative term and the real potential term integrate to spatial divergences. The gradient contribution becomes $2\operatorname{Re}\sum_j\int\overline{D_j u}D_j D_i u$. The part with $D_iD_j$ again integrates to zero. Using the commutator gives
$$
\dot P_x=B\dot R_y,\qquad \dot P_y=-B\dot R_x,\qquad \dot P_w=0 .
$$
Consequently for $BQ\ne0$, the displacement of the transverse charge center obeys
$$
\left|\frac{R_\perp(t)-R_\perp(0)}{Q}\right|
=\frac{|P_\perp(t)-P_\perp(0)|}{|BQ|}.
$$
Uniform bounds on $\|u_t\|_2$ and $\|D u\|_2$ suffice to bound P. A permanently translating localized charged packet with bounded norms therefore cannot move at constant nonzero transverse velocity. This argument grants no global bound automatically from the logarithmic energy. It does not constrain a neutral packet, a short arc, an intensity maximum in isolation or a packet exchanging momentum with an external drive. It is a continuum identity. The lattice has only discrete translations.

## Spectrum and a nonlinear standing clock

Fourier transforming y and w gives the spatial operator $-\partial_x^2+(k_y+Bx)^2+k_w^2$. Translating x removes $k_y$ from the eigenvalues. The oscillator levels are $(2j+1)|B|+k_w^2$ for $j\ge0$. A free three-dimensional dispersion would disperse in both transverse momenta. These are eigenvalues of the **spatial operator**. The logarithmic force has no ordinary derivative at vacuum, so a free vacuum frequency is not inferred from them.

In symmetric gauge $D=(\partial_x-iBy/2,\partial_y+iBx/2,\partial_w)$ take
$$
s=\sqrt{\alpha^2+B^2},\quad a=(\alpha+s)/2,\quad
g=e^{-[a(x^2+y^2)+\alpha w^2]/2},\qquad
u=e^{i\Omega t}g,\quad\Omega^2=1+2a+\alpha .
$$
Substitution cancels the quadratic radial terms by $a^2-\alpha a=B^2/4$. The symmetric gauge envelope acquires the phase $e^{-iBxy/2}$ in the original gauge. The boost $(t,w)\mapsto(\gamma(t-vw),\gamma(w-vt))$ remains an exact solution because the gauge potential is independent of time and w and has neither component. The width in the transverse plane already differs from the freely moving neutral clock.

For a sign-sensitive probe linearize $u=e^{i\Omega t}g(1+f)$. In the coupled equations for f and its conjugate take the coefficients of $(x+iy)e^{i\nu t}$, including the conjugate counterpart to build a physical perturbation. The radial derivatives contribute $2a$ and the angular covariant derivatives give $\pm B$. The resulting matrix and determinant are
$$
\begin{pmatrix}s+B-\nu^2-2\Omega\nu&-\alpha\\
-\alpha&s-B-\nu^2+2\Omega\nu\end{pmatrix},
\qquad
\nu\big[\nu^3-(2s+4\Omega^2)\nu+4B\Omega\big].
$$
A static translation gives the zero root. For positive B the cubic changes sign between 0 and Ω and has exactly one root there, since the derivative is negative throughout. Reversing B reverses that root. A circular perturbation with fixed orientation distinguishes the signs. This particular dipole block does not determine stability of the full clock.

## Finite mesh checks

At fixed Y momentum the planar lattice operator in units of $h^{-2}$ has diagonal $2+4\sin^2((k_y h+\theta i)/2)$ and off-diagonal −1. The tested r divide p. On one period of length $p/|r|$, replace the boundary bond $|f_L-e^{i\beta}f_1|^2$ successively by zero and $2(|f_L|^2+|f_1|^2)$. These forms bracket all X Bloch phases at this Y momentum. The code bisects tridiagonal eigenvalues by counting negative elimination pivots for $k_y h=0,\theta/2$. They are floating-point estimates. Equal printed endpoints need not be exactly equal. The first three levels for $k_y=0$, $h=1/16$ are shown below.

|Absolute harmonic|Level 0|Level 1|Level 2|Signed dipole root for positive r|
|---:|---:|---:|---:|---:|
|1|0.523465|1.570127|2.616254|0.350082|
|2|1.046662|3.138916|5.229030|0.583586|
|3|1.569592|4.706368|7.838330|0.766278|

For absolute harmonic one the continuum targets are 0.523599, 1.570796 and 2.617994. Both signs give standing frequency 1.316458. Evaluating the continuum standing state and dipole against the finite link operator at 289 points in the w = 0 plane, the maximum standing residual falls from 0.01298 at h = 1/2 to 0.0002054 at h = 1/16. The dipole residual falls from 0.05760 to 0.0009166 after normalizing the larger component coefficient to one. These are consistency checks, without fitting discrete standing states.

A separate impulse check uses the symmetric-gauge launch $u=\exp[-0.65(x^2+y^2)/2-0.65ix]$ times a real W Gaussian, with $u_t$ a constant imaginary multiple of u. Compute the current and derivative of mechanical momentum from centered covariant differences and the actual lattice acceleration, normalizing by the squared field norm. The W contribution integrates away as a real multiple of the transverse profile. The sampled transverse box is $[-8,8]^2$. At $h=1/16$ the X current is 1.298684 and the Y momentum derivative is −0.679488 for r = 1, +0.679488 for r = −1. The discrepancy in $\dot P_y+B\int J_x$ falls from 0.02985 to 0.000502 across the same refinement.

Run python3 run.py. Three hundred direct full-graph acceleration tests agree with the reduced equation within $3.35\times10^{-12}$. Opposite signed modes here are separate experiments. Simply superposing them generally excites new harmonics through the logarithm. A constrained pair carrying opposite characters on a common path cancels the phase by a different mechanism and changes the microscopic model.
