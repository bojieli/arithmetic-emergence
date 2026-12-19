# Clock response near the tuned checkerboard

## Static forcing on an eight-tick orbit

The rule uses $h=0.2$ and
$$
\delta_{tt}u=-Lu+F(u)+j,\qquad F(u)=u[-1+0.2\log |u|].
$$
The positive graph Laplacian L sums weighted differences from each vertex to its neighbors. Steps of one in X, Y and W carry weight $\kappa=0.20890894205034952$ and steps of five carry weight 1. Each Y unit step changes the internal counter by x modulo 5. The checkerboard $S=(-1)^{x+y+w}$ changes sign on every edge. Thus $SLS=C-L$ for $C=12(1+\kappa)$. The numerical floor inside the logarithm is inactive in this calculation. The [earlier construction](../../round72/topband/report.md) gives the sampled solution $u=SU$ with
$$
U_{0:3}=(A,B,-B,-A),\qquad U_{n+4}=-U_n,
$$
where $A\simeq84.793188$, $B\simeq35.209984$. The temporal coefficient $F'(U)=-0.8+0.2\log|U|$ repeats after four ticks. The corresponding spatially uniform tangent mode has multiplier 1 with a secular companion. An ordinary uniform static source cannot have a bounded periodic response at this tuning.

Use $k=2\pi/N$ and $j=\lambda(k)\phi\cos(kw)$ with
$$
\lambda(q)=4\kappa\sin^2(q/2)+4\sin^2(5q/2).
$$
The mean source is exactly zero on the spatial ring. The factor $\lambda(k)$ keeps the resulting static field near amplitude $\phi$ as the period varies. For the periodic particular solution write
$$
u(w,n)=G(w,n)+S T(w,n).
$$
This is an exact invariant class. The spatial operators on G and T have eigenvalues $\lambda(q)$ and $C-\lambda(q)$ respectively. The nonlinear terms are the sum and difference of $F(G+T)$ and $F(G-T)$ divided by two. Choose the reflection-symmetric branch with G periodic in four ticks and T antiperiodic. Each has just two independent time samples. Impose odd translation parity on G and even translation parity on T under $w\mapsto w+N/2$. This excludes the secular zero eigenvalue from the periodic solve. It also respects the full nonlinear rule and forcing. It does not project out any perturbations in the subsequent clock propagation.

At spatial eigenvalue l the vacuum linear block on reflection-even four-tick periodic samples is
$$
P_l=\begin{pmatrix}
l-D-F'(A)&D\\D&l-D-F'(B)
\end{pmatrix},\qquad D=h^{-2}.
$$
For antiperiodic samples use $Q_l=P_l-\mathrm{diag}(0,2D)$. Their determinants on the selected sectors are nonzero. Hence the finite-dimensional implicit function theorem gives a locally unique small continuation on this symmetry branch. The code solves it by iterating the nonlinear remainders through these vacuum linear blocks in a spatial cosine transform. It checks both signs of S in the full recurrence at every tick. A periodic particular solution requires initial preparation. This calculation does not imply that a disturbance switched on from rest approaches it.

## Why the ordinary clock has no first-order secular shift

Changing the drive sign sends G to −G and keeps T unchanged. This follows either by the half-box translation or by field reversal followed by a four-tick shift. Thus
$$
G=\phi g_n\cos(kw)+O(\phi^3),\quad T=U+O(\phi^2),
\qquad (g_0,g_1)^t=P_{\lambda(k)}^{-1}\lambda(k)(1,1)^t.
$$
The paired samples of g are $(g_0,g_1,g_1,g_0)$. Linearize around the **driven** field. Since $F''(SU)=0.2S/U$,
$$
F'(u)=F'(U)+\phi S\,(0.2g_n/U_n)\cos(kw)+O(\phi^2).
$$
The linear perturbation changes sign both across the checkerboard and after four ticks. It couples an ordinary probe $e^{iqw}x_n$ only to the two checkerboard channels with spatial eigenvalues $C-\lambda(q\pm k)$ at first order. This also means that the ordinary projection of a clock launched in the ordinary sector is even in the drive. A single-site detector still sees the scattered field at first order.

Let $M_l$ be the transfer matrix over four ticks for the state $(x_n,x_{n-1})$ evolving by
$$
x_{n+1}=[2+h^2(F'(U_n)-l)]x_n-x_{n-1}.
$$
The determinant is 1. Let $\theta_l=\arccos(\mathrm{tr} M_l/2)$. Choose the incident eigenvector with $x_0=1$ and positive angle $\mu=\exp(i\theta_{\lambda(q)})$. This uses two real tangent solutions as quadratures.

For either generated spatial channel, use M for its four-tick transfer. The derivative of its state after m blocks obeys $d_{m+1}=M d_m+\zeta^m b$ with $d_0=0$ and $\zeta=-\mu$. The vector b is the forced response during the first block. In run.py each side uses twice the cosine Fourier coefficient, and the two outputs are averaged. In the nonresonant case,
$$
d_m=(\zeta^m I-M^m)v,\qquad v=(\zeta I-M)^{-1}b.
$$
Writing $\theta$ for this channel's angle, the first component is bounded by
$$
2|v_1|+|[(M-\cos\theta I)v]_1|/|\sin\theta|.
$$
The incident signal has unit modulus at four-tick endpoints. The derivative of its measured phase is therefore bounded by the average of the two channel bounds. The finite number of within-block transfer steps also preserves boundedness when the corresponding vacuum signal never vanishes. Dividing by elapsed time proves a zero first-order secular rate for these nonresonant probes. This takes the drive derivative before the long-time limit. It gives no uniform estimate near a resonance or after nonlinear instability.

## A resonant exception

A crossing occurs at $\theta_{\lambda(q)}+\theta_{C-\lambda(q+k)}=\pi$. At that point the negative-frequency partner in the alternating channel is degenerate with the ordinary probe in the four-tick map followed by a checkerboard coefficient sign change. Compute the two off-diagonal matrix elements by driving each channel from the other over four ticks and projecting onto the target temporal eigenvector along its conjugate. The lower output acquires a minus sign. If these elements are a and b, the first-order pair of multipliers is
$$
\mu\pm\phi\sqrt{ab}+O(\phi^2).
$$
The computed ratio $\sqrt{ab}/\mu$ is real to floating precision. Thus growth and decay separate at first order, while the phase splitting is negligible at that order. The degeneracy is checked against all other harmonics in the coupled Bloch sector. For a 40-site repeated source, an independent calculation builds the 80-dimensional four-tick matrix using the exact driven field in Fourier space. Even harmonic indices are ordinary and odd ones alternating. After the sign correction the square of this map gives the eight-tick map. The selected multipliers and eigenvector residuals are numerical, without a rigorous enclosure.

## The marginal uniform mode

A separate perturbative calculation tests the initially stationary zero mode. For two-sample products use the ordinary Euclidean inner product. Let $e=(1,1+F'(A)/D)$ be the null vector of $P_0$. The spatial mean of the second-order correction to T is $c=Q_C^{-1}(0.05g^2/U)$, where divisions and powers are componentwise on the first two samples. The static stiffness projected on the ordinary null vector receives a diagonal term and a term from coupling through the side modes. With $j_e=0.2ge/U$, the coefficient of $\phi^2$ is
$$
\Gamma=\frac{\langle e,(0.05g^2/U^2-0.2c/U)e\rangle
-\frac12\langle j_e,Q_{C-\lambda(k)}^{-1}j_e\rangle}{\langle e,e\rangle}.
$$
The half factor is the spatial average of $\cos^2(kw)$. Multiplying by $-\partial_l\mathrm{tr}(M_l)|_{0}/(4h)^2$ converts static stiffness to squared small angular frequency. The derivative is computed with a centered difference of step $10^{-5}$. The resulting frequency is proportional to $|\phi|$ at leading order. This is the opening of a collective frequency from zero. It gives the same sign for opposite drives and has no finite vacuum clock rate to redshift.
