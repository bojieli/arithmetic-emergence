# Do one lapse and fixed spatial rods predict both orbits and lensing?

**No, if the aim is the general-relativistic weak-field relation between slow motion and light.** The lapse alone gives the leading Newtonian orbital acceleration and the expected leading stationary clock shift. Once those calibrate the source strength, fixed rods give half of both the weak bending and the first-order excess light time of the spatially curved control. This is a test of a specific static metric coupling.

## Source and normalized potentials

Use units with light speed and Gaussian length scale one. The spherical energy density $\rho(r)=(3+r^2)e^{-r^2}$ has total $M_0=(9/2)\pi^{3/2}$. Treat this as a prescribed unscreened Newtonian source at leading order. Define a dimensionless strength $\mu$ by the asymptotic potential $\mu/r$. Then

$$
U(r)=\frac{\mathrm{erf}(r)}r-\frac{2e^{-r^2}}{9\sqrt\pi},\qquad
F(r)=-r^2U'(r)=\mathrm{erf}(r)-\frac{2r}{\sqrt\pi}\left(1+\frac{2r^2}{9}\right)e^{-r^2}.
$$

Differentiating gives $F'=4\pi r^2\rho/M_0$, $F(0)=0$, $F(\infty)=1$, so F is the enclosed mass fraction. In a convention $-\Delta g=\kappa\rho$ one has $g=\mu U$ and $\mu=\kappa M_0/(4\pi)$. This exercise holds the source fixed, omitting deformation of the Gaussian, screened potentials and the gravitational contribution of pressure. It tests the geometric coupling separately from source dynamics.

Choose the static isotropic chart

$$
ds^2=-N^2dt^2+A^2(d r^2+r^2d\Omega^2),\qquad
N=e^{-\mu U},\qquad A=e^{\gamma\mu U}.
$$

The original fixed rods have $\gamma=0$. The control $\gamma=1$ has the general-relativistic leading spatial coefficient in the weak exterior. This exponential control is an ansatz, with no claim that it solves the Einstein equations. For a nonconstant profile it introduces intrinsic spatial curvature. Flat spatial coordinates in a different spacetime slicing with a shift term are outside this test. The comparison assumes zero shift and minimal metric coupling for both matter and light.

## Calibrating the mass with rotating clocks

A stationary clock records $d\tau/dt=N$. In the equatorial plane, the radial geodesic equation for a circular orbit gives $\Omega^2=NN'/[Ar(A+rA')]$. With $z=\mu F(r)/r$, the locally measured speed squared and clock rate are

$$
v^2=\left(\frac{Ar\Omega}{N}\right)^2=\frac{z}{1-\gamma z},\qquad
\frac{d\tau_{\rm orb}}{dt}=N\sqrt{1-v^2}.
$$

Thus $\Omega^2r^3/F=\mu+O(\mu^2)$ at fixed r and $1-d\tau_{\rm orb}/dt=\mu[U+F/(2r)]+O(\mu^2)$ for both laws. The code evaluates the circular-geodesic condition directly, without integrating many revolutions or testing nonlinear orbital stability. It uses the first expression as the orbital estimate $\widehat\mu$ and assumes known isotropic radius and source shape. The resulting relative accuracy is only first order. Independent astronomical metrology would also have to determine the geometry of the coordinates.

## Two optical measurements

In the equatorial plane the optical index is $n=A/N=e^{(1+\gamma)\mu U}$. At fixed endpoints $(-L,b)$ and $(L,b)$ with $L=24$, the unperturbed path is horizontal. To first order its bending magnitude and excess coordinate time over $2L$ are

$$
\alpha=(1+\gamma)\mu\int_{-L}^L\frac{b F(r)}{r^3}dx+O(\mu^2),\qquad
\Delta t=(1+\gamma)\mu\int_{-L}^L U(r)dx+O(\mu^2),\quad r=\sqrt{x^2+b^2}.
$$

Bending is the difference between the coordinate tangent angles at the endpoints in this isotropic chart. A radar experiment would need observer worldlines, reference frames and the lapse conversion at the measuring station. This synthetic one-way coordinate delay does not include those operations. The first integral on an infinite line equals $2[1-(1+2b^2/9)e^{-b^2}]/b$ by projecting the density along the ray and integrating over a transverse disk. At finite L the code subtracts the two exterior unit-mass tails, exact up to exponentially small Gaussian tails at L=24. Agreement with Simpson quadrature is better than $10^{-10}$.

The independent numerical calculation solves the nonlinear optical ray equation. With $\theta$ the tangent angle and $r^2=x^2+y^2$, Fermat's equation gives

$$
y'=\tan\theta,\qquad
\theta'=-(1+\gamma)\mu F(r)(y-x\tan\theta)/r^3,\qquad
(\Delta t)'=n/\cos\theta-1 .
$$

Shoot from the symmetry plane with $\theta(0)=0$, iterating the transverse intercept until $|y(L)-b|<10^{-12}$. Integrate by RK4 and double the half-path excess and angle magnitude. The delay integrand uses expm1 and a half-angle identity to avoid subtracting large nearly equal times. The largest relative change in either optical measurement from 512 to 1,024 half-path steps is below $3\times10^{-12}$ across 18 cases. This is a mesh check, not a bound on modeling error.

## Results and the calibration degeneracy

At $b=r=1.5$, $\mu=10^{-5}$, the two metrics give the following dimensionless values.

| Observable | Fixed rods | Spatial response |
|---|---:|---:|
| Stationary clock | 0.999993691464 | 0.999993691464 |
| Orbiting clock | 0.999991363102 | 0.999991363092 |
| Orbital angular speed | 0.0014386240 | 0.0014386183 |
| Bending, radians | 0.00001119915 | 0.00002239784 |
| Excess time | 0.00006875180 | 0.00013750244 |

Divide each ray observable by its first-order geometric integral and by the **orbital** estimate $\widehat\mu$, then subtract one. At $\mu=10^{-7}$ both recovered values of $\gamma$ agree with the input within $2\times10^{-5}$ for $b=0.5,1.5,4$. The sweep also includes $\mu=10^{-3},10^{-5}$. The errors at finite strength include the deliberate use of leading-order laws.

**Counterexample to optical identifiability.** At any strength consistent with this metric family, doubling $\mu$ with fixed rods gives exactly the same optical index as the $\gamma=1$ control. Both ray observables are then exactly identical, including higher-order bending. At baseline $\mu=10^{-5}$ the ratio of the doubled-source orbital frequency squared to the control value is 1.9999907 at r=1.5. Thus tuning the source to match both optical observations fails the timelike test. The two null observations constrain the same product at leading order.

For a long-range universal weak-field interpretation, compare [Will's review of the PPN light tests](https://link.springer.com/content/pdf/10.12942/lrr-2014-4.pdf#page=42) and the [Cassini radio-link measurement by Bertotti, Iess and Tortora](https://pubmed.ncbi.nlm.nih.gov/14508481/), which reported $\gamma-1=(2.1\pm2.3)\times10^{-5}$. That historical measurement constrains the exterior PPN coefficient. It is not a direct measurement of this Gaussian object, nor is the calculation a fit to Cassini data. A universal static zero-shift, fixed-rod model with these couplings would be incompatible with that constraint. Introducing the spatial factor repairs this one leading-order discrepancy by assumption.

Run `python3 run.py` with the standard library to regenerate `results.json`. All observations in the table are theoretical calculations.
