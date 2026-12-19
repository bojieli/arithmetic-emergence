# Does binding energy affect the distant gravitational field of a clock?

Yes, under the Einstein equations. For the heavier clock at the strongest coupling in this test, the integrated local matter energy is 672.291. The distant mass is 667.357. The difference is a binding term of 4.934 in this spatial decomposition. Even the sign of the matter-energy change relative to flat space would be misleading. The matter integral increased slightly, while the mass inferred at infinity decreased.

We impose four-dimensional general relativity and minimal coupling of the logarithmic field, keeping the internal label fixed. The calculation tests the nonlinear continuation of an assumed tensor theory. It does not derive gravity, the metric or universal coupling from the arithmetic. The solutions are spherically symmetric and stationary in stress. No dynamical stability claim follows.

## Constraint and equilibrium

Use $c=1$, $\kappa=4\pi G$ and the isotropic metric
$$
ds^2=-(\chi/\psi)^2dt^2+\psi^4 d\mathbf x^2,\qquad
N=\chi/\psi,\qquad \chi,\psi\to1 .
$$
The spatial extrinsic curvature is zero. Use the round 24 clock $\phi=f(r)e^{i\Omega t}$ with potential $U=f^2(C+\alpha-\alpha\log f^2)$, $C=1+(\pi j/6)^2$, $\alpha=0.1$, j equal to 0 or 3. Its physical kinetic, gradient and potential densities are $t=\Omega^2 f^2/(2N^2)$, $k=f'^2/(2\psi^4)$ and $v=U/2$. Thus $\rho=t+k+v$, summed principal pressure $P=3t-k-3v$, and radial pressure $p_r=t+k-v$. Real f implies zero momentum density, satisfying the momentum constraint despite the rotating internal phase.

The Hamiltonian constraint and static lapse equation, using the [3+1 Einstein equations](https://arxiv.org/abs/gr-qc/0703035), reduce to
$$
\Delta\psi=-\frac{\kappa}{2}\psi^5\rho,\qquad
\Delta\chi=\frac{\kappa}{2}\chi\psi^4(\rho+2P).
$$
Here the Laplacian is Euclidean. We also solve the field equation and conserve its global phase charge,
$$
-\nabla\cdot(\chi\psi\nabla f)+\chi\psi^5(C-\alpha\log f^2)f
=\Omega^2\psi^7 f/\chi,\qquad Q=\Omega\int(\psi^7/\chi) f^2\,d^3x .
$$
The charge equals that of the corresponding flat unit-amplitude Gaussian with $\omega^2=C+3\alpha$, $Q=\omega(\pi/\alpha)^{3/2}$. A separate radial Einstein check below is essential because solving two scalar combinations need not satisfy all components.

## Three ways to count the energy

Reading $\psi=1+GM_{\mathrm{ADM}}/(2r)+o(1/r)$ at infinity or integrating its source gives
$$
M_{\mathrm{ADM}}=\int\psi^5\rho\,d^3x
=E_{\mathrm{proper}}-\frac{2}{\kappa}\int|\nabla\psi|^2\,d^3x,
\qquad E_{\mathrm{proper}}=\int\psi^6\rho\,d^3x.
$$
Multiply the constraint by $\psi-1$ and integrate by parts to obtain the second identity. The negative term here is specific to the conformal decomposition. It is not a generally covariant local gravitational energy density.

A second distant measurement uses $N=1-GM_{\mathrm{lapse}}/r+o(1/r)$. Integrating the two equations gives $M_{\mathrm{lapse}}=\frac12\int[\psi^5\rho+\chi\psi^4(\rho+2P)]d^3x$. Equivalently the static lapse flux gives the Komar mass $\int\chi\psi^5(\rho+P)d^3x$. This equality follows by integrating $\psi\Delta\chi-\chi\Delta\psi$. Agreement with the independently inferred ADM mass tests equilibrium. We also vary Q to check $dM_{\mathrm{ADM}}/dQ=\Omega$ along the stationary branch.

## A control and a link to the linear tensor calculation

Instead of equilibrating matter, retain the flat f and the flat canonical momentum density $\psi^6\partial_n\phi=i\omega f$ on the initial slice. This keeps the same charge and vanishing spatial momentum. Solve the Hamiltonian constraint alone. The code uses $\chi=\psi^7$ to evaluate this source, a convenient lapse choice for the initial slice with no claim of staticity. In this control the initial kinetic density scales as $\psi^{-12}$, gradient density as $\psi^{-4}$ and potential as unity.

For initial variations at fixed f and canonical momentum the derivative of $\psi^5\rho$ at $\psi=1$ is $-7t+k+5v=-(\rho+2P)$. Write $\mathcal G=(-\Delta)^{-1}$. To first order the conformal factor is $1+\kappa\mathcal G\rho_0/2$. Consequently
$$
M_{\mathrm{ADM}}=M_0-\frac{\kappa}{2}\int(\rho_0+2P_0)\mathcal G\rho_0\,d^3x+O(\kappa^2).
$$
The equilibrium family has the same first correction because the free matter energy is stationary against first variations at fixed total charge. This is the spherical static spin-2 exchange of round 24. The two equal transverse Fourier stresses cancel the pure pressure-squared term in its trace subtraction. With $A=\omega^2+\alpha/2$, the positive coefficient of the binding shift is
$$
B=\frac{(\pi/\alpha)^3\sqrt{\pi\alpha/2}}{4\pi^2}
\left[A^2+A\alpha/2-9\alpha^2/16\right].
$$
In particular the distant spatial coefficient $GM_{\mathrm{ADM}}/2$ first includes the binding correction at order $G^2$. Holding the field source equal to its flat value would miss that term. The nonlinear matter readjustment then separates the initial-data control from equilibrium at the next order in the mass.

## Numerical results

At $\kappa=0.001$, the extrapolated j = 0 flat mass is 237.71609. The initial-data control gives 237.15525 and the stationary ADM mass is 237.12537. Its proper matter integral is 237.67919. The j = 3 values in the same order are 672.19086, 668.19920, 667.35715 and 672.29091. Thus the net j = 3 reduction from the flat mass is 4.83372, distinct from the binding contribution 4.93376 relative to the changed local matter integral.

For the two modes the analytic B values are 586.56636 and 4593.79202. Extrapolating the stationary mass difference divided by coupling to zero spacing and then zero coupling gives 586.56635 and 4593.78951. The initial-data control gives 586.56629 and 4593.78767. This comparison uses the same free clock and no fit of gravitational strength to either label.

## Numerical checks and scope

Run python3 run.py. A finite-volume radial Green solver uses an exterior harmonic tail, and Newton updates solve the fixed-charge matter equation with a discrete gradient energy split between adjacent shells. The domain has radius 32 with 320, 640 and 1280 shells. The couplings are 0.00001, 0.00002, 0.0001 and 0.001. The binding identity includes the exterior contribution to the gradient integral. All 24 configurations agree to absolute error below $2\times10^{-12}$ on this discrete identity. This checks summation by parts.

To check the remaining radial Einstein equation use areal radius $s=r\psi^2$, $Z=1+2r\psi'/\psi$, and $Gm=s(1-Z^2)/2$. Compare $d\log N/ds$ against $(Gm+\kappa s^3p_r)/(s^2Z^2)$ at shell interfaces. At j = 3 and coupling 0.001 the largest discrepancy fell from $1.94\times10^{-7}$ to $1.21\times10^{-8}$ over two mesh halvings. The ADM and Komar difference fell from 0.00927 to 0.000579. Extrapolating each mass with $(4M_{\mathrm{fine}}-M_{\mathrm{middle}})/3$ gives agreement within $10^{-6}$ for all eight mode and coupling pairs.

For B we use this mesh extrapolation on the difference quotient, followed by twice its value at the smallest coupling minus its value at twice that coupling. These are convergence estimates without rigorous truncation bounds. At the largest coupling and finest grid, centered relative charge variations of ±0.0001 recover both rotation frequencies from ADM mass derivatives with relative error below $7\times10^{-11}$. The discrete equations share a variational structure, so this tests consistency rather than empirical accuracy. A second run reproduced results.json byte-for-byte.
