# Three localized clocks at one gravitational potential

A common static lapse gives the same fractional clock shift in a spatially uniform region. In a curved region, extended clocks can give different readings even when their centers are fixed at exactly the same rate. As we reduced curvature without changing the central lapse, all three readings approached the point prediction 0.8. Their leading corrections depend on the internal mode and on what is held fixed during calibration.

## One field and three preparations

Keep the logarithmic interaction of round 18 with $\alpha=0.1$, unit base mass squared and a periodic internal direction of length 12, spacing $h^2$ and $p=12/h^2$ sites. Use the continuum Cartesian base and the prescribed metric
$$
ds^2=-N(x)^2dt^2+dx^2+dy^2+dz^2,\qquad
N(x)=0.8+0.2\tanh^2(x/L).
$$
The field has a single internal character and a transverse Gaussian,
$$
\phi_j=e^{2\pi i rj/p}e^{-\alpha(y^2+z^2)/2}u(x,t),\qquad
C_r=1+4\sin^2(\pi r/p)/h^4.
$$
Choose r equal to 0, 1 or 3 in separate runs. The internal Laplacian and logarithmic potential are both included in the local rest-energy term. The transverse Laplacian contributes $-2\alpha+\alpha^2(y^2+z^2)$, and the logarithm removes the quadratic term. Thus in this sector minimal coupling gives exactly
$$
u_{tt}=N\partial_x(Nu_x)-N^2(C_r+2\alpha-\alpha\log |u|^2)u.
$$
This reduction holds in the continuous base with discrete internal sites. The axial finite differences below approximate that equation. The lapse and its universal coupling are external assumptions. The experiment supplies no source for the lapse. It tests separate internal modes, with no guarantee against off-sector perturbations.

## Fixing the clock's state

A change in amplitude changes frequency in a logarithmic oscillator. To identify the same clock at different locations we fix its conserved charge. Omitting the common transverse and internal factors, the charge is $\int\mathrm{Im}(\bar u u_t)/N\,dx$. In flat space the unit-amplitude stationary state has $F_0=e^{-\alpha x^2/2}$ and $\omega^2=C_r+3\alpha$. We set $Q=\omega\sqrt{\pi/\alpha}$ for every comparison of that label at fixed h. Different labels have different Q.

Find a stationary state $u=F(x)e^{i\Omega t}$ by solving both
$$
-(NF')'+N(C_r+2\alpha-\alpha\log F^2)F-\frac{\Omega^2}{N}F=0,\qquad
\Omega\int F^2/N\,dx=Q.
$$
Use even F with zero derivative at the center and zero boundary value far away. For a constant lapse n, $F=F_0$ and $\Omega=n\omega$ solve both equations exactly. Calibrate against the flat numerical solution of the same mesh. Stationary phase ratios compare ideal clock rates in a common coordinate time. An exchange of electromagnetic signals between clocks was not simulated.

## A finite-size prediction

Let $N=n+W$ with n fixed at 0.8. Use angle brackets for averages weighted by $F_0^2$. Vary the stationary equation, multiply by $F_0$ and integrate by parts. The linearized radial operator acting on $F_0$ gives $-2n\alpha F_0$. The charge condition gives
$$
2\langle \delta F/F_0\rangle
=\langle W\rangle/n-\delta\Omega/(n\omega).
$$
Eliminating the profile variation then gives
$$
\frac{\delta\Omega}{\omega}
=\frac{(2\omega^2-2\alpha)\langle W\rangle+
2\alpha^2\langle x^2W\rangle}{2\omega^2-\alpha}.
$$
For constant W this is W as required. For the broad well use $W=0.2x^2/L^2+O(x^4/L^4)$ in the clock region. The Gaussian moments are $1/(2\alpha)$ and $3/(4\alpha^2)$. On the smooth equilibrium branch the resulting leading prediction is
$$
\frac{\Omega}{\omega}-0.8
\simeq \frac{0.2}{2\alpha L^2}\frac{2\omega^2+\alpha}{2\omega^2-\alpha}.
$$
Thus a plain average of clock rates over the original intensity misses a mode-dependent term. This local expansion assumes the broad-well limit, smooth dependence on curvature and negligible tails. At L = 192, measured shifts on the finest mesh divided by this formula were 0.99883, 0.99865 and 0.99718. The approximation overestimates the shifts for strongly deformed clocks.

## Observed rates and checks

At spacing 1/64 the stationary ratios for r = 0, 1, 3 were 0.818017, 0.817160 and 0.813504 at L = 6. The axial charge RMS widths contracted from 2.236 in flat space to 1.650, 1.600 and 1.364. At L = 24 the ratios were 0.801755, 0.801716 and 0.801553. At L = 96 they were 0.800117, 0.800115 and 0.800110. All constant-lapse controls gave 0.8 to numerical precision.

Run python3 run.py with a C++17 compiler. The stationary solver uses face-centered flux differences and Newton iteration with a bordered tridiagonal Jacobian. A logarithm floor of $10^{-200}$ is applied to squared amplitudes. The output codes L = −1 and 0 denote flat N = 1 and constant N = 0.8. Of 144 stationary solves the largest unscaled differential residual was $1.11\times10^{-11}$ or less. Refining from 1/32 to 1/64 changed ratios by at most $3.17\times10^{-7}$. Increasing the half-domain from 24 to 32 at 1/32 did not change the reported ratios at stored precision.

As a time-domain consistency check, initialize the solved profile with $u_t=iQF/\int(F^2/N)dx$. Evolve for 64 time units with centered leapfrog and a second-order Taylor start. Unwrap the phase at x = 0 and divide the phase advance by elapsed time. At spacing 1/32 and time step 1/256 the ratios at L = 6 were 0.8180167, 0.8171593 and 0.8135027. The largest difference against the corresponding stationary ratio fell from $4.36\times10^{-5}$ at spacing 1/8 and time step 1/32 to $6.81\times10^{-7}$ or less at the finest time step. Across 60 evolutions the maximum sampled relative charge drift was below $1.5\times10^{-13}$. The preparation uses the equilibrium solution, so the evolution checks phase readout and discretization without demonstrating spontaneous formation or long-term stability. Two runs reproduced results.json byte-for-byte.
