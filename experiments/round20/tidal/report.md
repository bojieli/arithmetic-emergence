# Two freely falling localized clocks in a prescribed gravitational field

A moving extended clock can disagree with a point prediction for two reasons. Its center may take a different path. Its internal rotation may also accumulate a different elapsed time from the proper time along its own center. We measured both effects separately. For our two preparations the largest error in the distance fallen decreased from 26.39 percent to 0.157 percent as the variation scale of the metric grew from 6 to 96. The largest fractional discrepancy of phase time from the proper time of the measured center decreased from 0.434 percent to 0.00625 percent.

## Model and preparation

Use the same nonlinear logarithmic rotor as in round 19, with $\alpha=0.1$ and a single internal harmonic r equal to 0 or 1. Take the metric $ds^2=-N^2dt^2+dx^2+dy^2+dz^2$, with
$$
N(x)=0.8+0.2\tanh^2(x/L),\qquad
C_r=1+4\sin^2(\pi r h^2/12)/h^4 .
$$
The periodic internal coordinate has length 12 and spacing $h^2$. Multiplying the axial field u by the internal character and the transverse factor $\exp[-\alpha(y^2+z^2)/2]$ exactly reduces the spatial continuum equation in this sector to
$$
u_{tt}=N\partial_x(Nu_x)-N^2(C_r+2\alpha-\alpha\log |u|^2)u.
$$
The lapse, common minimal coupling and initial state are assumptions. The source, gravitational feedback, stability against transverse disturbances and mixing with other harmonics remain outside the model. The base discretization approximates this reduced equation.

Launch at $X_0=L/2$ with $u=\exp[-\alpha(x-X_0)^2/2]$ and $u_t=i\omega N u$ where $\omega=\sqrt{C_r+3\alpha}$ is the flat-space rest frequency. This gives zero current and the same normalized Gaussian charge profile for both labels. No adjustment of the initial shape to the well is made. Excitation of internal modes may therefore contribute to the phase error. The initial RMS width is $\sigma=1/\sqrt{2\alpha}=\sqrt{5}$. Varying L changes the relative width while preserving both the release lapse and the dimensionless trajectory of the reference point.

## A prediction for the initial acceleration

The conserved density and flux are $q=\mathrm{Im}(\bar u u_t)/N$ and $J=-N\,\mathrm{Im}(\bar u u_x)$. Thus $\dot X=\int J\,dx/\int q\,dx$ for the charge centroid. Differentiating the current at release gives $\partial_tJ=-\omega NN'|u|^2$. Consequently the initial coordinate acceleration is
$$
\ddot X(0)=-\langle NN'\rangle_q
=-\frac{1}{L}\left[g(1/2)+\frac{\sigma^2}{2L^2}g''(1/2)+O(\sigma^4/L^4)\right],
$$
where $g(y)=n(y)n'(y)$ for $n(y)=0.8+0.2\tanh^2 y$. The average is independent of r. Reflection symmetry of the launch removes the term linear in relative width. The first term alone is the acceleration of a point. At L = 6 the full average is −0.015007 against −0.020418 for the point. At L = 96 the average is −0.00127437 against −0.00127611. The two-term expansion gives −0.00127437 there. Independent quadrature of the launch average and the extrapolated first-step current derivative agree to better than $4\times10^{-8}$ relatively across the ten cases.

## Measuring the two effects separately

For the reference point use $s=t/L$, $y=x/L$, normalized momentum p and $\zeta=\tau/L$. Integrate
$$
y'=np/\sqrt{1+p^2},\qquad p'=-n'\sqrt{1+p^2},\qquad
\zeta'=n/\sqrt{1+p^2}
$$
from $(1/2,0,0)$ to $s=2$, with the prime on n denoting the derivative with respect to y. Fourth-order Runge–Kutta with scaled step 1/4096 gives $x_{\mathrm{point}}/L=0.27212818$ and $\tau_{\mathrm{point}}/L=1.64376361$.

For the field use the measured X and flux at each step. Integrate $\tau_X=\int\sqrt{N(X)^2-\dot X^2}\,dt$ by trapezoids. Interpolate u cubically at X, unwrap its phase and divide the phase advance by the flat rest frequency to obtain $T_\phi$. The total timing departure is
$$
T_\phi-\tau_{\mathrm{point}}=(\tau_X-\tau_{\mathrm{point}})+(T_\phi-\tau_X).
$$
At L = 24 for r = 0, the two terms are +0.03473 and +0.03921. For r = 1 they are +0.03421 and +0.03844. At L = 96 they fall to +0.00916 and +0.00973 for r = 0, and +0.00908 and +0.00986 for r = 1. The two effects are comparable here. Treating the entire discrepancy as a failure of a clock to measure proper time would overstate its error.

The relative displacement shortfalls for r = 0 at L = 24, 48 and 96 were 2.394, 0.618 and 0.157 percent. The corresponding phase-time excesses over $\tau_X$ were 0.0993, 0.0241 and 0.00617 percent. These finite-time trends are consistent with quadratic dependence on relative width at large L. Only the launch expansion above is an analytic prediction of that order. The measurements do not establish a universal late-time coefficient.

## Checks

Run python3 run.py with a C++17 compiler. The 38 evolutions use centered leapfrog with a Taylor start, face-centered lapse in the flux difference, zero boundary values, and a logarithm floor of $10^{-220}$ on the squared amplitude. The default box half-width about release is $24+L/2$. The main grids have h = 1/4, 1/8 and 1/16 with step h/4. The results above extrapolate each normalized error by $(4F_{1/16}-F_{1/8})/3$. The coarser pair of grids changes these extrapolations by less than $3.4\times10^{-7}$ for position divided by L, $8.0\times10^{-8}$ for path time divided by L and $9.4\times10^{-8}$ for clock error divided by L. These differences estimate numerical sensitivity, without a guaranteed error bound. Halving the time step at fixed h = 1/8 and L = 24 changes the final position by at most 0.0011. Doubling the box at that spacing for L = 24 and 96 changes the final position by less than $10^{-8}$.

The charge is conserved to relative error below $2.3\times10^{-14}$. The maximum integrated energy drift is below $2.2\times10^{-6}$ relative to the initial value. Negative charge contributes at most $4.3\times10^{-7}$ of net charge in magnitude. In a flat control at h = 1/16 the clocks stay centered to better than $10^{-10}$ and the largest absolute phase-time error after 48 units is 0.000653 or less. Repeated runs reproduced results.json byte-for-byte.
