# Head-on collisions of Gaussian Q-balls

**Finding.** In a complex logarithmic Klein–Gordon model the phase between two incoming packets affects the conserved charge transported across the collision plane. For equal positive charges with phase offset $\pi/2$, the charge on the right decreases from 2 to 1.54922 while the total remains 4 to numerical accuracy. The corresponding in-phase and antiphase initial data keep half the charge on each side by symmetry. These are finite-time simulations of a prescribed nonlinear field on flat spacetime.

## Exact reduction and initial data

Take
$$
\phi_{tt}=\Delta\phi-(1-\log|\phi|^2)\phi,\qquad
\phi=\psi(x,t)\exp[-(y^2+z^2)/2].
$$
Define the nonlinear term at zero by continuity. The transverse Laplacian contributes $y^2+z^2-2$, and the logarithm cancels the quadratic dependence exactly. Therefore
$$
\psi_{tt}=\psi_{xx}-(3-\log|\psi|^2)\psi.
$$
Every solution in this sector lifts to the three-dimensional equation. The reduction excludes transverse perturbations, nonzero impact parameters and independent transverse radiation.

For $u=\pm0.4$, let $\gamma=(1-u^2)^{-1/2}$, $r=\gamma[x-u(t-20)]$, $s=\gamma[t-20-ux]$. A boosted solution is
$$
f=\exp(-r^2/2+i\omega s+i\delta),\qquad
f_t=(\gamma u r+i\omega\gamma)f
$$
for $\omega=\pm2$. Substitution at rest gives the frequency squared 4. At time zero sum both fields and their time derivatives, centered at −8 and +8. The packet on the left has $u>0$, $\omega=2$, $\delta=0$. The right packet has $u<0$ and the listed frequency sign and phase. The offset is defined at the nominal crossing event $(x,t)=(0,20)$. The free reference continues the exact isolated packets by addition. Their sum generally fails the nonlinear equation during overlap. The single-packet control uses only the left packet.

## Conserved quantities and transfer

Normalize the full three-dimensional integrals by $\pi^{3/2}$. Integrating over the transverse plane gives
$$
E=\frac1{\sqrt\pi}\int(|\psi_t|^2+|\psi_x|^2+(4-\log|\psi|^2)|\psi|^2)\,dx,
\qquad Q=\frac1{\sqrt\pi}\int\mathrm{Im}(\bar\psi\psi_t)\,dx .
$$
Here Q uses a convention giving an isolated packet charge $\omega$ and energy $9\gamma$. Initial pair energy is approximately 19.63961. The total charge is approximately 4 or zero. The continuum charge balance on the right gives
$$
Q_R(t)-Q_R(0)=-\frac1{\sqrt\pi}\int_0^t\mathrm{Im}(\bar\psi\psi_x)(0,\tau)\,d\tau
$$
for vanishing current at infinity. An independent time quadrature of the current gives −0.450777 for the equal-charge quarter-cycle offset. The largest sampled discrepancy between flux and half-space change among all finest runs is 0.000218. At equal signs and offset zero or $\pi$, spatial parity forces the current to vanish. At opposite signs, reflection combined with complex conjugation and a constant phase forces the energy density to be even.

## Results at time 40

The table uses mesh spacing 0.025. $E_C$ covers $|x|\le3$. The reference discrepancy is $D=\|\,|\psi|-|f_1+f_2|\,\|_{L^2(dx)}/\sqrt{2\sqrt\pi}$. It removes any pointwise overall phase difference and retains changes in shape and position. The single-packet control uses the analogous one-packet normalization.

| Right frequency | Offset | $Q_R$ | $E_R/E$ | $E_C/E$ | D |
|---|---:|---:|---:|---:|---:|
| +2 | 0 | 2.00000 | 0.50000 | 0.04663 | 0.27172 |
| +2 | $\pi/2$ | 1.54922 | 0.41377 | 0.00827 | 0.87809 |
| +2 | $\pi$ | 2.00000 | 0.50000 | <0.00001 | 0.63092 |
| −2 | 0 | 1.82219 | 0.50000 | 0.01735 | 0.43374 |
| −2 | $\pi/2$ | 1.82548 | 0.50000 | 0.01790 | 0.35467 |
| −2 | $\pi$ | 1.82273 | 0.50000 | 0.01800 | 0.45128 |

For opposite charges $Q_R$ begins at −2. Free passage would give approximately +2 in every case at time 40. The measured half-space charges include all field components. Their values do not assign a permanent identity to either outgoing object. The central energy fraction at time 20 exceeds 0.994 in every collision. The finite observation interval cannot establish asymptotic capture, radiation fractions or stability.

## Resolution and replication

Run python3 run.py with a C++17 compiler named c++ available. It builds in a temporary directory and writes results.json. Classical fourth-order Runge–Kutta uses step $0.4h$, a fourth-order centered second derivative and fixed zero outer two grid layers on $[-56,56]$. The initial centers are 48 from the nearest boundary and the continuum signal speed is one. Gaussian tails extend beyond the box. Total energy uses the quadratic form of the discrete negative Laplacian. Local energy diagnostics instead use a fourth-order centered first derivative squared. The half-line and central-window integrals half-weight boundary points. Flux uses trapezoidal quadrature at every step.

Over snapshots every two time units, the largest relative energy drifts for $h=0.1,0.05,0.025$ were approximately $8.50\times10^{-5},1.01\times10^{-5},1.51\times10^{-6}$. The finest maximum absolute total charge drift was below $3.7\times10^{-8}$. The two finest terminal $Q_R$ and D values differ by less than $5.8\times10^{-5}$ in every case. The isolated-packet D fell from about 0.000519 to 0.0000316 to 0.0000019. The nonlinearity has a singular derivative at zero, so formal stencil order alone gives no global error certificate. The potential is unbounded below at large amplitude. These tests give no general stability theorem or experimental identification with light or matter.
