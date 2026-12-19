# Can the logarithmic Q-ball support a static clock field?

**Numerical answer.** A self-consistent rotating solution exists to high accuracy on the tested radial grids. Its matter profile adjusts to the rate field. At coupling 0.1 the far-field coefficient is 0.17463, compared with 0.19940 if the flat density is prescribed. The source of that tail excludes part of the conserved energy. The model therefore does not yield exact universality of gravitational charge.

## Hamiltonian and exact diagnostics

View the complex field as two real components, with canonical momentum p. Write $N=e^{-g}$, $V(f)=(2-\log f^2)f^2/2$ with $V(0)=0$, and take the Hamiltonian

$$
H=\int \left[N \frac{|p|^2+|\nabla φ|^2}{2}+N V(|φ|)+
\frac{κ Π^2+|\nabla g|^2/κ}{2}\right]d^3x .
$$

The scalar momentum is $Π=g_t/κ$. The Hamiltonian is time independent, so its canonical equations conserve total energy by pairwise cancellation. Global phase symmetry conserves $Q=\int\mathrm{Im}(\bar φ p)d^3x$. These are identities for smooth decaying solutions or the finite Hamiltonian below. A stationary solve alone is no test of time integrator drift.

Take $φ=f(r)e^{iωt}$ and $p=iωφ/N$. The original $p=2iφ$ holds in the flat limit. Fix the flat charge $Q=2π^{3/2}$ throughout. Eliminating p at fixed charge replaces its integrated kinetic term by $Q^2/(2I)$ where $I=\int f^2/N$ and $ω=Q/I$. The profile equations are

$$
-\nabla\cdot(N\nabla f)+N(1-\log f^2)f-ω^2 f/N=0,
\qquad -Δg=κρ,
$$

$$
ρ=N[(ω^2 f^2/N^2+|\nabla f|^2)/2+V(f)] .
$$

Regularity at zero and decay at infinity are imposed. At zero coupling $f=e^{-r^2/2}$ gives $ω=2$, $ρ=(3+r^2)e^{-r^2}$ and $H_0=4.5π^{3/2}$. For positive κ radial integration gives

$$
-g'(r)=\frac{κ}{4πr^2}\int_{|x|<r} ρ\,d^3x,
\qquad g(r)\sim C/r, \qquad C=κ M/(4π),\quad M=\int ρ.
$$

The corresponding signed weak-field acceleration under the assumed static lapse metric scales as $g'$, directed inward. This scaling uses an explicitly three-dimensional massless Poisson field. Multiplying the scalar equation by g and integrating gives $E_g=\int gρ/2$ for the scalar gradient energy. In particular $H=M+E_g$. On a differentiable fixed-charge branch the profile derivatives cancel by stationarity, leaving $dH/dκ=-E_g/κ$. Thus

$$
M=H+κ\,dH/dκ.
$$

This identity tests whether conserved energy and active source coincide without introducing a separate test-particle mass. It does not determine inertial mass from a moving solution.

## Solver and controls

Shell centers are $(i+1/2)h$, volume weights per unit solid angle $b_i=h(r_i^2+h^2/12)$, and gradient coefficients $a_i=(i+1)^2h$. Each matter gradient term uses the mean endpoint rate. At the outer edge use zero ghost matter and the last site rate. The exterior scalar is eliminated by appending its exact harmonic tail energy $4πr_{last}g_{last}^2/(2κ)$. An alternating solve uses tridiagonal Newton steps plus the rank-one fixed-charge correction for f, then integrates the scalar flux from shell sources inward from the matched exterior. Initial data are the flat profile. Tiny positive trial values are floored at $10^{-80}$ to evaluate logarithms.

The frozen control computes g once from the flat-grid source. It keeps the flat amplitude and adjusts frequency to preserve Q. At κ=0.1 its first lapse sample is 0.81872 but its maximum matter-equation residual divided by shell weight is 0.33963 and the next scalar update would change g by 0.02679. The coupled solution instead gives residuals below $10^{-11}$ and $10^{-13}$ respectively.

|κ|ω|First N|H|M/H|Tail C|
|---:|---:|---:|---:|---:|---:|
|0|1.99996|1|25.05713|1|0|
|0.001|1.99715|0.99800|25.03924|0.99929|0.001991|
|0.01|1.97224|0.98030|24.87984|0.99294|0.019659|
|0.025|1.93221|0.95183|24.62032|0.98269|0.048133|
|0.05|1.86937|0.90714|24.20411|0.96642|0.093071|
|0.1|1.75652|0.82698|23.42769|0.93668|0.174626|

At radius 8 the κ=0.1 frequencies at h=0.08, 0.04 and 0.02 are 1.755752, 1.756367 and 1.756520. Increasing the radius to 10 at h=0.02 changes the last frequency by less than $10^{-8}$. The table uses the radius-10 grid. At κ=0.1 its first sampled f is 1.15116 and $E_g=1.48350$. The fixed-charge derivative identity agrees within $1.3\times10^{-7}$ in derivative units across the nonzero tabulated cases, using centered relative coupling offsets of 0.001. All converged sampled densities were positive.

**Stability diagnostic.** For real radial perturbations of f and g the reduced Hessian has a banded part plus $ω^2(\nabla I)(\nabla I)^T/I$ in consistent shell units. A bordered symmetric elimination counts negative pivots and bisection estimates the smallest generalized eigenvalue in the shell-volume norm. All tested positive-coupling grids have zero detected negative directions. At κ=0.1 the smallest eigenvalue falls from 0.4005 at radius 8 to 0.2544 at radius 10. Three directional energy second differences check the Hessian to relative error below $10^{-9}$ over the tested grids. These are finite-box numerical diagnostics. The massless scalar has long-wavelength soft modes. No infinite-domain spectral gap, nonradial stability, global energy minimum or uniqueness is established. In particular the bare logarithmic potential is unbounded below at large amplitude.

Run `python3 run.py` for results.json. The solver uses only the standard library. Its callable `solve(10,500,0.1,arrays=True)` also returns the profiles for an independent dynamical check.
