# Does a moving gap mode record relativistic time?

The answer depends on what is held fixed as the grid is refined. At fixed period 12 the internal rest frequencies grow without bound, and at fixed speed the clock discrepancies persist. Letting the period grow as the inverse squared spacing leaves finite rest frequencies for each fixed low harmonic. Their moving phases approach a common relativistic rate along W. This second limit changes the graph.

## One change of dynamics

Use the same six edges X, Y, W and their inverses, with Y shifting the central residue by x. Change the time law from first-order nonlinear evolution to a real second-order graph wave $\phi_{tt}=\Delta_{\mathrm{graph}}\phi/h^2$, where the graph Laplacian sums neighbor differences. There is no bare mass. In a character r of the central period p, take the real part of
$$
f_x \exp\left[i(2\pi rz/p+qw-\omega t)\right],\qquad f_{x+p}=f_x .
$$
This is the zero transverse Bloch momentum slice, constant in the y label. The transverse operator has diagonal $4-2\cos(2\pi r x/p)$ and hopping −1 to both x neighbors. Its eigenvalues λ give
$$
E(q)=h\omega=\sqrt{\lambda+4\sin^2(q/2)},\qquad v=\frac{dE}{dq}=\frac{\sin q}{E},\qquad m=\frac{\sqrt{\lambda}}{h}.
$$
Here m labels a rest frequency in units with the limiting neutral speed one. No gravitational or inertial mass measurement is assumed. The uniform neutral branch has λ = 0. Its small-q speed sets the common unit of velocity.

For λ > 0 a clock measures the phase at the envelope center, $hw=vt$, relative to the same mode at rest. Its rate is
$$
R=\frac{E-qv}{\sqrt{\lambda}}.
$$
This uses the continuous phase reconstructed from a lattice mode. At a given v choose the branch connected to q = 0. Writing $s=1-v^2$, its solution is $1-\cos q=s-\sqrt{s^2-\lambda v^2}$. The maximum group speed is $(\sqrt{\lambda+4}-\sqrt{\lambda})/2$. Beyond this speed the requested clock cannot be launched. No fitted contraction factor enters the test.

## Fixed period

At p = 12 and h = 1 the solver checks every eigenvalue in this transverse slice in each of 12 characters. There are 143 positive entries with multiplicity. Conjugate sectors produce real modes in pairs. Eleven entries are folded neutral transverse momenta. The counts are spectral entries, not independent species or all transverse momenta.

* At v = 0.3, all 143 clocks travel. Rates span 0.949847–0.953834 compared with the relativistic 0.953939.
* At v = 0.6, ten entries travel. Rates span 0.785225–0.796982 compared with 0.8. The lowest r = 1 mode gives 0.794121.
* At v = 0.8, none of these 143 entries can travel. The lowest r = 1 mode has maximum speed 0.709491.

At fixed p each λ is independent of h. Thus for fixed v both q and R stay fixed as h falls, while m grows as $1/h$. Taking a fixed physical momentum instead would drive these massive modes to rest. It would conceal the discrepancy at finite v.

## Keeping a finite physical gap

Let $B=2\pi r/p$ with positive r fixed and p growing. The lowest transverse eigenvalue satisfies $\lambda_{\min}/B\to1$. A short argument uses cyclic shift U and diagonal phase V on the p-cell with $UV=e^{iB}VU$. For a normalized ground state f,
$$
\lambda_{\min}=\|(U-I)f\|^2+\|(V-I)f\|^2 .
$$
Expand the commutator using the two differences. Cauchy–Schwarz and unitarity give $|\langle f,[U,V]f\rangle|\le\lambda_{\min}$. The triangle inequality gives $\|(VU-I)f\|^2\le2\lambda_{\min}$, hence $|\langle f,VUf\rangle|\ge1-\lambda_{\min}$. Together these give $\lambda_{\min}\ge b/(1+b)$ with $b=2\sin(B/2)$ for small positive B.

For the upper bound use the normalized trial vector proportional to $\exp(-Bx^2/2)$ on a cell centered at zero. The ends are exponentially small since $Bp^2$ grows linearly with p. Rescale to $y=\sqrt B x$. Dividing the shift energy by B gives in the Riemann sum limit the integral of the squared derivative of $\exp(-y^2/2)$ divided by its squared norm, or 1/2. The phase energy divided by B tends to the mean of $y^2$ against the normalized Gaussian intensity, also 1/2. Gaussian tails control both limits using the mean-value bound for the shift and $|e^{it}-1|\le |t|$ for the phase. Thus the trial energy is $B(1+o(1))$.

Choose $p=12/h^2$. Then $m\to\sqrt{2\pi r/12}$ for the lowest band at fixed r. At any fixed $0<v<1$ the low-q solution has $q=\sqrt{\lambda}\,v/\sqrt s+O(\lambda^{3/2})$. Expanding the phase gives
$$
R=\sqrt s-\frac{\lambda v^4}{24s^{3/2}}+O(\lambda^2).
$$
Indeed, set $q=\sqrt{\lambda}\,a$ and expand $E/\sqrt{\lambda}-av$ at the stationary point $a=v/\sqrt s$. Its leading derivative vanishes. Only the quartic correction to the lattice dispersion contributes at first order in λ. The phase mismatch therefore vanishes as $h^2$.

For the lowest bands r = 1 through 6, at v = 0.8 the maximum absolute discrepancy from 0.6 falls from 0.02120 at h = 1/4 to 0.00409, 0.000982 and 0.000243 as h halves. At h = 1/32 the period is 12,288, and the endpoint masses are 0.723578 and 1.772114. Across the six modes the rates span 0.599757–0.599960.

This convergence is not uniform over all characters. For r = p/2 the phase alternates and the lowest eigenvalue stays $4-2\sqrt2$ at every tested spacing. Its rest frequency diverges. Even for finite masses this calculation tests motion along W only. A transverse magnetic phase remains. A standing transverse pattern with a moving envelope is not a three-dimensionally localized material clock.

## Computation and checks

The script uses even and odd reflection sectors to reduce each cyclic matrix to tridiagonal form. Sturm counts and bisection yield the ordered spectrum. The lowest eigenvector is unique and strictly positive by connectivity and negative hopping, so reflection puts it in the even sector. At p = 12 trace and squared trace agree with the original matrix, and the neutral eigenvalues agree with the explicit cosine spectrum.

For all 143 positive entries at v = 0.3 we also superposed two waves at $q\pm\delta$, tracked the beat maximum at the secant velocity, and unwrapped the complex phase there for 20 time units. Reducing δ from 0.02 to 0.002 reduced the largest absolute rate discrepancy from the derivative calculation from 0.0007021 to 0.00000703 or less. These checks use exact spectral evolution. They do not test nonlinear stability or an independently realized detector. Run python3 run.py using the standard library. A missing velocity solution is stored as null in results.json.
