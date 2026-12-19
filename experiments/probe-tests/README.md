# Does a nonlinear wave define a shared propagation speed?

This is a new one-dimensional control model, separate from the previous Heisenberg graph. It assumes a clock and a chain. It tests whether state-dependent transmission suffices to produce a common effective wave cone. Neither spatial curvature nor a gravitational field equation is simulated.

Run `sh run.sh` with a C++17 compiler. Three parallel batches write results.csv in order. Rows 1–8 after the header scan strain, 9–14 compare equal background energy density, and 15–38 vary spacing and amplitude. Some baseline rows are repeated by design.

## Dynamics and prediction

Each site has a real two-component displacement u and velocity p. The mass per unit length is one. Use periodic residual displacements on length 160 with prescribed strain s along component one. Each bond has strain vector d = (s,0) + forward difference of u divided by spacing h. The energy per unit length is |p|²/2 + W(d), with W(d) = |d|²/2 + β|d|⁴/4. Acceleration is the backward difference of the stress (1+β|d|²)d divided by h. Initial uniform velocity (v,0) is evolved explicitly. Its known displacement vt is subtracted only for readout. Its spatial gradient vanishes, so analytically it cannot change the wave speeds.

The stress derivative is (1+β|d|²)I + 2β d dᵀ. Its two eigenvalues at the background are the squared long-wave speeds 1+3βs² and 1+βs² for polarizations 0 and 1 respectively. These are internal components of a mechanical model, not photon polarizations. Equality for every strain in this model requires β = 0. More generally for a smooth isotropic W = F(|d|²), the eigenvalue difference is 4s² F''(s²). Equality on an interval forces F to be affine there, eliminating strain-dependent speed in that interval. This restriction depends on the canonical kinetic term and the single strain invariant.

## Measurement

Velocity Verlet with step h/5 evolves the full nonlinear equations. Start a Gaussian displacement exp(−(x−32)²/8) times the listed amplitude in one component, with zero additional velocity. Compute the time centroid of squared displacement relative to the background over [0,58] at x = 52 and 80. Divide 28 by the centroid difference. The measurement concerns packet travel, not earliest nonzero support. The opposite pulse would travel at least 112 units to wrap to either receiver. The maximum predicted speed is 1.64. The energy diagnostic samples every 20 steps and subtracts the uniform background and linear terms analytically. It measures the relative drift in excess energy, including the pulse kinetic energy in the moving frame.

## Interpretation

At β=1 and s=0.5 the ratio of limiting speeds is √(7/5). Equal kinetic and strain energy densities give distinct propagation, so a scalar energy density alone is insufficient here. The background stresses and velocities differ. This is no test against general relativity. A common effective geometry would require agreement for probes intended to measure the same characteristic cone. Even agreement would leave dynamical curvature and universal coupling to other matter untested.
