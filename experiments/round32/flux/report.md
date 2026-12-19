# Which energy can boundary detectors recover?

With a calibrated starting value, complete measurements of power crossing a closed boundary determine the energy **inside** it. A distant perturbation can double total field energy while leaving every such reading unchanged over a finite interval. The distinction matters even if the detector captures every incoming and outgoing pulse that reaches it.

## From local conservation to a detector

For a logarithmic field $\phi$ in three base dimensions and a periodic internal coordinate s, use

$$
\phi_{tt}=\Delta\phi+\phi_{ss}-(1-a\log|\phi|^2)\phi,\qquad a=0.1.
$$

Multiplying by the conjugate time derivative and taking the real part gives the local energy law. Averaged over s, its density and spatial current are

$$
e=\tfrac12\left\langle|\phi_t|^2+|\nabla\phi|^2+|\phi_s|^2+
(1+a-a\log|\phi|^2)|\phi|^2\right\rangle_s,
\qquad S=-\operatorname{Re}\langle\bar\phi_t\nabla\phi\rangle_s.
$$

Periodicity cancels the internal boundary term. In a fixed volume D with outward normal n,

$$
E_D(t)=E_D(0)-\int_0^t\int_{\partial D}S\cdot n\,dA\,d\tau .
$$

The identity holds for general sufficiently regular fields. An initial regional energy measurement fixes the integration constant. Knowledge of instrument units alone cannot supply that number. If any part of the boundary is missed, the omitted signed integral is the error before numerical and calibration errors. Its absolute value is at most the integral of absolute power on the omitted surface, which requires a separate measurement or bound.

## Test geometry and independent measurements

Restrict the numerical experiment to $\phi=e^{-a\rho^2/2+iks}u(x,t)$ where $\rho^2=y^2+z^2$, $k=\pi/3$. This gives the exact axial equation

$$
u_{tt}=u_{xx}-(1+2a+k^2-a\log|u|^2)u .
$$

Use a cylinder $|x|\le1$, $\rho\le3$. Write $p=u_t$, $V=9a$, $B=1-e^{-V}$ and $C=aVe^{-V}$. After dividing by $\pi/a$, the independent volume measurement is

$$
\int_{-1}^1\left\{\frac B2\left[|p|^2+|u_x|^2+(1+3a+k^2-a\log|u|^2)|u|^2\right]-C|u|^2\right\}dx .
$$

In the same units incoming powers at the left and right caps are respectively $-B\operatorname{Re}(\bar p u_x)$ at $x=-1$ and $+B\operatorname{Re}(\bar p u_x)$ at $x=1$. The curved wall contributes $-2C\int_{-1}^1\operatorname{Re}(\bar u p)dx$. The code uses the transverse Gaussian to evaluate surface integrals analytically. The energy reconstruction uses only these three time series after calibration. Volume and boundary diagnostics share the simulated state.

## Four preparations

Use $v=0.6$, $\gamma=1.25$, $\omega^2=1+3a+k^2$ and the crossing data

$$
u_0=e^{-a\gamma^2x^2/2-i\omega\gamma vx},\qquad
p_0=(a\gamma^2vx+i\omega\gamma)u_0 .
$$

1. The Gaussian uses these initial values unchanged.
2. Near shells add $b e^{-i\omega\gamma vx}\max(1-(|x|-7)^2,0)^4$ to velocity only.
3. Far shells replace 7 by 16.
4. The deformed pulse uses $u_0[1+0.45\cos(2x)e^{-x^2/4}]$ and velocity $p_0+(0.4-0.2i)e^{-i\omega\gamma vx-(x+0.7)^2}$.

The shell coefficient is $b=5.349149638$ rounded. As in round 31, the kinetic cross term is odd and the extra energy is $(\pi/a)b^2(65536/109395)$, equal to the entire starting Gaussian energy. Both shell cases double global energy. The nearest disturbances start five and fourteen units from the cylinder. With wave speed one the far shells are invisible throughout the 12-unit observation interval. The near shells eventually change the volume energy by as much as 52.26% of its initial value relative to the unperturbed run.

## What measurement coverage changes

All percentages below use the initial regional energy as the denominator. The reported deterministic error is the largest absolute deviation from the directly integrated volume energy over all sampled times. With complete boundary coverage at the finest spacing, errors are 0.000179% for the Gaussian and far shells, 0.00548% for near shells and 0.00130% for the deformed pulse.

For near shells the initial reading is 130.774. By time 12 the left cap has admitted a net 100.430, the right cap has lost 209.053 and the wall has admitted 1.668. The flux estimate is 23.81943 against 23.81926 from the volume. Omitting the wall raises the maximum error to 1.59%. Omitting the right cap raises it to 160.9%. An open detector could still succeed with extra model assumptions that reconstruct missing terms. These trials omit them entirely.

## Calibration, noise and resolution

Sample the near-shell simulation every $\delta$ time units with $m=12/\delta$ intervals. Model independent Gaussian errors of standard deviation $0.01 E_D(0)$ per unit time on each of the three power channels. The trapezoidal integral has error standard deviation $0.01\delta\sqrt{3(m-1/2)}$ in initial energy units. The script draws 20,000 seeded samples from this exact aggregate error law at each cadence, adding deterministic endpoint error.

At 32 readings per unit, endpoint RMS error is 1.06% and the sampled 95th percentile absolute error is 2.07%. Adding independent 1% initial calibration uncertainty gives 1.46% RMS. A constant positive bias of 0.1% of initial energy per time unit on each channel adds 3.6% over 12 units. More frequent sampling suppresses independent fixed-variance reading errors. It cannot eliminate that bias. These are assumed detector errors, with no experimental instrument data.

Run `python3 run.py` with C++17. The solver uses velocity Verlet, centered spatial differences, zero exterior values beyond $[-30,30]$, and step size half the spatial spacing. The discrete stencil cannot reach the cylinder from the outer grid boundary during this run. Spatial and temporal integrals use trapezoidal quadrature. Refining spatial spacing from 1/16 through 1/32, 1/64 and 1/128 gives near-shell maximum balance errors of 0.3445%, 0.0869%, 0.0219% and 0.00548%. This convergence checks the continuum balance numerically. The reconstructed regional history still supplies no upper bound on an unobserved exterior contribution.
