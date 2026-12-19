# Can one density dip transport energy while remaining localized?

A plane of reduced density moved 119.073 sites in 100 time units. It kept 99.64 percent of its final gradient energy near the predicted location. A matched free control kept 2.45 percent there. This excitation extends across both transverse axes and every internal residue. A small transverse perturbation grew substantially. Stable three-dimensional particle transport remains unestablished.

## One fixed dynamics

Take the six-neighbor graph with central period 12 and unit spacing. Fields depending only on W are an exact invariant sector. All four X and Y terms in the Laplacian cancel. On the remaining line we evolve

$$
i\dot u_j=2u_j-u_{j-1}-u_{j+1}+(|u_j|^2-1)u_j.
$$

For $a=\sqrt{1-b^2}$, initialize $u_j=a\tanh(aj/\sqrt2)+ib$. This joins two different phases of a unit density background. The global phase convention can make one end equal to 1. In the continuum replacing the second difference by a second derivative gives a traveling solution by replacing j with $j-\sqrt2 bt$, as direct differentiation verifies. We use that speed only as a reference. Unit spacing stays fixed throughout.

The initial transverse shape is exactly uniform. The open chain has sites −384 to 384 with missing exterior bonds. Time integration uses classical fourth-order Runge–Kutta at step 1/40. The conserved gradient plus potential energy per transverse site is

$$
H=\sum_j|u_{j+1}-u_j|^2+\frac12\sum_j(1-|u_j|^2)^2.
$$

We monitor the signed density deficit $\sum_j(1-|u_j|^2)$ as well. For the free control alone we omit the on-site nonlinearity and its energy. This control starts with identical complex data and uses identical sampling, boundaries, time steps and spatial spacing. For both equations split each gradient bond equally between endpoints and count the fraction of total instantaneous gradient energy within 12 sites of the continuum prediction. A parabolic interpolation of the lowest site density and its two neighbors estimates position.

## Measurements at time 100

| b | Continuum displacement | Measured displacement | Gradient energy nearby | Free control nearby |
|---|---|---|---|---|
| 0.70 | 98.995 | 97.449 | 99.29% | 5.88% |
| 0.85 | 120.208 | 119.073 | 99.64% | 2.45% |
| 0.95 | 134.350 | 133.721 | 99.75% | 0.11% |

For b = 0.85 the same region holds 99.65 percent of the full nonlinear energy. Halving the time step changes the position by less than 0.00000004 sites. Increasing the half-length to 512 gives the same recorded position. Across 15 runs the largest absolute relative variations in energy and deficit at ten-unit sampling intervals were below $10^{-7}$ and $10^{-8}$ respectively.

## Can a perturbation bend the plane?

In the sector independent of Y and the central coordinate, perturb the plane by $d_j(t)\cos(kx)$ to first order. The exact tangent equation is

$$
i\dot d_j=-\Delta_W d_j+(4\sin^2(k/2)+|u_j|^2-1)d_j+2u_j\operatorname{Re}(\bar u_j d_j).
$$

Initialize d with the spatial derivative of the continuum launch profile. This corresponds to a small sinusoidal displacement. At b = 0.85, the final line norm divided by its initial value was 1.010 for k = 0. For k = 0.05, 0.10, 0.15, 0.20, 0.30 and 0.50 the factors were 3.47, 13.03, 20.85, 6.10, 0.88 and 0.89. At k = 0.15 the amplification measured inside the moving region was 20.74. Halving the time step changes the full amplification factor by less than one millionth. These are finite-time linear responses. They do not prove asymptotic instability or predict the fate of a finite perturbation.

Run python3 run.py with a C++17 compiler to regenerate results.json. The 15 runs include the three launches and free controls, two convergence checks, six transverse frequencies and one smaller time step at k = 0.15.
