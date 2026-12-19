# Does refinement leave only three dimensions?

Keep the physical area per central cycle $p h^2=12$ while reducing lattice spacing h. For the scalar second-order clock equation, the continuum has an exact three-dimensional mode count below angular frequency $\sqrt{\pi/6}=0.72360125\ldots$. At much higher frequencies, the cumulative count grows as the fifth power of frequency. At cutoff 4 it is already 60.50 times the neutral scalar count, and at 8 it is 241.38 times as large. These counts include all internal patterns. A neutral detector can miss the extra states entirely in the linear theory.

## Continuum phase branch

Write L for the positive six-neighbor graph Laplacian. The real clock equation is $\phi_{tt}=-L\phi/h^2$. It also describes the phase fluctuation around $\psi=1$ in the zero-gyroscopic second-order model. In residue harmonic k, the Y move at x-index j introduces phase $2\pi k j/p=B_k xh$ with $x=jh$ and $B_k=2\pi k/12$. Thus the continuum operator in this sector is
$$
-\partial_x^2-(\partial_y+iB_k x)^2-\partial_w^2.
$$
The neutral sector is an ordinary three-dimensional wave. For nonzero k, a Y plane wave of momentum l and a W plane wave of momentum q leave a harmonic oscillator in x centered at $-l/B_k$. Its angular frequencies obey
$$
\omega^2=q^2+|B_k|(2n+1),\qquad n=0,1,\dots
$$
These are Landau levels with free propagation along W. A box of length $L_y$ gives l spacing $2\pi/L_y$. Counting oscillator centers in an X interval of length $L_x$ then dividing by area gives $|B_k|/(2\pi)=|k|/12$ states per unit transverse area per level. The two signs together supply two real degrees of freedom. Counting only one positive frequency per real oscillator already accounts for the reality constraint.

## Why the fixed-frequency limit only needs finitely many sectors

Take representatives $|k|\le p/2$. For unitary XY shifts U,V, set $s=2|\sin(\pi k/p)|$. The commutation phase implies $s|\langle f,VU f\rangle|\le E$ for normalized f of dimensionless Laplacian energy E. Indeed the commutator equals $[U-I,V-I]$, and its expectation has magnitude bounded by the sum of the two squared difference norms. Also $\|(VU-I)f\|^2\le2E$, hence $E\ge s/(1+s)$. Since $s\ge4|k|/p$, for $h^2\omega^2<1$ a frequency at or below ω requires $|k|\le 3\omega^2/(1-h^2\omega^2)$. This excludes sequences of diverging k at fixed cutoff.

For each fixed positive k let $g=\gcd(k,p)$. After Y Fourier transformation the X potential is $(2-2\cos(b+B_k xh))/h^2$. One period of p/g sites contains k/g potential minima separated by $2\pi/(B_k h)$ in physical X. On the interval between adjacent maxima enclosing a minimum the potential is at least $4B_k^2(x-x_0)^2/\pi^2$ and converges locally to $B_k^2(x-x_0)^2$. Isolating wells by removing boundary springs gives a lower spectral bound. Restricting to vectors vanishing near those boundaries gives an upper bound. The two limiting well spectra agree. For an upper estimate one samples compactly truncated oscillator eigenfunctions. For the lower estimate the quadratic lower bound keeps the normalized low-energy tails outside radius R of order $1/R^2$ in squared norm. The piecewise linear interpolation has derivative bounded in squared integral by the discrete kinetic energy. Local compactness and lower semicontinuity therefore give the oscillator variational lower bound, also for orthogonal families. This argument is insensitive to shifts of the mesh origin by up to h and to the boundary twist. The k/g wells per p/g sites, divided by $h^2$, give k/12 states per area, agreeing with the direct continuum count.

## Cumulative count per physical base volume

Set $\alpha=\pi/6$ and use $[x]_+=\max(x,0)$. Integrating the allowed axial momenta gives
$$
D(\omega)=\frac{\omega^3}{6\pi^2}
 + \frac{1}{6\pi}\sum_{k=1}^\infty\sum_{n=0}^\infty
 k\sqrt{[\omega^2-\alpha k(2n+1)]_+}.
$$
Only finitely many terms are positive at any finite cutoff. We count modes per physical XYW volume, with W the third base direction. Counts per full lattice vertex would require the conversion factor $h^3/p$. The number of vertices per physical volume grows as $12/h^5$, even though only finitely many modes per volume remain below each fixed cutoff.

For fixed odd $j=2n+1$ the sum over k divided by $\omega^5$ tends to
$$
\frac{1}{(\alpha j)^2}\int_0^1 t\sqrt{1-t}\,dt=\frac{4}{15(\alpha j)^2}.
$$
The normalized sum is bounded by a constant times $j^{-2}$, so summing the limits is legitimate. The odd reciprocal square sum is $\pi^2/8$. It follows that $D(\omega)\sim\omega^5/(5\pi)$. The effective exponent measured by $\log_2[D(\omega)/D(\omega/2)]$ goes from 3 below the gap to 4.993 at cutoff 4 and 4.996 at 8. Near individual thresholds it need not lie between 3 and 5. Equivalently the heat trace of the spatial operator per physical volume is $\int e^{-t\omega^2}\,dD$. It scales as $t^{-3/2}$ at large t and $t^{-5/2}$ at small t by integration by parts. This gives spectral dimensions 3 and 5 respectively in the continuum.

In the complex model with zero gyroscopic term the other real fluctuation has squared frequency larger by two. Its addition gives $D(\omega)+D(\sqrt{[\omega^2-2]_+})$, with the same limiting exponents. The calculation is for a linearized homogeneous background. Any claim about thermal populations, detected radiation, interactions or physical units requires additional input.

## Lattice check

Run python3 run.py with a C++17 compiler. The embedded lattice solver follows the band calculation in round11/scaling, changing the dispersion and power of h in the normalization. It uses p = 192, 768, 3072 and 12288. For each k allowed by the commutator bound, reduce k/p to numerator a and denominator d. The transverse matrix has diagonal $4-2\cos(b+2\pi aj/d)$, nearest neighbor entries −1 and boundary twist β. The determinant at spectral argument x equals $P(x)-2\cos(db)-2\cos\beta$. The twist contributions are the two cyclic permutations. Invariance under b shifts by $2\pi/d$ and the product of all diagonal exponentials give the b dependence. Each ordered eigenvalue lies between the roots for the two extreme cosine sums, since throughout the interior the polynomial has all real roots and a turning point would lose real branches. For the even denominators here both extrema reduce by reflection symmetry to tridiagonal matrices, solved by Sturm bisection.

For a dimensionless transverse band endpoint x the permitted W fraction is $\arccos(1-(h^2\omega^2-x)/2)/\pi$ when $x<h^2\omega^2$, and zero otherwise at these cutoffs. Each band contributes this fraction divided by $d h^3$ per sign. Use the two endpoints for bounds. For neutral momenta transform to $Q_i=2\sin(hq_i/2)/h$. The Jacobian on the radius-ω ball is between one and $(1-h^2\omega^2/4)^{-1/2}$ since the product of $1-h^2Q_i^2/4$ is at least one minus the sum of the subtracted terms. This bounds the neutral count using the ordinary ball volume. The numerical band estimates use floating point without certified rounding.

For nine fixed phase cutoffs from 0.25 through 2.5 the largest endpoint deviation from the continuum count is 12.60%, 3.801%, 0.325% and 0.0815% respectively, rounded upward at the finest grid. The measured first internal frequencies are 0.722122, 0.723231, 0.723509 and 0.723578. Continuum results above 2.5 use the analytic sum. The high-frequency limit follows refinement. At any fixed h the lattice spectrum is bounded and the count eventually saturates. The fifth-power law concerns mode density and does not identify five independent directions of ordinary travel.
