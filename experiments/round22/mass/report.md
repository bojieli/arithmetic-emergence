# If all energy gravitates, must light bend correctly?

No. Three scalar theories have exactly the same equality between distant mass and conserved energy for localized static equilibria. Their leading deflections for the same distant mass are zero, half and all of the general-relativistic prediction. Matching both of these tests still leaves an error in the next correction to bending. The counterexamples use a consistent common coupling to clocks, matter and rays within each theory.

## The imposed action

Keep the complex logarithmic rotor restricted to one internal harmonic j, with $\alpha=0.1$, $C=1+(\pi j/6)^2$ and $U(\phi)=|\phi|^2(C+\alpha-\alpha\log|\phi|^2)$. Use a scalar g with lapse $N=e^{-g}$ and spatial factor $A=e^{\gamma g}$ in an isotropic chart. Fix $g\to0$ at infinity. The assumed spacetime metric is $ds^2=-N^2dt^2+A^2d\mathbf x^2$. Take the action density
$$
\mathcal L=\frac12\left[\frac{A^3}{N}|\dot\phi|^2-NA|\nabla\phi|^2-NA^3 U(\phi)\right]
+\frac1{2\kappa}\left[\frac{A^3}{N}\dot g^2-e^{-ag}|\nabla g|^2\right].
$$
The parameter a controls the scalar gradient coefficient. For $a=1-\gamma$ that coefficient is exactly NA, as for a massless scalar using the same metric. In that case the characteristic coordinate speed for both fields is $N/A$. We also take test light to follow this metric. The other values of a are controls with mismatched gravitational propagation in a nonzero background. The action has no explicit time dependence and the Hamiltonian is conserved for isolated smooth solutions. The metric is an algebraic function of one scalar in specified coordinates. This ansatz does not derive general covariance, the Einstein equations or freedom from preferred-frame effects.

## Where stress enters the mass

Take $\phi=f(\mathbf x)e^{i\Omega t}$ with real f and static g. At fixed phase charge Q define
$$
I=\int (A^3/N)f^2\,d^3x,\qquad
\Omega=Q/I,\qquad T=\frac{Q^2}{2I},\quad
K=\tfrac12\int NA|\nabla f|^2,\quad
V=\tfrac12\int NA^3U(f).
$$
Write $E_g=\int e^{-ag}|\nabla g|^2/(2\kappa)$, $M=T+K+V$ and $H=M+E_g$. Remaining integrals use coordinate volume. Lowercase t, k and v below denote the local integrands of T, K and V, with $t=(A^3/N)\Omega^2 f^2/2$. At fixed Q, the negative variation of M with respect to g is
$$
\sigma=(1+3\gamma)t+(1-\gamma)k+(1-3\gamma)v.
$$
The first term includes the variation of the inverse I. Changing the spatial metric for rays while retaining the old fixed-length matter source would omit the stress term $\gamma(3t-k-3v)$.

Use $y=2(1-e^{-ag/2})/a$, with $y=g$ at zero a. Stationarity then gives
$$
-\Delta y=\kappa\frac{\sigma}{1-ay/2},\qquad
E_g=\frac1{2\kappa}\int|\nabla y|^2.
$$
Define $M_{\mathrm{active}}$ by $y\sim\kappa M_{\mathrm{active}}/(4\pi r)$, which also calibrates the leading acceleration of distant slow test bodies since $N=1-y+O(y^2)$. Integrating the equation and multiplying it separately by y gives
$$
M_{\mathrm{active}}=\int\sigma+aE_g.
$$
An independent identity follows by dilating f and g together by a common length factor at fixed Q. The four energies scale as $\lambda^{-3}T,\lambda K,\lambda^3V,\lambda E_g$. For a localized stationary solution the derivative vanishes,
$$
-3T+K+3V+E_g=0.
$$
Combining the identities gives the exact continuum relation
$$
\boxed{M_{\mathrm{active}}=M+(a+\gamma)E_g.}
$$
For nonzero field energy, equality with H selects exactly $a=1-\gamma$ in this family, the same condition as matching the scalar propagation speed to the matter speed. This is a statement about integrated mass for equilibrium sources. It does not imply that every local contribution enters the Poisson equation with unit weight. At $\gamma=1$, for example, the integrated matter stress supplies the entire additional term. Nothing here establishes the inertia of a moving gravitating object.

## Three exterior tests

For a localized spherical source at radii where the tail is negligible, use the vacuum continuation $y=\kappa M_{\mathrm{active}}/(4\pi r)$. Compare rays at fixed $m=\kappa M_{\mathrm{active}}/(4\pi b)$ with b the asymptotic impact parameter. This fixes the strength seen by slow orbits rather than the bare matter charge. For the actual numerical profiles one can choose $b=\kappa M_{\mathrm{active}}/(4\pi m)$ separately for each object. The ray calculation tests vacuum exteriors, not finite penetration of a Gaussian tail.

The optical index is $n=A/N$. Thus
$$
\log n=(1+\gamma)(y+ay^2/4+O(y^3)).
$$
Using $R=rn$, a ray with closest approach $R=b$ has bending angle plus π equal to twice the integral of $(d\log r/d\log R)/\sqrt{1-x^2}$ for $x=b/R$ from zero to one. Expansion gives
$$
\delta=2(1+\gamma)m+\pi[(1+\gamma)^2+(1+\gamma)a/4]m^2+O(m^3).
$$

* For $\gamma=-1,\ a=2$ the metric is conformal to flat space. The index is exactly one and bending vanishes.
* For $\gamma=0,\ a=1$ the spatial lengths stay fixed. The leading deflection is $2m$.
* For $\gamma=1,\ a=0$ the metric has exponential time and spatial factors. The leading deflection is $4m$ and the next coefficient is $4\pi$. The Schwarzschild coefficient derived in round 8 is $15\pi/4$, so the second coefficient is 6.67 percent too large.

At $m=10^{-5}$ the computed angles divided by $4m$ were zero to numerical precision, 0.500010 and 1.000031. All three models meet the equilibrium mass criterion. The last also passes the leading bending test. General relativity has been used only as a comparison.

## Numerical checks

Run python3 run.py. The radial fixed-charge solver from round 21 now varies all three matter coefficients. The charge is set by the unit-amplitude flat Gaussian for each harmonic. Tests use $j=0,3$, $\kappa=0.001$, radial extent 32 and 160 to 1280 shells. The matter and scalar equations are solved iteratively with endpoint-averaged gradient weights, a harmonic scalar exterior and approximately vanishing matter at the outer edge.

At j = 3 the ratios of distant mass to H for the three matched models are 0.99999924, 1.00000000 and 1.00000087 on the finest grid. The controls $(\gamma,a)=(0,0)$ and $(1,1)$ give 0.992905 and 1.007779. The discrete integrated source identity, retaining the measured virial residual, holds within $3.5\times10^{-11}$ in absolute units. The absolute virial residual dropped by factors between 3.9 and 4.1 under each mesh halving. For the finest matched cases the derivative of H with respect to Q from perturbed equilibria agrees with the clock frequency to relative error below $7\times10^{-11}$.

The independent ray quadrature integrates the optical orbit in ordinary isotropic radius with a square-root endpoint substitution. Doubling Simpson intervals from 2048 to 4096 changed the angles by less than $10^{-12}$ radians. The static results and vacuum rays reproduced byte-for-byte in a second run. Dynamic stability and radiation have not been tested.
