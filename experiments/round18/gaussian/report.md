# Different internal phases give three clocks in one nonlinear field

The three initial states rotate at different rest frequencies while sharing one evolution law. With a common launch speed of 0.4, the largest discrepancy in relative clock rate against the prediction from the measured speed fell from 0.00661 to 0.00203 to 0.000524 as the grid spacing fell from 1 to 1/2 to 1/4. Each run evolves the three-dimensional field after initialization. The comparison tests isolated harmonics. It does not test their coexistence in a superposition.

## Reduction and predictions

On a Cartesian base of spacing h and periodic internal coordinate with p sites, spacing $h^2$ and length 12, use
$$
\phi_{tt}=\Delta_h\phi+\Delta_{h^2,s}\phi-(1-\alpha\log|\phi|^2)\phi,\qquad \alpha=0.1.
$$
Let $\phi_j=e^{2\pi i r j/p}\psi$. Its magnitude is independent of j. The nonlinear force keeps the same harmonic and the internal Laplacian multiplies it by $-\lambda_r=-4\sin^2(\pi r/p)/h^4$. Set $C_r=1+\lambda_r$. The reduction remains exact at finite spacing. The solver has no derivative or forcing connecting different harmonics. A general perturbation would require the full internal dynamics.

For a continuous spatial base and this discrete internal circle the resting Gaussian is
$$
\psi=\exp(-\alpha |x|^2/2)\exp(i\omega_r t),\qquad \omega_r^2=C_r+3\alpha .
$$
The quadratic radius term from the spatial Laplacian cancels that in the logarithm. We prepare this solution or the initial slice of its continuum Lorentz boost. For axial coordinate X, transverse distance L and initial axial displacement $X_0=-8V$, write $d=X-X_0$, $\gamma=1/\sqrt{1-V^2}$. Then
$$
\psi(0)=e^{-\alpha(\gamma^2d^2+L^2)/2-i\omega_r\gamma Vd},\quad
\psi_t(0)=(\alpha\gamma^2 Vd+i\gamma\omega_r)\psi(0).
$$
Thus the preparation supplies the frequency and initial motion. Subsequent evolution uses only the field equation. The spatial lattice breaks exact boost symmetry. The continuum prediction for phase rate along the center is $\omega_r\sqrt{1-V^2}$.

Use energy per unit internal length with density
$$
\tfrac12\left(|\psi_t|^2+|\nabla\psi|^2+|\psi|^2(C_r+\alpha-\alpha\log|\psi|^2)\right).
$$
The resting solution integrates to $(\omega_r^2+\alpha/2)(\pi/\alpha)^{3/2}$ and its boost multiplies energy by γ. The charge diagnostic is the integral of the imaginary part of the conjugate field times the forward time difference. The linear operator is real symmetric and the potential acts by real multiplication, giving exact conservation in exact arithmetic for the chosen leapfrog update.

## Procedure

Use the nearest-neighbor Laplacian in all three directions and leapfrog with step h/8. Initialize the previous frame by a second-order Taylor step. Set the field to zero on the faces of a box with half-lengths 16, 12 and 12. Stop at time 16. Clamp the squared field magnitude in the logarithm at $10^{-100}$ and continue the potential linearly below that value. Energy diagnostics use centered time differences and the discrete gradient integral by summation by parts.

Every unit time, locate the three-coordinate centroid of intensity. Interpolate the complex field there using a cubic stencil in each coordinate. Unwrap its argument and fit a straight line to phase versus time. Fit the centroid along the launch direction separately. The final ratio divides this angular frequency by that of a stationary evolution using the same harmonic, box, grid and time step. The comparison uses the fitted speed. No expected path enters the readout. Compactness is the fraction of intensity in a sphere of radius $2/\sqrt\alpha$ around the measured centroid.

## Results at h = 1/4, p = 192

| r | Rest angular frequency | Initial rest energy | Speed | Displacement | Rate ratio | Prediction |
|---|---|---|---|---|---|---|
| 0 | 1.14015 | 237.706 | 0.39848 | 6.37562 | 0.916846 | 0.917177 |
| 1 | 1.25463 | 285.977 | 0.39830 | 6.37266 | 0.916901 | 0.917256 |
| 3 | 1.94067 | 671.832 | 0.39679 | 6.34852 | 0.917384 | 0.917908 |

The nominal displacement is 6.4. All three moving solutions kept over 96.19 percent of their intensity within the sphere at every sample. The corresponding stationary minimum exceeded 95.38 percent. The maximum sampled relative energy change on this mesh was below 0.000000965, and relative charge drift was below $1.2\times10^{-12}$. These observations concern intensity and integrated energy. They do not bound energy radiated at long times.

For h = 1/2 all three rates agreed under velocity reversal to within $10^{-12}$. Reflection symmetry predicts this equality. For r = 3 halving the time step shifted the ratio by 0.000108. Enlarging each half-length by four changed it by less than 0.00000045. In that larger box the diagonal launch along (1,1,0) yielded 0.918135 against 0.919921 along the axis. This directional difference reveals finite-grid dispersion. Changing h also changes the internal eigenvalues, so the cross-grid comparison concerns convergence of the entire coupled refinement scheme.

The internal circle, logarithmic potential, Gaussian launch and choice of a single character are inputs. The centroids and rates are outputs. The tests establish compatibility of three rotating packets with this law for a finite interval. They do not derive that law from arithmetic or demonstrate internal stability.

Run python3 run.py alongside gaussian.cpp with a C++17 compiler. All values are dimensionless. The program writes 26 trajectories and their energy, charge, width and phase diagnostics.
