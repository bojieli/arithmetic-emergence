# Preparing and measuring a free perturbation

## Microscopic law

At each point on a periodic cubic grid there are five real field values labeled by a residue j. An X or W step leaves j fixed. A positive Y step at x adds x to j modulo five. The corresponding backwards step reverses this change. The mesh and time step h are both 0.2. The positive graph Laplacian L sums differences from each site to its neighbors. Each step of length one carries weight κ = 0.20890894205034952, and each step of five carries weight 1. The centered update is
$$
u_{t+1}=2u_t-u_{t-1}+h^2[-Lu_t+u_t(-1+0.1\log u_t^2)].
$$
The implementation floors the logarithm argument at 10⁻¹⁰⁰. There is no external term at any step of the trajectory. The [tuned background](../../round72/topband/report.md) is $b_t=(-1)^{x+y+w}U_t$ initially prepared with two equal peak slices. The numerical experiment evolves the matched empty background as well as the perturbed field. All comparisons sample every eight ticks at the same intended phase. The linearized coefficients repeat every four ticks. The periodic background is prepared, without a relaxation assumption.

## Pulse and clock

For residue harmonic r and axial phase q per mesh step, the lowest transverse band at zero transverse wave number has envelope $c_x$ of period five. It is the top eigenvector of the matrix with diagonal $4+2\cos(2\pi rx/5)$ and unit links to cyclic neighbors. Normalize its maximum to one. The spatial eigenvalue is
$$
\lambda=\kappa(8-\lambda_{\max})+4\kappa\sin^2(q/2)+4\sin^2(5q/2).
$$
The temporal recurrence on this eigenvalue has coefficient $2+h^2[-0.8+0.2\log|U_t|-\lambda]$. Write M for the transfer over four ticks. Its eigenvalues are $e^{\pm 4ih\omega}$. Choose the forward wave with phase $q w-\omega t$ in physical time. Set the current complex amplitude to 1 and take the corresponding previous amplitude from the eigenvector. Both real slices use the real part after multiplying by $e^{2\pi irj/5+iqw}$. A Gaussian of physical width s multiplies the amplitude along all three axes. On the previous slice move its center backwards using the group speed $v_g=d\omega/dp$, where $p=q/0.2$. This specification uses the known dispersion to prepare direction. Evolution after launch is free.

Use the circular mean of perturbation kinetic plus spring energy along W. Unwrap this coordinate over time, then fit velocity by ordinary least squares. At that moving point, project the selected complex Fourier coefficient onto the central five X sites weighted by the cell eigenvector, at Y zero. Use four-point interpolation along W. The neutral comparison has no internal phase. For it use the field and its centered fixed-coordinate velocity divided by ω as phase quadratures after subtracting the background. Fit the negative unwrapped phase against physical time. A plane wave following the center would have angular rate $\omega-p v_g$. No relativity assumption enters this formula.

## Four energy diagnostics and one projected action

For phase space coordinates u and centered velocity v, the instantaneous Hamiltonian diagnostic per vertex is
$$
E_i=\tfrac12 v_i^2+\tfrac14\sum_j w_{ij}(u_j-u_i)^2+V(u_i),\quad V(u)=\tfrac12u^2(1.1-0.1\log u^2).
$$
Multiply the sum by the spatial cell volume 0.008. The centered discrete update need not conserve this continuous-time expression exactly.

1. **Signed excess** is the exact difference $E(u,v)-E(b,v_b)$. The background has a large kinetic and spatial gradient energy. Linear cross terms can dominate this difference and change its sign.
2. **Positive weight** uses only the kinetic and bond terms on differences $u-b$ and $v-v_b$. It defines the observer and the measured RMS widths.
3. **Remainder** adds the onsite term $V(u)-V(b)-V'(b)(u-b)$ to the positive weight. It is exactly the excess minus its first variation, with mixed spatial and kinetic terms removed. It starts at quadratic order. It need not be positive for arbitrary profiles.
4. **Counter-dependent energy** in the held-out runs is $E(u,v)-E(Pu,Pv)$ summed over each set of five residues, where P averages over j at fixed visible coordinates. The actual velocities are averaged. P need not commute with nonlinear time evolution. Residue-independent changes in the background cancel from this subtraction. Pairwise gradient differences are centered before squaring. The onsite terms use the exact difference of potentials.
5. **Projected action** uses the complex selected harmonic $Z_t=0.4\sum_j u_{tj}\exp(-2\pi irj/5)$. Sum $\operatorname{Im}(\overline Z_t Z_{t-1})/h$ over space with the cell volume. In the first variation the projected spatial operator is Hermitian and the time-dependent onsite coefficient is real. Taking the imaginary part of the inner product with the current field proves this discrete Wronskian is conserved. The full nonlinear field need not conserve a single projected harmonic's action.

The same cylinder centered on the positive weight has transverse radius 16 and axial half-width 16 at every time. A single observation is never used to resize it. Signed fractions can be meaningless near a sign change. Claims of retention refer only to the specified diagnostic.

## Why a finite envelope shifts the phase

A finite width samples nearby momenta. In a Gaussian approximation the squared spectral amplitude has variance $1/(2s^2)$ along each physical axis. Use the Hessian D of the frequency in physical momentum. At zero transverse momentum its axes are diagonal by symmetry. Expanding the group velocity to second order and averaging with an axial spectral weight W gives the estimate
$$
v_* = v_g+\frac{\partial_p\operatorname{tr}D+2D_{ww}\partial_p\log W}{4s^2}.
$$
The code uses the central mode positive energy weight multiplied by the squared forward temporal projection of the two launch slices. This projection follows by decomposing the shifted Gaussian launch into the two conjugate Floquet eigenvectors at each nearby momentum. This is an approximation to a wave packet, including its envelope and sampling at a fixed background phase. It ignores higher transverse bands, interference with a reflected component and nonlinear terms.

At the packet center the leading Gaussian integral in each direction contributes $(1+iD_{jj}t/s^2)^{-1/2}$. Thus the correction to the accumulated negative phase is
$$
\tfrac12\sum_j\arctan(D_{jj}t/s^2).
$$
We add its least-squares slope on the specified time samples to $\omega-pv_*$. The numerical coefficients come from the dispersion and launch settings, without a speed or phase fitted to the target. This approximation was devised after the initial trials. The later held-out forecasts used new widths and axial phases.
