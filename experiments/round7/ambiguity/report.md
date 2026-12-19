# Which features of a static lapse are identifiable?

Endpoint ray times determine a distribution under strong assumptions. Even measurements at every admissible energy cannot establish the spatial order of the lapse. Finite-frequency reflection can distinguish some orders, although reversal can leave both reflected power and complex transmission unchanged.

## Exact continuum inverse statement

Use a static line element $ds^2=-N(x)^2dt^2+dx^2$ on an interval of length 24. Assume $0<a\le N\le b$, calibrated rods and coordinate time, and known endpoint lapse $B$. A unit-mass geodesic launched at local speed $v$ has Killing energy $e=B/\sqrt{1-v^2}$. Restrict to through-going probes with $e>b$. From $N^2dt/d\tau=e$ and four-velocity normalization, the light time, coordinate time and particle proper time are

$$
L=\int\frac{dx}{N},\quad
T(e)=\int\frac{dx}{N\sqrt{1-N^2/e^2}},\quad
P(e)=\int\frac{N\,dx}{e\sqrt{1-N^2/e^2}}.
$$

All three depend only on the pushforward of length measure by N. Conversely, define $\mu$ as the pushforward of $dx/N$ by $y=N^2$. For $s=e^{-2}$,

$$
T(s^{-1/2})=\int(1-sy)^{-1/2}\,d\mu(y)
=\sum_{j\ge0}4^{-j}{2j\choose j}s^j\int y^j\,d\mu(y).
$$

The series converges uniformly on each closed disk of radius less than $1/b^2$, justifying integration. Exact T on an open admissible energy interval fixes this analytic function and every moment. Equality on polynomials gives equality on continuous functions by uniform polynomial approximation on the common compact support. Thus the measures agree. Weighting by $\sqrt y$ and taking the positive square root recovers the distribution of N under dx. Also $L=\mu(\mathbb R)$ and $P(e)=e^{-1}\int y(1-y/e^2)^{-1/2}d\mu$. The converse is an identifiability statement with exact continuous data. Analytic continuation and differentiation can be severely ill-conditioned. Four sampled speeds do not constitute moment inversion. Segment-resolved measurements, local clocks or turning points are different observables.

## Positive-source example

On $0\le x\le24$, set $\theta=2\pi kx/24$, $g=0.14-0.055\cos\theta+0.008\sin^3\theta$, $N=e^{-g}$, $k=1,2,4$. Each interval repeats one common shape k times with compressed coordinate. Substitution proves equality of the distribution for all k, including after reversal. The derivative of g with respect to angle is $\sin\theta(0.055+0.024\sin\theta\cos\theta)$, so $g\ge0.085$ and the endpoint lapse $B=e^{-0.085}$ is maximal.

For the chosen static equation $0.35^2 g''-0.45^2 g+NI=0$, prescribe the source by $NI=0.45^2g-0.35^2g''$. The second angular derivative is $0.055\cos\theta+0.008(6\sin\theta-9\sin^3\theta)$, bounded in absolute value by 0.079. Therefore $NI\ge0.45^2(0.085)-0.35^2(\pi/3)^2(0.079)>0.006$. This bound also covers the exact centered periodic difference, an average of the continuum second derivative with a normalized triangular kernel. These are different allowed sources, not several solutions with the same known source.

The code samples cell midpoints and uses a periodic centered second difference in the source calculation. The stored source minimum refers to NI. The tiny acceleration residual verifies substitution of the constructed source only. At 16,384 cells the minimum values of NI are 0.016744, 0.015272 and 0.008974. All three profiles give light time 27.627729 and point time 56.826499 at speed 0.4. Other speeds are 0.15, 0.75 and 0.95. The code does not directly integrate P for this family.

## Reversal test

For scattering, cut the periodic profile at the endpoints and attach identical constant leads of lapse B. Use optical position $d\xi=dx/N$ and a scalar harmonic field obeying $u_{\xi\xi}+m^2(e^2-N^2)u=0$ with $e=B/\sqrt{0.84}$. In each midpoint layer define $q=m\sqrt{e^2-N^2}$ and $d=24/(nN)$. Transfer $(u,u_\xi)$ right to left by the real matrix with rows $(\cos(qd),-\sin(qd)/q)$ and $(q\sin(qd),\cos(qd))$. For unit outgoing wave on the right, start with $(1,iK)$, $K=m\sqrt{e^2-B^2}$. On the left the forward and backward amplitudes are $(u\pm u_\xi/(iK))/2$. Dividing by the forward amplitude gives transmission t and reflection r with phases referenced to the interfaces.

A constant Wronskian between left- and right-incident solutions gives equal transmissions because both leads have the same K. Conserved flux gives $|r|^2+|t|^2=1$ on either side. Reversal interchanges the two incidence directions. Therefore complex t and reflection magnitude agree exactly under reversal. The reflection phase can change. It requires coherent measurement and a fixed reference plane.

At $m=1$ the k=1,2,4 powers are 0.001188, 0.042110 and 0.464617. The corresponding $|r-r_{\rm rev}|$ values are 0.00843, 0.10540 and 0.13195. Across eight masses from 1/8 through 16, all folds and three grids, reversal discrepancies are below $1.8\times10^{-14}$ for complex transmission and $1.2\times10^{-14}$ for reflection magnitude. The largest absolute change of reflection power from 4,096 to 16,384 cells is $1.25\times10^{-6}$ or less. These are selected examples, with no general claim of uniqueness from phase data.

Run `python3 run.py` in this directory. The standard-library script writes `results.json`. These are dimensionless forward calculations.
