# Can a single scalar reproduce an entire Schwarzschild exterior?

Yes. A single scalar can encode the full static spherical vacuum metric if we choose its coupling to matter appropriately. All exterior clock, orbit and light tests then agree after a mass calibration. This agreement leaves open how that mass relates to the source energy and what a passing gravitational wave does to a detector. Our model gives counterexamples on both questions.

## The assumed theory

Introduce a new scalar y on a preferred coordinate background. The solitary clock and its internal phase do not generate this extra degree of freedom by themselves. Choose one physical metric for matter and light,
$$
ds^2=-N(y)^2dt^2+A(y)^2d\mathbf x^2,\qquad
N=\frac{1-y/2}{1+y/2},\qquad A=(1+y/2)^2,
$$
on the branch $0\le y<2$. For a complex scalar clock and a gravitational scalar choose
$$
2\mathcal L=\frac{A^3}{N}|\dot\phi|^2-NA|\nabla\phi|^2-NA^3U(\phi)
+\frac{(A/N)^2\dot y^2-|\nabla y|^2}{\kappa}.
$$
This choice gives positive scalar kinetic and gradient coefficients and the same high-frequency coordinate speed $N/A$ for both fields. In static vacuum $\Delta y=0$. For a spherical monopole vanishing at infinity, $y=GM_{\mathrm{active}}/r$ with $G=\kappa/(4\pi)$. Substituting directly gives the Schwarzschild metric in isotropic coordinates. This is a deliberate choice of functions. The model has a scalar gravitational degree of freedom and no independent spatial tensor modes.

## What exterior measurements force

Assume static spherical symmetry, known areal radius s, asymptotic normalization, and access to the outer monotonic branch of the optical radius. Circular orbital frequencies determine $dN^2/ds=2s\Omega^2$. Matching $\Omega^2=GM/s^3$ with $N(\infty)=1$ fixes $N^2=1-2GM/s$. Stationary redshifts give the same information. The spatial factor requires additional data.

Let $n=A/N$ and $R=rn=s/N$. The bending angle of a ray of impact parameter b from infinity back to infinity obeys
$$
\delta(b)=2b\int_b^\infty\frac{d\log(r/R)}{dR}\frac{dR}{\sqrt{R^2-b^2}}.
$$
This follows from the radial null integral after subtracting the straight-ray angle. Applying the inverse transform gives
$$
\log n(R)=\frac{1}{\pi}\int_R^\infty \frac{\delta(b)}{\sqrt{b^2-R^2}}\,db.
$$
To verify the inversion, interchange the two integrals. The inner integral of $b/[\sqrt{b^2-R^2}\sqrt{u^2-b^2}]$ from R to u equals $\pi/2$. Asymptotic normalization fixes the remaining constant. Thus knowing all such deflections gives $r=R/n$ and, together with N, determines A on the overlapping exterior interval. For a canonical harmonic scalar with fixed $1/r$ normalization, matching both complete data sets forces the chosen Schwarzschild functions there. Other scalar parameterizations can encode the same geometry. Finite data, inaccessible inner regions, or missing radius calibration weaken that statement. Even complete static data do not determine the gravitational action.

## An independent ray calculation

For $m=GM_{\mathrm{active}}/b$ the scalar solver uses the isotropic index $(1+y/2)^3/(1-y/2)$ and solves for the turning point before radial quadrature. A separate Schwarzschild solver in areal radius uses $u=b/s$ and integrates
$$
\delta+\pi=2\int_0^{u_0}\frac{du}{\sqrt{1-u^2+2mu^3}},
$$
with $u_0$ the first positive root. Both use a quadratic endpoint substitution, midpoint quadrature with 512 and 1024 intervals and second-order extrapolation. For m equal to 0.005, 0.02, 0.05, 0.1 and 0.15, the angles differ by less than $7\times10^{-12}$ radians. At 0.15 the common angle is 1.266054 radians. The earlier exponential index $e^{2y}$ gives 1.385335 radians. Circular-orbit frequencies and redshifts match the analytic expressions at five exterior radii. These vacuum examples presume rays outside a sufficiently compact source. The extended clocks below have tails and the strongest example is not a ray through those clocks.

## A nonlinear source test

Keep the round 28 clock potential $U=f^2(C+\alpha-\alpha\log f^2)$ with $\alpha=0.1$, $C=1+(\pi j/6)^2$, and $\phi=f(r)e^{i\omega t}$. Hold the phase charge $Q=\omega\int(A^3/N)f^2\,d^3x$ fixed at its flat Gaussian value. Let $t,k,v$ be the three matter energy densities per coordinate volume,
$$
t=\omega^2(A^3/N)f^2/2,\quad k=NA|\nabla f|^2/2,\quad v=NA^3U/2 .
$$
Write $\rho=t+k+v$, $P=3t-k-3v$ and $E_y=\int |\nabla y|^2/(2\kappa)$. The total energy is $H=\int\rho+E_y$. With $q=y/2$, varying the metric factors at fixed Q gives
$$
-\Delta y=\kappa\sigma,\quad
\sigma=-\frac{d\log N}{dy}\rho+\frac{d\log A}{dy}P
=\frac{\rho}{1-q^2}+\frac{P}{1+q}.
$$
The active mass is $\int\sigma$. A simultaneous dilation of f and y at fixed Q gives $\int P=E_y$. Consequently the exact continuum discrepancy is
$$
M_{\mathrm{active}}-H=\int\left[\frac{q^2\rho}{1-q^2}-\frac{qP}{1+q}\right]d^3x .
$$
The pressure no longer cancels with a constant weight. For small coupling $y=\kappa(-\Delta)^{-1}(\rho_0+P_0)+O(\kappa^2)$. The leading mismatch is $-\kappa\langle P_0,(-\Delta)^{-1}(\rho_0+P_0)\rangle/2$. For the flat Gaussian, divide the Fourier transforms by $(\pi/\alpha)^{3/2}\exp[-p^2/(4\alpha)]$. The remaining factors are $p^2/2$ for $P_0$ and $D+p^2/4$ for $\rho_0+P_0$ with $D=C+3.5\alpha$. Gaussian integration gives
$$
\frac{M_{\mathrm{active}}-H}{\kappa}
\longrightarrow
-\frac{(\pi/\alpha)^3\sqrt{\pi\alpha/2}}{4\pi^2}
\left(\frac{D\alpha}{2}+\frac{3\alpha^2}{8}\right).
$$
The sign is negative for both clocks. Thus in this canonical scalar family exact Schwarzschild geometry is incompatible with equality of energy and active mass already in the first correction to the mass. The associated correction to the distant potential enters at second order in coupling.

At $\kappa=0.001$ the extrapolated conserved energies for j = 0 and 3 are 237.12290 and 667.35340. The corresponding active masses are 237.09987 and 667.27235. These are fractional deficits of 97 and 121 parts per million. The passive mass, computed as the negative derivative of H with respect to asymptotic y at fixed charge, agrees with the active mass to relative precision $10^{-8}$ or better. This is a monopole comparison. Inertia is a separate question.

## A dynamical distinction

Linearizing in vacuum about zero field gives $y_{tt}=\Delta y$. Both $h_{00}$ and each diagonal spatial perturbation equal $2y$. Hence in the frame of the background
$$
R_{0i0j}=-\partial_i\partial_j y-\delta_{ij}\partial_t^2y .
$$
For $y=\epsilon\cos(t-z)$ the tidal pattern at the origin divided by $\epsilon$ is $(1,1,2)$ on the diagonal. Both transverse axes respond equally, and there is a longitudinal component. The transverse traceless part vanishes. Vacuum tensor waves in Einstein gravity admit two transverse traceless polarizations, with zero longitudinal component and opposite transverse stretches in principal axes. No combination of this scalar's single plane-wave polarization produces either of those tensor patterns. This test compares the linearized vacuum equations, not binary radiation generation.

## Numerical checks and limitations

Run python3 run.py. The fixed-charge finite-volume Poisson and radial Newton solve uses radius 32 and 320, 640 and 1280 shells at four couplings for each clock. The discrete virial residual $E_y-\int P$ can mask the sign of a tiny raw mass difference. The stored corrected gap uses the integral formula above. It equals the raw difference plus the signed virial residual within $10^{-9}$ in all cases. Extrapolating in squared spacing and then linearly to zero coupling from $5\times10^{-6}$ and $10^{-5}$ gives leading coefficients −22.17862 and −60.58100 versus −22.17863 and −60.58114 analytically. The quoted finite-coupling masses extrapolate the raw energies and fluxes separately. The plane-wave check uses second differences at four spacings. Output repeated byte-for-byte.

The static vacuum comparison is exact by construction. The scalar action, field-source relation and time evolution are additional choices. The mismatch does not establish an impossibility theorem for every scalar theory, additional fields, derivative interactions or other geometries.
