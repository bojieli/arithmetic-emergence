# Do two self-gravitating clocks fall together?

In the scalar model that matched leading weak light bending, the two clocks are predicted to accelerate at 98.06 percent and 94.15 percent of the test-body rate in the same weak gradient. Their passive charges agree with their active masses. The difference comes from their inertia. We calculate the low-velocity coefficient of a translating stationary profile. We have not evolved two bodies in orbit.

## Model and meaning of mass

Retain the matched family of round 22. Define $N=e^{-g}, A=e^{\gamma g}, B=A^3/N, G=NA$ and use
$$
2\mathcal L=B|\dot\phi|^2-G|\nabla\phi|^2-NA^3U(\phi)
+\frac{B\dot g^2-G|\nabla g|^2}{\kappa}.
$$
Here $U=|\phi|^2[C+\alpha-\alpha\log|\phi|^2]$, $C=1+(\pi j/6)^2$, $\alpha=0.1$. The rest field is $\phi=f(r)e^{i\omega t}$ and the charge Q is chosen to match the unit-amplitude Gaussian in flat space. Integrals use coordinate volume and unit internal length. For nonconformal members the scalar gravitational ansatz picks a preferred frame. Lorentz invariance of the complete action cannot be assumed.

Write $T=\omega^2\int Bf^2/2$, $K=\int G|\nabla f|^2/2$, $V=\int NA^3U/2$, $E_g=\int G|\nabla g|^2/(2\kappa)$. At fixed charge the rest energy is $H=T+K+V+E_g$. The dilation identity $-3T+K+3V+E_g=0$ gives $H=2T+2(K+E_g)/3$. At $g_\infty=0$ the static field equations also give $M_{\mathrm{active}}=H$ for equilibrium solutions in this matched family, as shown in round 22.

## Passive response

First change the constant asymptotic value $g_\infty$ while re-solving both profiles at fixed Q. Stationarity removes the interior variation of H. The boundary term at the reference value is
$$
\frac{dH}{dg_\infty}=\lim_{R\to\infty}\frac{4\pi R^2G}{\kappa}\partial_Rg
=-M_{\mathrm{active}}.
$$
This is the passive monopole coefficient $M_{\mathrm{passive}}=-dH/dg_\infty$. Equivalently the logarithmic sensitivity of the locally measured rest energy $H/N_\infty$ to the constant background is $1-M_{\mathrm{passive}}/H=0$ at the reference point. It vanishes even in the presence of binding.

For a weak gradient use the canonical exterior variable $dy/dg=\sqrt{G}$ with $y(0)=0$. It obeys the vacuum Laplace equation. On a sphere well outside the core and well inside the external variation scale, take $y=\kappa M_{\mathrm{active}}/(4\pi r)+\mathbf b\cdot\mathbf x$ to lowest order. Integrate the scalar stress traction
$$
\mathbf F=\kappa^{-1}\int\left[\tfrac12|\nabla y|^2\hat n-(\partial_n y)\nabla y\right]dS.
$$
The cross term is exactly $M_{\mathrm{active}}\mathbf b$ after integration. This identifies the force independently of the adiabatic energy interpretation at monopole order. The numerical control integrates the prescribed exterior stress for opposite gradients. It checks the cross term only. Tidal effects, motion of the source of the external gradient and radiation are neglected.

## Inertia from the action

Consider translation along x at small speed v. In comoving coordinates $\mathbf z=\mathbf x-vt\hat x$ take the scalar as $g(\mathbf z)$ and the complex field as $f(\mathbf z)\exp[i\Omega t+iv\theta(\mathbf z)]$. We assume a smooth, nonradiating, slowly translating branch connected to the static clock. Center the profiles to remove the translation zero mode. Under simultaneous velocity reversal, time reversal and conjugation the amplitude, the scalar and the overall frequency are even in v. Corrections of order $v^2$ to them drop out of the second-order action by stationarity at fixed Q. The first-order phase gradient must still be determined.

Expand the spatially integrated Lagrangian minus $\Omega Q$ at fixed Q. Its constant term is $-H$, and the coefficient of $v^2/2$ is
$$
M_{\mathrm{in}}=\int B(f_x^2+g_x^2/\kappa)
-\int f^2(G|\nabla\theta|^2+2\omega B\theta_x).
$$
The phase equation is $\nabla\cdot(G f^2\nabla\theta)=-\omega\partial_x(B f^2)$. By integration by parts its contribution to inertia is $\int G f^2|\nabla\theta|^2$. Taking a rigidly translated amplitude with zero phase gradient would miss most of the inertia.

Write $\theta=-\omega x+\chi$. Completing the square, using the phase equation and radial symmetry, gives
$$
M_{\mathrm{in}}-H=
\int(B-G)\left[\omega^2 f^2+\frac{|\nabla f|^2+|\nabla g|^2/\kappa}{3}\right]
+\int G f^2|\nabla\chi|^2 .
$$
This supplies a sign test. When $g>0$ and $\gamma>-1$, $B/G=e^{2(1+\gamma)g}>1$, so the inertia exceeds the rest energy. At $\gamma=-1$ both coefficients coincide and the regular phase correction vanishes modulo a constant. The conformal model then gives equal masses, but light has constant optical index and zero bending. This argument is limited to the selected scalar action and the slow-translation branch.

## Results

For $\gamma=1,\ \kappa=0.001$ the two finest solutions for j = 0 and 3 have H equal to 237.123 and 667.352. Their energies are about 0.250 and 0.720 percent below their flat values. The corresponding inertias are 241.825 and 708.841. The phase corrections alone contribute 0.092 and 2.465. The weak-gradient acceleration in the asymptotically normalized coordinates is $M_{\mathrm{passive}}\mathbf b/M_{\mathrm{in}}$. Ratios extrapolated from the two finest meshes are 0.98056 and 0.94148. At $\kappa=0.0001$ these move toward unity at 0.99807 and 0.99454. At $\gamma=0,\ \kappa=0.001$ the predicted ratios are 0.99065 and 0.97139. The conformal control gives one analytically. These are binding-dependent gravitational effects in an assumed theory, with no calibration against actual astronomical systems.

## Numerical controls

Run python3 run.py. The radial solver of round 22 uses 320, 640 and 1280 shells out to radius 32 with harmonic exterior in y. Re-solving at $g_\infty=\pm10^{-5}$ on the finest grid gives passive mass within $9\times10^{-11}$ relatively of the active flux mass. Exterior stress quadrature agrees within $10^{-12}$ relatively. The discrete virial residual limits comparison to total H.

For $\chi=z(r)\cos\vartheta$ use continuous radial linear interpolation and a tridiagonal weak solve. The angular integral reduces the quadratic form to $4\pi/3$ times the integral of $G f^2(r^2 z'^2+2z^2)$. The linear source against test function w is the same geometric factor times $-\omega\int(B-G)f^2(r^2 w'+2rw)\,dr$. Impose regularity at zero and natural decay of the weighted flux at the outer edge. Include the scalar inertia outside the box by integrating the harmonic tail against B/G. The direct phase-gradient result and the positive decomposition agree to within $10^{-5}$ relatively on the finest grid. The two finest acceleration estimates differ by less than 0.00003. The quoted extrapolations assume second-order error, and their last digits are approximate. All 36 grid solutions and their controls reproduced byte-for-byte.
