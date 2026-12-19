# Do clocks, orbits and light measure the same mass?

For each source configuration, we calibrated the mass with one exterior orbit and used it to predict stationary clock rates and light bending. At four other sufficiently large radii the inferred masses agree within three parts per million on our finest grid. Deep inside the source the same exterior formulas give very different apparent masses. This contrast is a finite-size effect in a common geometry.

Here “clock” as a probe means an ideal stationary test clock. The source itself is a self-gravitating rotating field with a separate internal frequency. The experiment assumes the static Einstein equations and the geodesic motion of all probes. It tests their consistency for a resolved object. No probe measurements come from astronomical data and no field equation is inferred from arithmetic.

## Source and calibration

Recompute the round 28 logarithmic equilibria with internal label j = 0 or 3 and $\kappa=4\pi G=10^{-5}$ or $10^{-3}$. The source field is $f(r)e^{i\omega t}$, with $\alpha=0.1$, $C=1+(\pi j/6)^2$ and matter potential $f^2(C+\alpha-\alpha\log f^2)/2$. The charge is fixed at the value of the flat Gaussian with unit central amplitude. Simultaneously solve for f and the metric
$$
ds^2=-N^2dt^2+\psi^4(dr^2+r^2d\Omega^2),\qquad N=\chi/\psi .
$$
The solver uses $\Delta\psi=-2\pi G\psi^5\rho$ and $\Delta\chi=2\pi G\chi\psi^4(\rho+2P)$, where $\rho$ and P are the proper energy density and sum of principal pressures. Both potentials tend to one at infinity. Outside the numerical domain we continue each harmonic tail independently using its own boundary value, without forcing the two asymptotic coefficients to agree. All circular probe radii and ray turning points lie inside the numerical domain.

Use areal radius $s=r\psi^2$ for the redshift and orbit tests. The static clock advances by N per unit asymptotic time. A line emitted by a stationary source and received at infinity has $z=1/N-1$. For a circular geodesic, radial force balance gives the locally measured speed squared $v^2=s\,d\log N/ds$ and angular frequency $\Omega=Nv/s$ relative to asymptotic time. Only the circular-orbit condition is tested. We did not evolve a perturbed orbit to measure stability.

The single calibration per equilibrium is $M_{\mathrm{cal}}=s^3\Omega^2/G$ at s = 16. In a Schwarzschild vacuum the same mass should yield
$$
N^2=1-2GM_{\mathrm{cal}}/s,\qquad
\Omega^2=GM_{\mathrm{cal}}/s^3 .
$$
We invert these relations at the other sampled radii to define $M_z=s(1-N^2)/(2G)$ and $M_{\mathrm{orb}}=s^3\Omega^2/G$. A separate local measure of enclosed mass is $M_{\mathrm{enc}}=s[1-(1+2r\psi'/\psi)^2]/(2G)$. In matter the radial Einstein equation includes radial pressure as well as this enclosed mass. The lapse also depends on the material outside the measurement sphere.

## Deflection through the resolved source

The ray has asymptotic impact parameter b. Its optical index $n=\psi^2/N=\psi^3/\chi$ follows from the metric null condition. Angular momentum gives the turning radius $r_0n(r_0)=b$ and the angle
$$
\delta=2\int_{r_0}^{\infty}\frac{b\,dr}{r\sqrt{r^2n(r)^2-b^2}}-\pi .
$$
This integrates the bent null geodesic through the computed fields. We assume the clock is transparent and has no direct interaction with the ray. With $r=r_0/\cos t$, the transformed integrand is
$$
\left[1+\frac{n(r)^2/n(r_0)^2-1}{\sin^2t}\right]^{-1/2}.
$$
Its endpoint limit at zero is $[1+r_0n'(r_0)/n(r_0)]^{-1/2}$. The code subtracts one inside the integrand before quadrature to avoid cancellation. The sampled metrics stay on the weak outer turning branch.

The comparison uses the Schwarzschild index $(1+GM/(2r))^3/(1-GM/(2r))$ with $M=M_{\mathrm{cal}}$. We also invert its exact angle to find $M_{\mathrm{ray}}$ at each b. The simpler estimate $b\delta/(4G)$ retains only the leading weak-field term. Equal numerical values of s and b refer to different measurements. A ray at impact parameter b passes through a range of radii.

## Where the probes agree

The held-out exterior values are 12, 20, 24 and 28. Across all four equilibria the largest fractional mass error against the calibration on the finest grid is $2.96\times10^{-6}$ or less. These are deterministic tests of separate observables of the same solution. The tail is exponentially small at those distances but has no exact cutoff in the continuum.

For j = 3 at coupling 0.001 the calibrated mass is 667.35636 and the integrated ADM mass is 667.35686. At radius 12 the redshift is 0.00445515 and the circular speed is 0.0668211 in units of light speed. The masses inferred from the redshift and the orbit are 667.35720 and 667.35538. The ray with b = 12 bends by 0.01793668 radians, implying 667.35657. Using the leading bending approximation instead gives 676.19703, a 1.32 percent overestimate.

## Where the exterior approximation fails

For the same clock at s = 2, the redshift is 0.0186612 and the orbital speed is 0.0744653. The enclosed mass is 126.686. Inverting the exterior expressions gives 134.304 from the orbit and 456.199 from redshift. The ray with b = 2 bends by 0.0418875 radians, compared with 0.115414 for a compact vacuum exterior sourced by the same total mass. The apparent lens mass is 255.258. Each probe gives different weight to the interior profile. There is no need to introduce three distinct couplings to account for this discrepancy.

An independent first-order check uses the round 24 flat-source prediction $\delta=4GM_0(1-e^{-\alpha b^2})/b$ with $M_0=(C+3.5\alpha)(\pi/\alpha)^{3/2}$. The largest fractional discrepancy relative to that formula over the eleven sampled impact parameters for j = 3 is 0.198 percent at coupling 0.00001 and 21.86 percent at 0.001. Both source readjustment and nonlinear ray propagation enter this comparison.

## Verification

Run python3 run.py. The radial domain extends to 32, with 320, 640 and 1280 shells. Cubic interpolation uses centered slopes. The ray calculation uses 512 and 1024 Simpson intervals on the finest grid, with relative changes below $3\times10^{-8}$. Increasing shells from 640 to 1280 changes angles by less than 0.020 percent across all radii, including core rays. The three-part-per-million exterior agreement describes consistency within the finest numerical solutions. It is not a bound on physical accuracy or the inner profile. Repeated runs reproduced results.json byte-for-byte.
