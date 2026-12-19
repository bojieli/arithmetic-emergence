# Can tuning the nonlinear coupling give long-range gravity and ordinary sound at the same scale?

In this family the same parameter sets both the screening length and the onset of acoustic propagation. Weakening the local force makes the static density response resemble an inverse-distance potential over a wider range. Sound becomes highly dispersive over precisely that range.

## What changes

Keep the unit-spacing graph with central period 12 and the background $\psi=1$. Change the coefficient of the local term to a positive parameter g,
$$
i\dot\psi=-\Delta\psi+g(|\psi|^2-1)\psi .
$$
Rounds 10 and 11 used $g=1$. Changing g changes the model. The energy cost of changing the density $\rho$ is $g(\rho-1)^2/2$. Thus g is the density stiffness, proportional to the inverse compressibility at the chosen density. Reducing g increases compressibility. All results use linear response, taking source strength to zero at each fixed g.

## Exact constraint

Let K be any positive eigenvalue of $-\Delta$, including a Fourier symbol in the infinite-volume limit. Write the field as $1+u+iv$. With a weak scalar potential $-S$ coupled to density, the linear equations in this mode are
$$
\dot u=K v,\qquad \dot v=-(K+2g)u+S.
$$
The static susceptibility of u is $\chi=1/(K+2g)$ and the free oscillation frequency satisfies $\omega^2=K(K+2g)$. Thus
$$
\chi\omega^2=K.
$$
An unscreened response $\chi\propto 1/K$ throughout a band would require $\omega\propto K$. Sound requires $\omega\propto\sqrt K$. This incompatibility holds even if both amplitudes can be fitted freely. Equivalently, the local slopes obey $-d\log\chi/d\log K=2\,d\log\omega/d\log K-1$. The desired slopes on the two sides would be 1 and 0, respectively.

At a single K one may compare the response with the unscreened normalization and the speed with its own acoustic limit. With $R=K\chi$ and $D=\omega/\sqrt{2gK}$,
$$
R=1-D^{-2}.
$$
Recovering 90 percent of the static response requires at least $\sqrt{10}$ times the acoustic frequency. Keeping D within 10 percent of one permits at most 17.36 percent of the unscreened response. For $g=0$ the susceptibility becomes unscreened while the frequency is exactly K. At small but positive g, the long-wavelength sound speed is $\sqrt{2g}$ in the cubic sector. This is a tradeoff between regimes at the same scale. A single g can yield nearly unscreened static behavior at short distances and ordinary sound at sufficiently long wavelengths.

## Real-space test after fitting the amplitudes

Restrict to fields and sources independent of the central residue. For an axis separation r define $G_g(r)$ as the response to a unit point source in the cubic sector, or equivalently the weak interaction of two density defects divided by $-2$ in the conventions of round 11. With this subscript g denotes the coefficient, so the operator is $-\Delta+2g$. Integrating the axial Fourier momentum gives
$$
G_g(r)=\pi^{-2}\int_0^\pi\int_0^\pi
\frac{\exp(-rq)}{2\sinh q}\,dk_y\,dk_w,\qquad
\cosh q=3+g-\cos k_y-\cos k_w .
$$
Fit the potential strength at r. At twice the separation the fraction of the expected inverse-distance response is $P=2G_g(2r)/G_g(r)$. Compare axis plane waves using $K(k)=4\sin^2(k/2)$ and $k=1/r$. Here r sets the inverse angular wavenumber and the wavelength is $2\pi r$. Fit the acoustic speed at $k/2$ and predict it at k. The ratio of actual to predicted speed is $C=\omega(k)/(2\omega(k/2))$. The tests require P and C each within 10 percent of one. The tolerance and the matching of length scales are choices of this experiment.

Both P and C decrease with g. For C this follows by differentiating its squared rational expression. For P, $\partial_g\log G_g(r)$ is the negative weighted mean of $(r+\coth q)/\sinh q$ with weights proportional to the integrand. Doubling r increases the numerator at each q and shifts relative weight toward smaller q where this function is larger. Thus the ratio decreases for all positive g. Bisection of $P=0.9$ and exact solution of $C=1.1$ give necessary bounds covering the entire positive g axis.

At r = 32 the static fit requires $g\le 5.4001\times10^{-6}$ approximately. The acoustic fit requires $g\ge 0.0016210$. At the static threshold the two speeds differ by a factor of 1.968. At the acoustic threshold only 16.17 percent of the expected static potential remains at 64. The bounds also fail to overlap in each other doubled-distance window with starting r equal to 4, 8, 16, 64 or 128.

The results file additionally records single-scale comparisons with the exact massless lattice Green function and the continuum speed, along with five sample g values per distance. The octave comparisons are preferable when the overall source normalization and speed are unknown.

## Numerical checks and scope

Run python3 run.py. The infinite-volume integral uses Gauss–Legendre quadrature with $k_y=\pi t^4,\ k_w=k_y v$ on one of the two symmetric triangles. Comparing orders 80 and 128 per coordinate changes the reported threshold metrics by less than $10^{-11}$ relatively. The bisection interval after 34 iterations is $0.1/(2^{34}r^2)$. Quadrature agreement is a consistency check. The exact mode identity is independent of numerical quadrature, the spectral dimension, and the finite choice of test distances.

This rules out one static density mechanism within one family. It does not exclude an extra mode, altered kinetic term, a different source coupling or a gravitational law unrelated to static density. A successful inverse-distance fit alone would still leave universality, dynamical sourcing and relativistic predictions untested.
