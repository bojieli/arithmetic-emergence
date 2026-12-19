# Can the failed static exterior serve as initial data?

Yes. Two positive poles give valid time-symmetric vacuum initial data. At the midpoint a pair of neighboring freely falling observers released along the line of centers stretches apart, while a pair released transversely approaches. The initial spatial metric has zero first time derivative. Its second derivative depends on the clock convention, but the measured relative acceleration for a common initial observer is invariant under the two lapse choices tested.

We **impose general relativity** here. This is a local check of initial constraints and evolution, with no claim of deriving the field equations from arithmetic or simulating a complete binary history. See [Gourgoulhon, 3+1 Formalism and Bases of Numerical Relativity](https://arxiv.org/abs/gr-qc/0703035) for the conventions and vacuum evolution framework.

## Time symmetry versus staticity

Use the spatial metric $\gamma_{ij}=\psi^4\delta_{ij}$ with $\psi=1+a/r+c/s$, where r and s are distances from centers separated by D along X. Work at regular exterior points with positive lapse N and zero shift. Take $K_{ij}=-(2N)^{-1}\partial_t\gamma_{ij}=0$ initially. Write K without indices for the trace, D with a subscript for the spatial covariant derivative, and R for spatial scalar curvature.

The Hamiltonian constraint is $R+K^2-K_{ij}K^{ij}=0$. It holds because $R=-8\psi^{-5}\Delta\psi=0$ away from the poles. The momentum constraint $M_i=D_j K^j{}_i-D_i K=0$ holds identically. The frozen proposal from round 13 shares these same initial data and therefore passes both tests.

The initial vacuum evolution requires
$$
\partial_t K_{ij}=N R_{ij}-D_iD_jN=H_{ij},
\qquad
\partial_t^2\gamma_{ij}=-2N H_{ij}.
$$
The H of round 13, previously the residual of a static vacuum condition, now specifies the required initial change in extrinsic curvature. For the pole lapse $N=(1-a/r-c/s)/\psi$, its spatial norm is $2\sqrt{6}\,acD^2/(\psi^6 r^3 s^3)$. For unit lapse H equals the spatial Ricci tensor. Both choices are spatially harmonic on the initial slice, so H is trace-free.

The time derivative of the Hamiltonian constraint vanishes initially because $\partial_t\gamma=0$ and the remaining terms are quadratic in K. For momentum, use $D_jR^j{}_i=D_iR/2$ and $D_jD^jD_iN=D_i\Delta_\gamma N+R_i{}^jD_jN$. These give
$$
\partial_t M_i=D_jH^j{}_i-D_i\mathrm{tr}(H)
=-\tfrac12 N D_i R-RD_iN=0.
$$
These constraint checks alone cannot choose between a frozen and an evolving geometry. The spatial components of the vacuum field equations supply the missing condition.

## The observable

For observers initially comoving with the normal n to the slice, define $E_{ij}={}^{(4)}R_{injn}$ in the sign convention where geodesic deviation is $d^2\xi^i/d\tau^2=-E^i{}_j\xi^j$ in a parallel-transported orthonormal frame. At this instant
$$
E_{ij}=\frac{D_iD_jN+\partial_tK_{ij}}{N}=R_{ij}.
$$
This also follows by contracting the Gauss equation in vacuum at $K_{ij}=0$. The observer follows a geodesic after release. Observers who remain at fixed coordinates for a spatially varying lapse may accelerate and need not realize this measurement.

For $a=0.2,\ c=0.15,\ D=4$ the midpoint lapse from the poles is 0.702128. The spatial norm of $\partial_tK$ is 0.013962 in this choice and 0.095405 for unit lapse. Both choices give the following relative accelerations per unit separation in inverse squared model time,
$$
-E_{\hat i\hat j}=\mathrm{diag}(0.07789806,-0.03894903,-0.03894903).
$$
The zero trace means the infinitesimal ball of initially comoving particles has no leading volume acceleration while its shape changes. This measures local tides. It does not measure the acceleration of the source centers.

As a control a single source has H zero for the pole lapse and generally nonzero for unit lapse. Even a static spacetime permits coordinates with evolving spatial metric. At the midpoint coordinate of this single-source control the axial tidal acceleration is 0.05644739 in both descriptions.

## Numerical reconstruction

Run python3 run.py. For the initial-time calculation build a local spacetime metric with $\gamma(t)=\gamma(0)-t^2NH$ and lapse independent of coordinate time. The frozen control drops the quadratic term. This Taylor polynomial is used only to take derivatives at time zero. Vacuum evolution beyond initial acceleration is untested.

We compute Christoffel symbols from finite differences of the full metric, invert the off-slice spatial block numerically, differentiate the connection and contract the spacetime curvature. We evaluate momentum from the mixed time-space Ricci projection and differentiate the analytic H to evaluate the first momentum derivative. We compare the tidal curvature against spatial Ricci computed separately with the unit-lapse formula. The reported spacetime Ricci norm is the Euclidean norm of components in the chosen orthonormal frame, a numerical diagnostic that depends on the observer.

Across 20 cases, reducing all steps from 0.02 to 0.00125 reduced the maximum spacetime Ricci residual from $2.96\times10^{-4}$ to $1.16\times10^{-6}$. The maximum Hamiltonian error fell to $1.99\times10^{-6}$, momentum vanished to recorded precision, the maximum momentum derivative residual reached $6.57\times10^{-7}$ and the maximum tidal error reached $2.79\times10^{-7}$. The nonzero maxima decreased approximately fourfold on each step halving. At the two-source midpoint with the pole lapse the frozen spacetime Ricci norm was 0.019885. Including the initial acceleration gave $4.24\times10^{-7}$ at the finest step. The same analytic field equations supply the prediction and the second derivative, so this consistency check provides no independent empirical evidence for those equations.
