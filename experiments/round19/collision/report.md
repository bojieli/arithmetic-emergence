# Two different clocks collide in a single nonlinear field

Two initially separated packets carrying internal harmonics zero and one approached each other, overlapped and separated again. At time 48 the outgoing signals still had two distinct phase rates. A small, increasing fraction of intensity and charge appeared in other harmonics. The individual modes interact even though the total charge stays conserved.

## Which dynamics are shared?

Use the logarithmic field with α = 0.1, internal circle length 12, and internal spacing $h^2$. To allow all harmonics to interact, evolve every internal sample explicitly. Reduce the two transverse spatial coordinates by
$$
\phi(x,y,W,s,t)=e^{-\alpha(x^2+y^2)/2}\psi(W,s,t).
$$
The transverse Laplacian contributes $-2\alpha+\alpha^2(x^2+y^2)$ times the field. The spatially varying part cancels the corresponding logarithm term. This leaves
$$
\psi_{tt}=\Delta_{W,h}\psi+\Delta_{s,h^2}\psi
-(1+2\alpha-\alpha\log|\psi|^2)\psi.
$$
This is an exact invariant family for continuous transverse coordinates with either discrete or continuous axial and internal directions. The earlier full Cartesian test discretized the transverse directions too. The present reduction excludes transverse scattering, breakup and impact parameters away from zero.

For internal index j, period $p=12/h^2$ and harmonic r, the initial axial packet multiplies $\exp(2\pi i rj/p)$. Its rest angular frequency is
$$
\omega_r^2=1+3\alpha+4\sin^2(\pi r/p)/h^4 .
$$
With $\gamma=(1-v^2)^{-1/2}$, launch at axial position c using
$$
u=e^{-\alpha\gamma^2(W-c)^2/2-i\omega_r\gamma v(W-c)},\qquad
u_t=(\alpha\gamma^2v(W-c)+i\gamma\omega_r)u.
$$
Use c = −12, v = 0.5 for r = 0 and c = 12, v = −0.5 for r = 1. Add fields and velocities before evolving. The logarithm acts on the total local intensity. There is no mode projection during evolution. A linear superposition of two independently propagated packets could never populate new harmonics. Separate launches provide matched controls for spectral leakage and drift.

## Observation protocol

Use nearest-neighbor differences, a leapfrog recurrence with Taylor startup, step $h^2/4$, periodic s, and fixed zero endpoints at W = ±40. Below squared amplitude $10^{-100}$ the numerical logarithm is clamped. Its potential convention differs from the corresponding continuous primitive only by a negligible amount of order this floor times α per site. Sample every half time unit. Integrate intensity, energy and phase charge averaged over the internal circle, multiplying by the transverse area factor $\pi/\alpha$. The energy uses half the sum of squared centered time derivative, the two gradient squares and $(1+3\alpha-\alpha\log|\psi|^2)|\psi|^2$. The phase charge integrates the imaginary part of $\bar\psi\psi_t$.

At each measurement take the Fourier coefficients at r = 0 and 1. For either harmonic use its own intensity centroid, interpolate its complex amplitude there with a cubic stencil, unwrap the phase and fit phase versus time by least squares. Report two windows, 0–10 and 38–48. Velocities use the same windows. Intensity and charge in all other harmonics follow by subtracting the two Fourier contributions from the totals. Tiny negative residuals near zero are floating-point rounding. The method uses internal-mode readout, so it assumes an observer can distinguish those patterns.

## What passed through?

At h = 1/4, p = 192 the two centroids were at 0.095 and −0.052 near time 24. At time 48 they were at 12.116 and −12.062. For the r = 0 mode, 98.19 percent of its remaining intensity was on the positive side. For r = 1, 98.73 percent was on the negative side. Fractions within six axial units of each measured centroid were 94.57 and 95.06 percent, compared with 99.82 and 99.83 percent in isolation.

| Harmonic | Incoming rate | Outgoing rate | Isolated outgoing rate | Incoming velocity | Outgoing velocity |
|---|---|---|---|---|---|
| 0 | 0.988347 | 0.990093 | 0.989041 | 0.49719 | 0.48897 |
| 1 | 1.087801 | 1.087557 | 1.088783 | −0.49676 | −0.49189 |

Total charge varied by less than $2.2\times10^{-13}$ relative and energy by less than $1.9\times10^{-7}$ in this collision. Harmonic zero lost 0.0661 percent of its initial charge and harmonic one lost 0.3818 percent. The remaining harmonics together held 0.2315 percent of total charge at time 48. Their intensity fraction rose from 0.0205 percent at time 24 to 0.1049 percent at 36 and 0.2058 percent at 48. The isolated controls had residual intensity fractions below $10^{-10}$. This finite observation cannot determine a final asymptotic scattering fraction or indefinite clock survival. Angular rates are measured after a mixture of transfer, radiation and velocity changes.

## Checks

| Axial spacing | Internal samples | Other intensity at 48 | Other charge at 48 |
|---|---|---|---|
| 1 | 12 | 0.37867% | 0.43663% |
| 1/2 | 48 | 0.22896% | 0.25878% |
| 1/3 | 108 | 0.21142% | 0.23806% |
| 1/4 | 192 | 0.20585% | 0.23150% |

At h = 1/2, halving the step changed the outgoing angular rates by under 0.000050 and the new intensity fraction by under 0.00000027. Enlarging the axial half-width from 40 to 48 changed that fraction by under $10^{-10}$. Rotating the initial r = 1 phase by 0.37 radians changed it by under 0.000000021. A constant relative phase here mainly translates the interference pattern around the internal circle. This does not test general changes of shape or robustness to arbitrary perturbations.

Run python3 run.py alongside mix.cpp with a C++17 compiler. All 15 simulations reproduced byte-for-byte. The key which equals 0 or 1 for the corresponding isolated launch and 2 for both together. For absent harmonics, phase and position have no meaning.
