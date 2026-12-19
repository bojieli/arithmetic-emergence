# Discrete momentum leaks, and charge alone does not protect the first harmonic

**Result.** The continuum fixed-charge, fixed-momentum minimum uses a symmetry the finite rotor does not have. On the lattice, even a winding-preserving admixture of the zero mode lowers the first harmonic's energy at fixed charge. A natural discrete momentum has an explicit drift bound of order spacing for profiles with bounded mean squared gradient. This improves to second order for smooth nonvanishing profiles. These bounds do not imply stability over arbitrarily long times.

## Exact subsystem and normalization

Take $n$ sites on a periodic circle of length 12, step $\delta=12/n$, and $\alpha=0.1$. In the logarithmic wave on the continuous external space with discrete internal Laplacian, substitute $\phi_j(x,t)=e^{-\alpha |x|^2/2}u_j(t)$. Cancellation of the external quadratic terms gives exactly

$$
\dot u=p,\qquad \dot p=\Delta_\delta u-(C-\alpha\log|u|^2)u,\qquad C=1+3\alpha ,
$$

with the nonlinear product defined as zero at the origin. This is a nonlinear invariant subsystem for the continuous external Gaussian, not a simulation of arbitrary three-dimensional perturbations. Write brackets for site averages and $D_+,D_0$ for forward and centered spatial differences divided by their respective lengths. Divide energy, charge and momentum by $M_0=12(\pi/\alpha)^{3/2}$. Then

$$
2E=\langle |p|^2+|D_+u|^2+(C+\alpha-\alpha\log |u|^2)|u|^2\rangle,\quad
Q=\langle\operatorname{Im}(\bar u p)\rangle,\quad
P_\delta=\langle\operatorname{Re}(\bar p D_0u)\rangle.
$$

The first two are exactly conserved in continuous time. A pure harmonic of index one has $u_j=e^{2\pi i j/n}$ at launch, $p=i\omega u$, $\omega^2=C+\lambda$, $\lambda=4\sin^2(\pi/n)/\delta^2$. The phase symmetry giving Q remains continuous. Translation by one internal site generates a finite cyclic group.

## Descent at fixed charge and winding

For $0<\varepsilon<1$, set $z_j=(e^{2\pi i j/n}+\varepsilon)/\sqrt{1+\varepsilon^2}$ and $p_j=i\omega z_j$. These data have unit mean squared amplitude and the same Q. Their trigonometric interpolation still winds once. The polygon through the samples also winds once whenever $\varepsilon<\cos(\pi/n)$, since the shift is less than its unnormalized inradius. Direct evaluation gives

$$
2(E_{\varepsilon}-E_0)
=-\lambda\frac{\varepsilon^2}{1+\varepsilon^2}
-\alpha\langle |z|^2\log |z|^2\rangle <0 .
$$

The final average is nonnegative by convexity. Thus charge and winding do not give even a local constrained minimum, including in the continuum when momentum is not fixed. The new centered momentum is $P_0/(1+\varepsilon^2)$, so the fixed-momentum theorem is unaffected. At 768 sites and ε=0.1 the normalized energy change was −0.0018497812 with charge error below $10^{-14}$. Energy descent is a variational counterexample. It does not show that the unperturbed wave evolves spontaneously to these lower-energy data in an isolated conservative system.

## Why replacing the difference operator cannot restore the symmetry

Consider any complex-linear skew-Hermitian internal matrix D commuting with the periodic Laplacian, and momentum $\operatorname{Re}\langle\bar p Du\rangle$. Its derivative has only the logarithmic contribution. If it vanishes for every field, take data supported at two sites j,l of different nonzero magnitudes. The derivative is proportional to

$$
(\log|u_j|^2-\log|u_l|^2)\operatorname{Re}(\bar u_j D_{jl}u_l).
$$

Varying relative phase forces every off-diagonal entry to vanish. A diagonal matrix commuting with the connected nearest-neighbor Laplacian is scalar. Only a multiple of global charge survives in this class, which includes Fourier differentiation. This does not exclude other nonlinear invariants or different spatial discretizations.

## A uniform quantitative estimate

By skew adjointness and commutation, the exact derivative is

$$
\dot P_\delta=\frac{\alpha}{2\delta}\left\langle
\operatorname{Re}(\bar u_j u_{j+1}) \log\frac{|u_j|^2}{|u_{j+1}|^2}\right\rangle .
$$

Use the continuous zero extension on edges with a zero. Subtract the telescoping difference $|u_j|^2-|u_{j+1}|^2$. The absolute remainder on every edge is at most twice its squared jump. For the proof, order the amplitudes as $a\ge b$, put $t=b/a$ and write c for the cosine of the phase difference. Up to sign, after division by $a^2$ the remainder is $1-t^2-2tc\log(1/t)$. At $c=1$ this lies between zero and $(1-t)^2$ by $1-t\le-\log t\le(1/t-t)/2$. At $c=-1$ it is nonnegative and at most $1+2/e<2(1+t)^2$. Both the remainder and $1+t^2-2tc$ are affine in c. Interpolation proves the bound, with zero amplitudes covered by continuity. Consequently

$$
|\dot P_\delta|\le\alpha\delta\langle |D_+u|^2\rangle,\quad
|P_\delta(T)-P_\delta(0)|\le\alpha\delta\int_0^T\langle |D_+u|^2\rangle dt .
$$

The pointwise argument extends after external spatial integration. A uniform gradient bound is an extra hypothesis. Energy alone need not bound it because the logarithmic potential can become negative without bound. With amplitudes bounded below away from zero and forward differences uniformly bounded, the in-phase remainder is $O((1-t)^3)$ by Taylor expansion and the remaining angular term is $O((1-c)(1-t))$. Restoring dimensions gives an edge bound of order jump cubed divided by the smaller amplitude, so the derivative is $O(\delta^2)$.

## Tests across scales

* **Smooth.** With $\theta=2\pi j/n$, use $u=(1+0.22\cos\theta+0.11\sin2\theta)e^{i\theta}$ and launch $p=i\omega u$. Integrate to time 2 by kick–drift–kick with steps $1/n$ and $1/(2n)$. A pure-harmonic control has zero instantaneous torque.
* **Bounded gradient energy with a defect.** Start from the symmetric ramp $\min(1,\max(0,(|j|-2)\delta))$ using shortest cyclic site indices. Set $u_0=\sqrt\delta$, $u_1=2\sqrt\delta$. Outer ramp contributions cancel and only edge (0,1) contributes. The mean squared gradient is 2/3 on the tested meshes and $\dot P_\delta=-\alpha\delta\log(4)/12$. First order is sharp for instantaneous drift even at bounded gradient energy.
* **Grid-scale oscillations.** Repeat (1,1.25,0.75,1). Gradient energy grows as $\delta^{-2}$, while torque grows as $1/\delta$. This is not a finite-energy continuum refinement.

| Sites | Smooth initial absolute torque | Smooth absolute drift to t=2 | Defect absolute torque | Tiled absolute torque |
|---:|---:|---:|---:|---:|
|48|1.1923×10⁻⁶|8.9347×10⁻⁶|0.0028881|0.0015792|
|96|3.010×10⁻⁷|2.2700×10⁻⁶|0.0014441|0.0031584|
|192|7.54×10⁻⁸|5.6976×10⁻⁷|0.0007220|0.0063168|
|384|1.89×10⁻⁸|1.4258×10⁻⁷|0.0003610|0.0126336|
|768|4.72×10⁻⁹|Unmeasured|0.0001805|0.0252672|

Across the smooth time integrations, halving the timestep changes the final drift by at most $1.58\times10^{-9}$ and the observed absolute charge drift is below $10^{-14}$. Instantaneous edge torque agrees with direct evaluation from the acceleration to within $10^{-9}$ on all profiles. All results are dimensionless. Run `python3 run.py` with the standard library to regenerate `results.json`.
