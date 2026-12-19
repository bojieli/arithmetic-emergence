# Does the integer winding of a localized clock change its path?

A neutral packet launched along X at 0.4 moved 2.398 units in six time units with no sideways deflection. With one positive internal turn the charge center reached (1.213, −1.611). Reversing the winding sent it to (1.213, +1.611). Along W the same first harmonic instead supported a phase clock close to the special-relativistic rate. The winding also changes the packet's rest width and frequency.

## Same arithmetic, changed waves

Restore the arithmetic graph connection in the logarithmic rotor. With $ph^2=12$, Y hopping advances the internal residue by the integer X index. For a pure internal harmonic r the forward Y phase is $\exp(iBxh)$ with $B=2\pi r/12$. A directed rectangle of a by b edges therefore measures phase $2\pi rab/p$. The axial W direction commutes with X and Y. We retain the independent central Laplacian of the rotor, contributing $\lambda_r=4\sin^2(\pi r/p)/h^4$. This adds a coupling beyond the six basic graph hops. Single-harmonic reduction is exact because the logarithmic force depends on the intensity and preserves that harmonic.

In the continuous base with finite internal circle, let $\alpha=0.1$ and $D_y=\partial_y+iBx$. The reduced field obeys
$$
u_{tt}=(\partial_x^2+D_y^2+\partial_w^2)u-(1+\lambda_r-\alpha\log |u|^2)u .
$$
A resting solution is
$$
u=\exp[-\beta(x^2+y^2)/2-\alpha w^2/2-iBxy/2+i\omega t],
\qquad
\beta=\frac{\alpha+\sqrt{\alpha^2+B^2}}2,\qquad
\omega^2=1+\lambda_r+2\beta+\alpha .
$$
Indeed the imaginary linear terms cancel in the covariant Laplacian and the remaining transverse quadratic coefficient is $\beta^2-B^2/4-\alpha\beta=0$. This explains why the ordinary nonmagnetic Gaussian calibration needs adjustment. The sign of r is invisible to the rest width and frequency. It is visible to the trajectory.

## Direct transverse evolution

Factor out the stationary Gaussian in W. This leaves the exact continuous reduction on X,Y with constant term $1+\lambda_r+\alpha$. We discretize those two directions at h, keeping the Y phase in the nearest-neighbor differences. In particular the rest solution above is only approximate on this grid. Initialize
$$
u_0=\exp[-\beta(\gamma^2 x^2+y^2)/2-iBxy/2-i\gamma\omega vx],\qquad
\dot u_0=(\beta\gamma^2 vx+i\gamma\omega)u_0,
\quad \gamma=(1-v^2)^{-1/2}.
$$
This is a prepared kick on a contracted envelope. A transverse boost is not an exact solution of the fixed magnetic equation. No trajectory is imposed after launch.

Measure charge density $q=\mathrm{Im}(\bar u u_t)$ and its centroid (X,Y). At h = 1/8 the r = 2 launch reached (0.2604, −1.5826), indicating stronger turning without a proportional change in final Y. A rest launch has zero net drift. For r = 1 the Y coordinates were −1.53429, −1.59527 and −1.61066 at spacings 1/2, 1/4 and 1/8. Reflected trajectories for negative r and reversed v follow symmetry. They check the signs of the implementation.

Keeping the r = 1 central eigenvalue but suppressing the magnetic connection and preparing the matching ordinary Gaussian gave (2.39751, 0). Switching off only the connection while retaining the original magnetic initial field and velocity gave (2.40382, 0.03139). Thus the initial phase profile alone does not explain the large deflection. The radial RMS intensity width at arrival was 1.828 for the connected case and 2.806 when only the links were changed. The intensity centroid of the connected packet was (1.072, −1.611), distinct from its charge center. This limits the precision of a single point-particle interpretation.

### A checked dynamical identity

With $D_x=\partial_x$, define $P_j=-\mathrm{Re}\int\bar u_t D_j u$ and $Q=\int q$. Integration by parts using $[D_x,D_y]=iB$ and charge conservation gives
$$
\frac{P_x(t)-P_x(0)}Q=B[Y(t)-Y(0)],\qquad
\frac{P_y(t)-P_y(0)}Q=-B[X(t)-X(0)] .
$$
The initial centroids vanish here. With centered covariant differences, the largest Euclidean residual over 13 observation times fell from 0.05286 to 0.01366 to 0.00344 for r = 1 at speed 0.4. This tests the connection between the signed rectangle phase and momentum transfer. It does not establish a circular orbit or a universal force law in nature.

## Longitudinal control

For W motion the transverse magnetic Gaussian remains analytically fixed on a continuous transverse plane. We evolve a one-dimensional W grid using the reduced constant $1+\lambda_r+2\beta$ and the analogous boosted Gaussian with axial width parameter α. The continuous W solution is an exact boost because the transverse connection is independent of t and w. We track the phase by dephasing the known launch slope around the measured charge center and averaging the complex signal with magnitude weights.

For r = 1 the ratio of the phase advance to $6\omega$ fell from 0.91930 to 0.91721 to 0.91669, compared with $\sqrt{1-0.4^2}=0.91652$. At h = 1/8 the axial charge center moved 2.39706 units. In a separate static two-dimensional run the r = 1 measured phase ratio was 0.999869 relative to the rest formula. The two controls use different analytic transverse reductions. Neither evolves unconstrained three-dimensional perturbations. The transverse launch is a nonlinear localized field and can involve many linear magnetic bands. Its finite-time turning is compatible with the low linear band's lack of unrestricted transverse transport.

## Numerical checks

Run python3 run.py with a C++17 compiler. There are 57 simulations, each using centered leapfrog with a second-order startup, zero boundaries at ±16, intensity floor $10^{-120}$ and default step h/6. At h = 1/8 halving the time step moved the r = 1 final charge center by 0.000282 or less. At h = 1/4 extending the boundaries to ±20 changed its recorded position by less than $10^{-8}$. Across all runs sampled charge changed by less than $5.5\times10^{-14}$ relatively. For the finest r = 1 transverse launch the sampled relative energy drift was below $5\times10^{-6}$. Energy and charge in the output are grid sums within each reduced problem, without common volume factors. The experiments prescribe the arithmetic graph and its phase connection. They do not evolve a dynamical electromagnetic field.
