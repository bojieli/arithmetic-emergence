# Does the additional massless scalar interact with the Gaussian clock?

It does if we give the relative-coordinate field a minimal gauge coupling. The scalar senses the orientation of the clock's internal winding. For two positively charged clocks with one turn each, aligned turns reduce their static electric repulsion by 17.416% in the continuum. Opposite turns increase it by the same fraction. A clock with zero winding has no scalar charge in the unperturbed state. These are weak-field predictions for particular source and detector preparations.

## Additional assumptions and conventions

Take the round 18 logarithmic field with $\alpha=0.1$ on three continuous base dimensions and a length $L=12$ internal circle. Use the round 19 Maxwell field, keeping the internal scalar. Normalize both actions per unit internal length. We assign gauge charge $e=0.01$ to the complex field. The relative label alone does not imply that a bound pair has net electric charge. Neutral composites would need a separate argument for any coupling. We assume a global periodic potential, single-valued matter and vanishing static potentials at spatial infinity, with light speed one. These calculations evaluate currents on the ungauged solution and solve for the leading gauge response. There is no self-consistent gauged evolution or radiation reaction.

Use signature $(+----)$, $D_\mu=\partial_\mu-ie A_\mu$ and the matter kinetic term $\tfrac12(D_\mu u)^*D^\mu u$. Varying the Maxwell term $-F^2/4$ plus matter gives $\partial_\mu F^{\mu\nu}=J^\nu$, with $J^\nu=e\,\mathrm{Im}(\bar u D^\nu u)$. Write $a=A_s$ for the covariant internal potential. At spacing $d=L/p$ the internal link derivative is $(e^{-ied a_j}u_{j+1}-u_j)/d$. Define
$$
 k=2\pi r/L,\qquad \lambda_r=4\sin^2(kd/2)/d^2,\qquad
 \kappa_r=\sin(kd)/d,\qquad \omega_r^2=1+3\alpha+\lambda_r .
$$
At zero spacing use $\lambda_r=k^2$ and $\kappa_r=k$. In the static Gaussian clock $u=e^{-\alpha |x|^2/2} e^{i\omega_r t+iks}$ the charge and internal current densities are
$$
J^0=e\omega_r e^{-\alpha |x|^2},\qquad
J^s=-e\kappa_r e^{-\alpha |x|^2}.
$$
The spatial link current follows from the derivative of the hopping energy with respect to a. It uses $\sin(kd)/d$ rather than the square root of $\lambda_r$. The base current vanishes. Both sources are uniform in s so they couple to the gauge zero modes alone.

## Static field, orientation and detection

Let $M=(\pi/\alpha)^{3/2}$ and $P(R)=M\,\mathrm{erf}(\sqrt\alpha R)/(4\pi R)$, the solution of $-\nabla^2 P=e^{-\alpha R^2}$. The static fields are $A_0=e\omega_r P$ and $a=e\kappa_r P$. The latter sign uses $-\nabla^2 a=-J^s$. For two separated, stationary clouds, the leading gauge interaction energy at fixed individual charges is
$$
 V_{12}(R)=\frac{e^2 M^2}{4\pi R}
 (\omega_1\omega_2-\kappa_1\kappa_2)\,
 \mathrm{erf}(\sqrt{\alpha/2}\,R).
$$
This is the density convolution of the electric interaction and the internal current contribution. The internal field minimizes $\tfrac12\int|\nabla a|^2-\int a\,e\sum_i\kappa_i|u_i|^2$, yielding a negative cross term for like currents. The electric term is positive by Gauss's law. This compares the gauge forces between prescribed sources, or well-separated clocks with overlap neglected. Coherent interference and any separate matter interaction are outside the calculation.

For two unit windings the absolute scalar correction divided by the electric result is $\kappa_1^2/\omega_1^2$. Increasing p through 12, 48, 192 and 768 gives 15.9444%, 17.3211%, 17.4101% and 17.4157%, approaching 17.4160%. Both total forces remain repulsive. At separation 16 the continuum outward forces are 0.00125296 for aligned and 0.00178143 for opposite windings in the chosen units. A gauge field sourcing the same static $A_0$ for r equal to ±1 can thus be distinguished by the internal current.

A gauge-invariant loop phase is $e\oint A_s\,ds=eLa$ modulo $2\pi$ for a uniform internal potential. A positive unit source produces phase 0.00055027 radians at R equal to 16. An observer restricted to the base electromagnetic tensor misses this phase. As an alternative readout, take identical test profiles of opposite winding, locally constant applied potentials, equal unit peak amplitudes and positive temporal frequency. Their local phase rates are
$$
\Omega_{\pm}=e A_0+\sqrt{1+3\alpha+4d^{-2}\sin^2[(\pm 2\pi/L-ea)d/2]} .
$$
The difference cancels the ordinary electrostatic shift. Its leading value $-2e a\kappa_1/\omega_1$ gives −0.000038274 radians per time unit in the continuum for the above field. This comparison specifies the test amplitudes. It does not describe an adiabatic change at fixed test charge. A common time gauge cancels, and adding $2\pi/(eL)$ to a with a unit shift of both winding labels leaves the result unchanged. Winding comparisons use the gauge fixed at infinity.

## Radiation from a source that breathes

The logarithm permits an exact time-dependent reduction
$$
u=A(t)e^{-\alpha |x|^2/2} e^{i\theta(t)+iks},\qquad
A^2\dot\theta=\omega_r,\qquad
\ddot A=\omega_r^2/A^3-(\omega_r^2-\alpha\log A^2)A .
$$
Use $A(0)=1+\epsilon$, $\dot A(0)=0$. The electric density is time-independent and there is no base current. Hence with no incident radiation this source emits no ordinary transverse light. Its internal current varies as $A^2$, which is allowed by charge conservation because its internal divergence is zero. Internal translation symmetry keeps the emitted wave in the scalar zero mode.

Let ν be the angular frequency of the radial oscillation and C the cosine coefficient of $A^2$ at ν. The linear small-amplitude prediction is $\nu=\sqrt{4\omega_r^2-2\alpha}$. Convolving the retarded wave kernel with the Gaussian gives $a_{\mathrm{rad}}=B\cos[\nu(t-R)]/R$ at this harmonic in the far field, with
$$
B=\frac{e\kappa_r M C}{4\pi}\exp[-\nu^2/(4\alpha)],\qquad
\langle P_1\rangle=2\pi B^2 \nu^2 .
$$
The power follows by integrating $\langle-\partial_t a\,\partial_R a\rangle$ over the large sphere. We used the periodic outgoing response, with no switch-on transient. The power refers only to this harmonic and is per unit internal length.

For a 5% perturbation at r equal to one, the continuum ν is 2.468835 and C is 0.097641. Spatial cancellation reduces the outgoing amplitude by a factor of about $2.41\times10^{-7}$ relative to a point source with the same integrated current. This gives power $1.14\times10^{-16}$ in model units. Winding reversal reverses the outgoing phase by half a cycle and leaves power invariant. At r equal to zero the scalar emission vanishes exactly in this approximation. The small signal is a leading-order calculation and is no sensitivity forecast.

## Numerical checks

Run python3 run.py. The program writes results.json with null p denoting the continuum. Random complex internal configurations at four periods test the exact link continuity identity, local gauge transformations and closed-loop invariance. Maximum continuity residual is below $10^{-10}$. Static radial shell quadrature at 4096 intervals reproduces the analytic potential at five radii to within $7\times10^{-12}$ relative. A finite-difference derivative of the constant-link energy agrees with the analytic current factor within $10^{-9}$. 

The 54 breathing calculations use classical RK4, locate the next amplitude maximum by bisection, resample a full period, compute its Fourier coefficient, and integrate the spatial Fourier transform by radial Simpson quadrature. Moving from 1024 to 4096 steps per period changes the reported nonzero powers by less than $10^{-8}$ relatively. The numerical and analytic normalized Gaussian transforms agree within the same relative tolerance. These checks validate the source and leading retarded-field calculation. They do not test the full interacting Maxwell–matter system.
