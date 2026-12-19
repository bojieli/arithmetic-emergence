# Magnetic Gaussian stability at fixed internal harmonic

**Allowing arbitrary external angular structure gives no growing linear normal mode on the tested branches.** This result assumes a fixed internal harmonic and a fixed background connection. There are two exact transverse translation zero modes. A finite boundary can pin them, and even the sign of a small computed stiffness can depend on radial resolution. The calculation gives no selection rule that would make one internal harmonic persist against admixtures of others.

## Continuum perturbation problem

Use symmetric gauge $(D_x,D_y)=(\partial_x-iBy/2,\partial_y+iBx/2)$, with $D_w=\partial_w$, $B=\pi r/6$ and $\alpha=0.1$. Write the optional central stiffness as $\lambda=sB^2$, $s\ge0$. The one-harmonic equation is
$$
u_{tt}=D^2u-(1+\lambda-\alpha\log |u|^2)u.
$$
The solution $u=e^{i\omega t}F$ has
$$
F=A e^{-(\beta\rho^2+\alpha w^2)/2},\quad \rho^2=x^2+y^2,\quad
\beta=(\alpha+\sqrt{\alpha^2+B^2})/2,\quad
\omega^2=1+\lambda+2\beta+\alpha-\alpha\log A^2 .
$$
It follows by matching quadratic coefficients, using $\beta^2=\alpha\beta+B^2/4$. Use the positive frequency when real. Changing the sign of B reverses the magnetic phase and leaves the width unchanged.

In $u=e^{i\omega t}(F+z)$ the first variation obeys
$$
z_{tt}+2i\omega z_t+Lz=0,\qquad
Lz=[-\Delta+\beta^2\rho^2+\alpha^2w^2-2\beta-\alpha-iB\partial_\theta]z-2\alpha\,\mathrm{Re}\,z .
$$
This is a real self-adjoint Hessian in the real part of the complex spatial inner product. The logarithmic derivative is taken about strictly positive F at each finite point. The oscillator describes the linearized operator on localized perturbations with the oscillator form norm. A uniform nonlinear remainder estimate in the low-density tails is outside the calculation.

## Exact angular reduction

Take real radial oscillator functions indexed by $p\ge0$, angular order $m\ge0$ and axial Hermite order $\ell\ge0$. The radial factors are proportional to $\rho^m e^{-\beta\rho^2/2} L_p^m(\beta\rho^2)$. The shifted oscillator eigenvalue is
$$
D=2\beta(2p+m)+2\alpha\ell .
$$
For $m>0$ take real part proportional to $\cos(m\theta)$ and imaginary part to $\sin(m\theta)$. The two real amplitudes see the matrix
$$
\begin{pmatrix}D-2\alpha & Bm\\ Bm&D\end{pmatrix}.
$$
Interchanging sine and cosine reverses the sign of the off-diagonal elements and gives the other copy. The eigenvalues are $D-\alpha\pm\sqrt{\alpha^2+B^2m^2}$. For $m=0$ there is one copy with eigenvalues $D-2\alpha,D$. The real decomposition includes both circular senses and arbitrary superpositions. These are stiffness eigenvalues. The gyroscopic term in the evolution mixes components and changes oscillation frequencies.

For $m\ge1$ the determinant obeys
$$
D(D-2\alpha)-B^2m^2\ \ge\ 4\alpha\beta m(m-1).
$$
Equality with zero requires $m=1,p=\ell=0$. At $m=0$ only the ground amplitude is negative. The ground phase and first axial translation are zero. For $m\ge1$ the lower stiffness at $p=\ell=0$ increases strictly with m because its derivative is at least $2\beta-|B|>0$. The next radial step adds $4\beta$ and the next axial step adds $2\alpha$. Hence the least strictly positive shape stiffness is
$$
g=\min\{2\alpha,\,4\beta-\alpha-\sqrt{\alpha^2+4B^2}\}.
$$

## Fixed charge, drift and a failure case

The quadratic invariant is $\|z_t\|^2+(z,Lz)$, since multiplication by i is skew. Write $z=a+ib$ and subscript 0 for projection onto $F/\|F\|$. For charge $Q=\mathrm{Im}\int\bar u u_t$, the first variation is $\|F\|(\dot b_0+2\omega a_0)$. Fixing Q removes the independent ground phase velocity and replaces the negative amplitude stiffness with $4\omega^2-2\alpha$. The amplitude equation becomes $\ddot a_0+(4\omega^2-2\alpha)a_0=0$. Thus for $\omega^2>\alpha/2$ the conserved quadratic form controls the linear perturbation modulo the four zero directions. Any exponentially growing mode must have vanishing first charge variation by charge conservation. This also excludes such modes without explicitly restricting the initial charge. Charge changes can produce phase drift.

The frequency condition matters. At $r=1,s=0$ choose $\log A=(1+\alpha+2\beta-0.02)/(2\alpha)$. Then $\omega^2=0.02$ and the ground amplitude grows at rate $\sqrt{0.12}=0.34641$ for the growing eigenvector. An unconditional stability claim would fail within this same equation.

On the full plane a shift by $(c_x,c_y)$ multiplies the displaced profile by $e^{-iB(c_xy-c_yx)/2}$. The two transverse zero vectors are
$$
T_x=(\beta x-iBy/2)F,\qquad T_y=(\beta y+iBx/2)F .
$$
The other two are $iF$ and $\alpha w F$. A linear drift $z=tT+V$ requires $LV=-2i\omega T$. Since $(T_y,iT_x)=B\|F\|^2/2$, projection onto the transverse kernel excludes a nonzero transverse T for $B\omega\ne0$. This distinguishes a static change of center from uniform drift. At $B=0$ ordinary transverse boosts are allowed. Axial boosts always remain available because the external connection is independent of w and time.

## Numerical checks and finite boundaries

Run Python 3 on run.py. The standard-library code enumerates $2p+m+\ell\le2,8,24$ for $r=0,\pm1,2,3,5$, $s=0,1$ and $A=0.5,1,1.5$. All 108 truncations give four real zero directions and no negative stiffness after the charge constraint. The enumeration checks the block formulas. It uses a basis that contains all four symmetry tangents exactly.

|r|β|Shape gap g|Fixed-charge ground stiffness at s=0, A=1|
|---:|---:|---:|---:|
|0|0.100000|0.200000|5.000000|
|1|0.316531|0.114164|6.732250|
|2|0.575981|0.107142|8.807845|
|3|0.836988|0.104769|10.895905|
|5|1.359952|0.102863|15.079612|

For an independent cutoff test keep the exact Gaussian boundary value fixed on a disk, imposing zero boundary perturbations. Use $x=\sqrt\beta\rho$ and dimensionless outer radius R. For $m=1$ the radial oscillator ground eigenvalue becomes $4+d$ in units of β. The transverse translation stiffness becomes $\beta d$ because the angular matrix is unchanged. Substituting $f=x e^{-x^2/2}v(x^2)$ gives a regular series with $v(0)=1$ and successive terms in $v(R^2)$ related by
$$
t_n=t_{n-1}\frac{R^2(n-1-d/4)}{n(n+1)}.
$$
For $0<d<4$ all nonconstant terms are negative and the first boundary zero gives a nodeless ground state. The code bisects the root in this interval. A second calculation uses $y=\sqrt x f$, a three-point tridiagonal discretization of $-y''+(x^2+3/(4x^2))y$ with zero endpoints and a positive-definiteness bisection. Both columns measure d before multiplication by β.

|R|Regular series|128 intervals|512 intervals|4096 intervals|
|---:|---:|---:|---:|---:|
|2|0.94355042|0.94309446|0.94351798|0.94354982|
|3|0.02993423|0.02946544|0.02990030|0.02993359|
|4|9.95677e−5|−6.85821e−4|4.25462e−5|9.84907e−5|
|5|3.18079e−8|−1.19538e−3|−8.70775e−5|−1.61983e−6|

The R=5 sign remains wrong at the finest tested spacing despite decreasing absolute error. Domain truncation shifts a continuum zero upward while discretization here biases it downward. This comparison isolates a boundary effect with prescribed Gaussian values. It does not reproduce the square lattice, relaxed boundary profile or center normalization used to find the round 33 width. Those approximations can have additional symmetry breaking.

The internal direction is held in a single Fourier harmonic throughout. The logarithmic force preserves that ansatz exactly for pure data, but perturbing the internal profile introduces coupled sidebands with other connections. Neither the angular Hessian nor a stationary residual tests those sidebands. A separate full internal stability calculation is needed to decide which harmonics are dynamically robust.
