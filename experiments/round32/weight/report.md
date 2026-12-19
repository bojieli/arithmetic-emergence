# Can local clock measurements tell us how much the clock weighs?

A flat Gaussian estimate can be wrong by tens of percent even when the central lapse differs from unity by only a few percent. A more informative calculation uses the same local measurements to start an outward integration of the assumed gravitational and matter equations. The result can be accurate on a finite interval, but it is sensitive to small errors in the clock reading.

We assume spherical symmetry, a single stationary internal mode, the logarithmic interaction and the Einstein equations throughout. The source configurations come from the round 28 solver, repeated here. No coefficients in the estimates below were fitted to these data. The target M is the asymptotic gravitational mass inferred from the spatial potential. This experiment measures inference conditional on a model. It does not infer the laws of gravity from local clock data.

## What is measured

Use internal labels j = 0, 1, 3 with $C=1+(\pi j/6)^2$ and $\alpha=0.1$. At each coupling $\kappa=4\pi G$ of 0.00001, 0.0001 and 0.001, prepare radial equilibria with charge equal to 0.75, 1 and 1.25 times the corresponding unit-amplitude flat Gaussian charge. The 27 preparations are each solved at three resolutions. Charge identifies a preparation in the forward solver. It is withheld from the local estimates.

The field is $f(r)e^{i\Omega t}$ and the isotropic metric has lapse N and spatial length factor $\psi^2$. The central observer measures the peak $F=f(0)$ and local proper angular frequency $w=\Omega/N(0)$. A distant static observer receives the coordinate frequency $\Omega$ under ideal redshift transport. We assume exact identification of j. The code extrapolates the center using the even interpolant through the first three cell centers. In the inverse tests w is treated as a supplied local measurement.

## Why the flat formulas disagree

For a flat Gaussian the round 31 estimators at zero velocity reduce to
$$
W^2=C+3\alpha-\alpha\log F^2,\qquad
M_F=(\pi/\alpha)^{3/2}F^2(W^2+\alpha/2).
$$
Inverting the same relation using a frequency w gives
$$
M_w=(\pi/\alpha)^{3/2}(w^2+\alpha/2)\exp[(C+3\alpha-w^2)/\alpha].
$$
The formulas assume a fixed Gaussian width. Self-gravity changes that width. In fact the central matter equation in a regular local orthonormal radial coordinate s implies
$$
\beta=-f''(0)/F=(w^2-C+\alpha\log F^2)/3 .
$$
Consequently $w^2-W^2=3(\beta-\alpha)$. A small width change can produce an exponentially amplified error in the frequency-only mass estimate.

As an intermediate test, insert the Gaussian $F\exp(-\beta s^2/2)$ with the locally inferred curvature into the Euclidean matter energy, taking w constant. This gives
$$
M_\beta=\tfrac12 F^2(\pi/\beta)^{3/2}
[w^2+C+\alpha-\alpha\log F^2+\tfrac32(\alpha+\beta)] .
$$
It still omits radial variation in the lapse, deviations from a Gaussian and binding. It approximates a curved field by its local second-order shape.

For j = 3 at coupling 0.001 and reference charge, the peak is 1.17199, central lapse 0.97851 and local frequency 1.95434. The distant mass is 667.357. The amplitude estimate gives 915.62, the local frequency estimate gives 404.91, and substituting the distant frequency without a redshift correction gives 1967.92. Using both peak and local frequency with the original fixed volume gives 935.88. The central curvature is 0.12793, and the adjusted Gaussian estimate gives 643.31. Across the nine strongest-coupling cases the largest absolute relative errors for the peak, local phase and curvature estimates are 48.27, 47.81 and 4.24 percent respectively.

## What a full spatial measurement adds

Use the actual radial field and the local density
$$
\rho=\tfrac12[(\Omega/N)^2 f^2+\psi^{-4}f'^2+U(f)],\quad
U(f)=f^2(C+\alpha-\alpha\log f^2).
$$
For the same j = 3 case, using the actual profile with flat energy weights gives 634.19. Correcting the local frequency gives 643.63 and correcting the spatial gradient gives 643.25. Including the proper volume $\psi^6 d^3x$ gives 672.29. Weighting that proper density by the lapse gives 662.27. The missing pressure term matters. Including the sum P of principal pressures gives the Komar integral $\int N(\rho+P)\psi^6 d^3x=667.35743$.

The Hamiltonian constraint supplies a second route,
$$
M=\int\psi^5\rho\,d^3x=
\int\psi^6\rho\,d^3x-\frac{2}{\kappa}\int|\nabla\psi|^2\,d^3x.
$$
Both volume identities agree with the far spatial coefficient to relative precision $10^{-9}$ or better on all meshes because the discrete constraint has a matching summation identity. On the finest mesh the largest relative Komar discrepancy across all 27 cases is below $2\times10^{-6}$.

## Reconstructing a profile from the center

The preceding formulas do not settle whether local data suffice if the observer knows the entire differential equation. We therefore use only F, w and j, together with the assumed coupling constants, as inputs to an independent initial-value integration in areal radius s. Let $D=1-2Gm(s)/s$, $p=df/ds$, $\nu=\log N$, and $W(s)=\Omega/N(s)$. Then
$$
\rho=\tfrac12(W^2 f^2+Dp^2+U),\quad p_r=\rho-U,\quad
m'=4\pi s^2\rho,\quad
\nu'=\frac{Gm/s^2+\kappa s p_r}{D},
$$
$$
W'=-W\nu',\qquad
p'=\frac{(C-\alpha\log f^2-W^2)f}{D}
-\left(\frac2s+\nu'+\frac{D'}{2D}\right)p .
$$
The regular center has $m=p=0$, $f=F$, $W=w$. The absolute normalization of N cancels. No outer profile samples, asymptotic mass or redshift are needed for this reconstruction.

We integrated by fourth-order Runge–Kutta and examined even radii 2 through 16. At radius 12 the largest relative error of the enclosed mass compared with the distant mass across all cases fell from 0.0471 percent to 0.0116 percent to 0.00301 percent as the forward solver went from 320 to 640 to 1280 shells. Halving the outward integration step from 1/32 changed the estimates there by at most 0.000144 percent. Radius 12 was chosen after inspecting the sampled radii. These are exploratory accuracy results. The quantity reconstructed is a finite-radius enclosed mass. Near the core it misses the outer matter. At large radius the outward solve can amplify small deviations from the decaying branch. At radius 16 the largest error on the finest source mesh rose to about 0.040 percent.

For deterministic sensitivity tests perturb a single central measurement by ±0.1 percent while keeping other inputs fixed. The largest error at radius 12 was 0.122 percent for the peak and 19.35 percent for the frequency. The perturbed values need not correspond to any globally regular equilibrium. This tests the conditioning of direct outward integration. It places no bound on a method that also enforces a decaying exterior or uses more measurements.

Run python3 run.py. All calculations use dimensionless units. Two complete runs reproduced results.json byte-for-byte.
