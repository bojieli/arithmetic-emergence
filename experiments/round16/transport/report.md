# A moving clock evolved from initial data

## Field and numerical equations

Use the massive unit O(4) field of the previous oscillator study with Skyrme coefficient 1, mass parameter 2 and no gyroscopic term. This continuum theory postulates Lorentz symmetry, a target sphere, a fourth-order gradient cost and a potential. It is a separate candidate model from the original complex scalar on a graph. Here the question is whether a moving localized field can transport a readable oscillation when left to evolve.

In cylindrical coordinates write the full four-vector as $(u,v\cos\varphi,v\sin\varphi,w)$ with $n=(u,v,w)$ of unit norm depending on radius ρ, axial coordinate z and time. This allows arbitrary axial deformation including radiation. It excludes azimuthal instabilities. Set $T=n_t$, $R=n_\rho$, $Z=n_z$, $A=1+v^2/\rho^2$, and $B(X)Y=|X|^2Y-X(X\cdot Y)$. The reduced Lagrangian integrated against $2\pi\rho\,d\rho\,dz$ has density
$$
\tfrac12\big[A(T^2-R^2-Z^2)-v^2/\rho^2+
|T\wedge R|^2+|T\wedge Z|^2-|R\wedge Z|^2\big]-4(1-u).
$$
Here squared vectors denote Euclidean norm squared. The constrained equations are
$$
\partial_t(MT)=L_n+\rho^{-1}\partial_\rho[\rho(AI+B(Z)-B(T))R]
+\partial_z[(AI+B(R)-B(T))Z]+\lambda n,
$$
where $M=AI+B(R)+B(Z)$ and $L_n=(4,(T^2-R^2-Z^2-1)v/\rho^2,0)$. We expand derivatives, subtract $(\partial_t M)T$ from the right-hand side and apply the tangent inverse
$$
\frac{AI+RR^t+ZZ^t}{A(A+R^2+Z^2)+|R\wedge Z|^2}.
$$
The normal component of acceleration is $-|T|^2 n$. This formulation retains the mixed second derivatives and the nonlinear kinetic metric.

Use centered fourth-order spatial differences on a cell-centered grid. For mixed derivatives use a fourth-order combination of diagonal differences at one and two grid spacings. Continue u,w evenly and v oddly across the axis. Fix exterior ghost cells to vacuum. Integrate by classical RK4 with unit-length and tangency projection at intermediate and final stages. Projection, boundary conditions and discrete differentiation allow finite energy and degree errors. The nominal stencil order alone does not establish an observed convergence order.

## Launch and measurement

A radial equilibrium and normalized lowest radial eigenfunction are computed from scratch to radius 24 with spacing 1/160. For velocity V set $\gamma=(1-V^2)^{-1/2}$ and at time zero set $z'=\gamma(z+8V)$, $\tau=-Vz'$, $r=\sqrt{\rho^2+z'^2}$. Use
$$
f=f_0(r)+a\eta(r)\cos(\omega\tau),\quad
n=(\cos f,\sin f\,\rho/r,\sin f\,z'/r).
$$
Initialize T by applying $\gamma(\partial_\tau-V\partial_{z'})$ to this expression. Use opposite signed amplitudes ±0.03. The initial slice is a linear-mode approximation. Only the initial data use this formula. During the run the integrator receives no center, trajectory, frequency or phase prescription. A separate control sets the launch frequency to zero while keeping the equilibrium, deformation, contraction and translational initial velocity. This removes the imposed phase variation across the launch.

Sample every 1/16 through time 16. Compute degree by integrating $-v\,n\cdot(R\times Z)/\pi$ over the radial half-plane and take its signed z centroid for the moving center. Read u by cubic interpolation at radius 0.75 in the measured center plane. Subtract the opposite-phase readouts and divide by two to cancel common offsets. Interpolate all upward zero crossings linearly and estimate angular frequency by total traversed phase divided by the interval between first and last crossing. The ratio of moving to resting angular frequency is the primary observable. This paired diagnostic measures the difference between two independently evolved objects.

## Measured rates

| Grid spacing | Time step | Angular frequency at rest | Moving angular frequency | Moving relative rate |
|---|---|---|---|---|
| 1/6 | 1/32 | 1.842060 | 1.466139 | 0.795923 |
| 1/8 | 1/48 | 1.848165 | 1.475794 | 0.798519 |
| 1/12 | 1/64 | 1.850544 | 1.479807 | 0.799661 |

The continuum linear-mode prediction is 1.851165 at rest. At V = 0.6, the predicted relative rate is 0.8 and the nominal displacement is 9.6. On the finest grid, the two moving centroids advanced 9.59539 and 9.59945. The largest moving degree error was below 0.00196 and the relative energy drift below 0.000159. The absolute axial momentum change was below 0.01263 from initial values near 73. The two resting runs on that grid had degree errors below 0.00224 and energy drift below 0.000210. The degree estimator is a direct quadrature, with errors that need not decrease monotonically at every refinement.

As a second readout, each separate trace can be compared with the static equilibrium u at 0.75, equal to 0.44787618498822. Multiply the difference by the sign of the launch amplitude, then apply the same upward crossing rule. The two finest individual moving-to-rest ratios are 0.799848 and 0.799459. The paired result is consistent with these single-object readings.

## Sensitivity and limits

At spacing 1/8 and time step 1/48 the radial box reaches 8 with axial boundaries at ±12. Halving the time step changed the ratio by 0.00000067 or less. Expanding the radial box to 10 and the axial boundaries to ±15 changed it by less than 0.000005. The zero-frequency preparation control gave 0.790331 at spacing 1/8. Its two moving centers advanced 9.50146 and 9.66348. The prescribed initial phase variation therefore improves this short measurement. The prepared runs cover only three complete moving periods between the first and last recorded upward crossings. Neither preparation tests an unlimited lifetime. The simulation checks dynamical transport and clock readout within the assumed relativistic theory. It cannot establish how the underlying Lorentz law arises.

Run python3 run.py with radial.py, evolve.cpp and a C++17 compiler. The program reruns the radial solver and 24 independent axial evolutions. A second run reproduced results.json byte-for-byte.
