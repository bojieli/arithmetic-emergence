# When is long-time spatial energy proportional to free Floquet energy?

A positive full spatial difference density can imitate energy weighting on a particular free branch. The relation follows from the four-tick dispersion. It requires no choice of a detector or empirical calibration.

## Model and conventions

Let L be a real symmetric or complex Hermitian positive spatial operator, normalized in microscopic units. For a free scalar field z, take

$$
z_{t+1}+z_{t-1}=(2+0.04f_t)z_t-0.04L z_t.
$$

Here $t$ counts ticks, $f_t=0.2\log b_t-0.8$ and b repeats the sequence $(84.79318771573914,35.209983648649875,35.209983648649875,84.79318771573914)$. Logarithms are natural. The derivation also applies to other four-periodic real coefficients on the same type of simple band. We compare the long-time mean of the instantaneous full spatial quadratic to the energy defined as temporal angular frequency times positive action. Both quantities use the same complex spatial norm. The real-counter and area normalization factors would therefore cancel.

## Identity for one free spatial mode

Use microscopic spatial eigenvalue $\lambda>0$ of the bare operator L, time step $h=0.2/n$, and four-tick phase $0<\theta(\lambda)<\pi$ on a smooth simple band. Take the scalar temporal solution with $u_0=1$, $u_{-1}=\zeta$, $\mathrm{Im}\,\zeta>0$ and $u_{j+4}=e^{-i\theta}u_j$. Put $M=\sum_{j=0}^3|u_j|^2/4$. The energy convention for a unit spatial amplitude is $E=\theta\,\mathrm{Im}\,\zeta/(4h^2)$. The long-time average of $J_L=\langle z,Lz\rangle$ is $\bar J_L=\lambda M$.

Then

$$
\boxed{\frac{n^2\bar J_L}{E}=\frac{2\lambda}{\theta}\,\frac{d\theta}{d\lambda}}.
$$

To see this, rearrange the periodic recurrence as a Hermitian four-site eigenproblem $H(\theta)u=0.04\lambda u$. Diagonal entries are $2+0.04f_j$, nearest-neighbor off-diagonal entries are $-1$, and the corner entries are $H_{03}=-e^{i\theta}$ and $H_{30}=-e^{-i\theta}$. Differentiate in $\theta$ and multiply on the left by the conjugate transpose of u. The two terms containing the derivative of u cancel by self-adjointness. Since $e^{i\theta}u_3=u_{-1}=\zeta$, this gives

$$
0.04\frac{d\lambda}{d\theta}\,4M
= u^*H'(\theta)u=2\,\mathrm{Im}\,\zeta .
$$

Substitute into $n^2\lambda M/E$ and use $n^2 h^2=0.04$. This yields the stated dimensionless factor.

## Both temporal signs and finite packets

For a superposition of the two conjugate temporal signs at fixed spatial eigenvalue, the time average contains a cross term proportional to the average of $e^{2ik\theta}$ over four-tick blocks k. It vanishes for the phases considered here. The long-time spatial average and positive energy therefore both acquire the same factor $|u_+|^2+|u_-|^2$, even if signed action is zero. For a finite packet, different spatial eigenvectors are orthogonal in both quadratics. The packet ratio is the positive-energy-weighted mean of the individual ratios. This argument concerns free linear evolution and the **full** spatial density. The one/four spatial operator can have different eigenvectors and a different weighting.

## Low-frequency limit

For the ideal tuned coefficients the transfer trace at $\lambda=0$ is two. Write its local expansion as $2-A\lambda+C_2\lambda^2+O(\lambda^3)$, with $A>0$. Equating it to $2\cos\theta$ gives

$$
\theta^2=A\lambda+B\lambda^2+O(\lambda^3),\qquad
B=A^2/12-C_2.
$$

Hence $2\lambda\theta'/\theta=1+(B/A)\lambda+O(\lambda^2)$. The stored coefficients give $A=0.6400059323$, $C_2=0.03200019774$ and $B/A=0.00333398218$. The floating-point trace intercept differs from two by $4.4\times10^{-16}$. The asymptotic expansion assumes exact tuning and does not extrapolate through that rounding scale.

If all relevant microscopic eigenvalues are $O(n^{-2})$, the ratio approaches one at order $n^{-2}$. A finite packet can have tails outside this scaling. The direct spectral calculation in limit.py (`limit.py`) includes those tails to the stated numerical cutoffs. For balanced temporal preparations the largest observed departure of the free long-time ratio from one is 0.0758%, 0.0195% and 0.00490% at resolutions 2, 4 and 8. On just one central period, the free full spatial strength differs from the energy prediction by as much as 3.24%. Bandwidth and temporal interference matter for such short averages.

## Numerical check and limitations

Run python3 identity.py to compare this derivative formula against a direct sum over the four temporal amplitudes. Over 10,000 positive, equally spaced eigenvalue arguments up to $12(1+K)$ the largest absolute discrepancy is $1.44\times10^{-12}$ or less. These arguments test the transfer formulas. They need not all be realized by a finite spatial graph. At the upper endpoint the ratio is about 1.18, demonstrating why a uniform exact conversion does not follow from the low-frequency limit.

The measured impulse involves a **local** density propagated with a retarded kernel. Equality of spatial integrals after averaging over arbitrarily long free evolutions cannot establish equality of local densities, finite-time emitted signals, nonlinear energies or universal gravitational coupling.

## Standalone replay without the experiment files

Run python3 identity_replay.py. The script needs only the Python standard library. It independently computes the four-factor transfer trace as the product of the four diagonal recurrence coefficients minus the cyclic sum of adjacent products plus two. Its analytic derivative and four direct amplitude samples give a maximum absolute discrepancy below $1.46\times10^{-12}$ on the same 10,000-point grid.

The script then chooses seven eigenvalues of an abstract diagonal spatial operator so that each phase is an integer multiple of $2\pi/2048$. This ensures a complete averaging interval without waiting for an approximate time limit. Directly iterating 8,192 scalar ticks for each mode, including three balanced temporal superpositions, gives a packet ratio of 1.032740200046817. The analytic energy-weighted prediction is 1.032740200046806. The absolute difference is $1.11\times10^{-14}$ to the precision shown. The test validates the transfer algebra on a diagonal operator. It does not assign those seven eigenvalues to the simulated slab.
