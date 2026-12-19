# Do the same microscopic updates yield an isotropic sound cone?

At density one, the long-wavelength speed is $\sqrt 2$. At wavelength 80 in unit edge lengths, the simulated phase speeds along the axis and the direction (2,2,1) were 1.41603 and 1.41624. At wavelength 2.5 they were 1.79390 and 2.38624. The same lattice predicts an approximately isotropic wave equation for slowly varying disturbances and direction-dependent dispersion at shorter scales.

## What was held fixed

Keep $i\dot\psi=-\Delta\psi+(|\psi|^2-1)\psi$ on the graph with period 12, unit spacing, and both orientations of X, Y and W. Take $\psi=e^{-i(\rho-1)t}(\sqrt{\rho}+u+iv)$ where u,v are small real perturbations. The uniform density $\rho$ is an initial condition. It remains constant for the unperturbed solution. In its rotating frame the tangent dynamics are
$$
\dot u=-\Delta v,\qquad \dot v=\Delta u-2\rho u .
$$
The density perturbation to leading order equals $2\sqrt{\rho}\,u$. Work in the invariant sector independent of the central residue z. Here Y changes z without affecting the signal. All p give the same observations in this sector.

For any negative-Laplacian eigenvalue K, $\omega^2=K(K+2\rho)$. In the neutral sector $K=4\sum_j\sin^2(k_j/2)$. Thus
$$
\omega^2=2\rho |k|^2+|k|^4-\frac{\rho}{6}\sum_j k_j^4+O(|k|^6).
$$
This yields the acoustic wave equation at leading order with speed $\sqrt{2\rho}$. It does not yield exact Lorentz invariance of the microscopic equation. Even the radial group speed can exceed this value. At density one and wavelength 2.5 it is 3.191 in the oblique direction from differentiating the dispersion law. Phase, group and earliest detectable signal speeds are distinct observables.

## Clock and energy check

With the Hamiltonian convention $H=\sum_{\mathrm{edges}}|\psi_i-\psi_j|^2+\frac12\sum_i(|\psi_i|^2-1)^2$, counting each edge once, two homogeneous solutions at densities 0.5 and 1.5 have energy per vertex 0.125. Both rotate at absolute angular frequency 0.5 with opposite signs. Yet the two limiting sound speeds are 1 and $\sqrt 3$. At wavelength 80 the measured axis speeds were 1.00282 and 1.73338. The conserved norm densities differ. This example rules out inferring the sound speed solely from this energy density, or solely from the absolute phase rate in this convention. A phase rate uses a reference and depends on the chosen rotating frame. At density one the background phase is stationary while sound still propagates. This test does not construct a transportable physical clock.

## Independent numerical readout

For direction d = (3,0,0) or (2,2,1), use functions only of $s=d\cdot(x,y,w)$ modulo 240. Each of the six graph neighbors shifts s by the corresponding signed component of d. Starting from $u=\cos(2\pi m s/240)$ and $v=0$, evolve the real-space tangent equations by symmetric kick-drift-kick integration. Read the frequency from the first and fifth downward zero crossings of the projected density, interpolating linearly. The measured interval covers four oscillations. The axis case has repeated entries, which preserve the projected average. This is an exact spatial reduction for the tangent equations. It tests infinitesimal disturbances.

Run python3 run.py with a C++17 compiler. Across three densities, two directions and five wavelengths, halving the time step from 0.01 to 0.005 lowered the maximum relative frequency discrepancy against the exact lattice prediction from 0.01713% to 0.00428%. Numerical time stepping supplies no physical fundamental tick. The script requires no external data.
