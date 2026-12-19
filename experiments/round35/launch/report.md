# Does correcting the launch prevent reversal of the neutral clock?

At target speed 0.15 the corrected pair advanced 14.3487 in 96 time units, close to the target 14.4. Its ordinary launch gave 12.3886. At target speed 0.4, both launches turned back. We can exclude exact traveling solutions in the fast Gaussian family tested here. Other field shapes and interactions remain open.

## Same evolution, new preparation

Use the coupled logarithmic fields of round 34 with opposite internal harmonics ±1, $B=\pi/6$, $p=12/h^2$, $\alpha=0.1$ and $\kappa=16$. The fields are exchanged by reflection across the X axis. For the positive component the axial W Gaussian has been factored out and the continuous XY equation is
$$
u_{tt}=[\partial_x^2+(\partial_y+iBx)^2]u
-[M-\alpha\log s_++\kappa\log(s_+/\bar s)]u ,
$$
where $s_+=|u(x,y)|^2$, $\bar s=[s_+(x,y)+s_+(x,-y)]/2$ and $M=1+\alpha+4\sin^2(\pi/p)/h^4$. The numerical dynamics use the same nearest-neighbor magnetic links and leapfrog as round 34. Only the initial conditions change.

Let $\xi=x-vt$ and try
$$
u=a\exp[-(A\xi^2+D(y-d)^2)/2]
\exp[iFt-iqx-icxy-iv(B-c)ty].
$$
Here A,D are positive inverse squared width parameters, d is the component displacement, c the phase shear and a the peak amplitude. The other component is its y reflection. The term proportional to ty allows the moving phase to follow the magnetic connection. At time zero the velocity is $[vAx+i(F-v(B-c)y)]u$. The ordinary launch instead uses $A=\beta/(1-v^2)$, $D=\beta$, $c=B/2$, $d=0$, $F=\sqrt{M+2\beta}/\sqrt{1-v^2}$ and $q=vF$, with $\beta=(\alpha+\sqrt{\alpha^2+B^2})/2$, unit peak and no y-dependent temporal phase.

## Matching the local field equation

Write $t_*=v^2$, $s=1-t_*$, $L=B-c$ and $z=D/A$. The imaginary coefficients and axial quadratic term require
$$
L=B/(s+z),\qquad A=(\alpha+\sqrt{\alpha^2+4sL^2})/(2s),
\qquad q=vF-Lzd .
$$
The real constant and linear y terms fix
$$
d/F=\frac{-vB}{D(D-\alpha+\kappa)-Lzc},\qquad
F^2-q^2=M-\alpha\log a^2+A+D-(D^2-\alpha D)d^2.
$$
The exact coupling contains $\log(s_+/\bar s)=2Ddy-\log\cosh(2Ddy)$. The coefficient of the remaining real residual at order $y^2$ is
$$
P=D^2-\alpha D-c^2+t_* L^2+2\kappa D^2d^2 .
$$
We search z from 0.1 through 1.2 in steps of 0.001. Where a root exists we refine the larger detected root by bisection. Otherwise we refine the smallest sampled value of P/D locally. The root matches only through quadratic order. The $\log\cosh$ term generally leaves higher-order errors. We impose no constraint on the field shape after launching.

### Why the fast Gaussian cannot be exact

The previous identities give
$$
P/A = t_* A(s+z)^2+\alpha[z^2-(1+2t_*)z-t_* s]+2\kappa D^2d^2/A.
$$
Since $A\ge B/[\sqrt s(s+z)]$ and $\kappa\ge0$, a lower bound is
$$
\alpha z^2 + [t_* B/\sqrt s-\alpha(1+2t_*)]z+t_*(B\sqrt s-\alpha s).
$$
At v = 0.4 the minimum over all real z exceeds 0.05922. Even matching the quadratic term is impossible for this ansatz. The obstruction does not depend on the amplitude or compact mass. It concerns exact traveling Gaussians on a continuous base with the stated phase pattern. Numerical turning of more general profiles is a separate observation.

## Transport and controls

The reported X is the centroid of the positive phase charge, equal to the pair's center by reflection. The width is the RMS intensity radius about one component's own centroid. The clock reads half the unwrapped phase of the spatial sum of $u_+u_-\exp[2iq(x-X)]$. Coherence is the magnitude of that sum divided by integrated intensity of one component, and uses the known launch slope. The pulse peak amplitude is one except in the equal-charge controls.

* At spacing 1/4 and target 0.15, the corrected trajectory advanced at every half-unit sample to time 96. Its RMS radius changed from 1.8182 to 1.8140 and its minimum coherence exceeded 0.99979. The maximum charge-center separation was 0.187. Its clock rate divided by the continuum rest frequency was 0.98517 versus a point estimate of 0.98877 from the sampled center speed. Good transport need not give an exact point clock.
* At target 0.17 the corrected center reached 8.1557 in time 48 against 8.16 intended, compared with 6.7481 for the ordinary launch. At target 0.20 it reached only 8.0322 against 9.60 intended, and the radius grew from 1.902 to 2.786.
* At target 0.4 the corrected center reached a maximum of 5.0244 near time 20.5 and retreated to 3.2768 by time 48. The ordinary launch reached 4.7585 near time 23 and ended at 3.2997. Both radii exceeded five units and the coherence became low. These finite runs do not establish a critical speed.

Equal peak amplitudes give different integrated charges. We repeated two corrected launches at spacing 1/4, adjusting a and resolving the local equations until the initial integrated phase charge matched the ordinary control within one part per million. The amplitude was 0.98080 at target 0.15 and 1.02083 at target 0.4. Final X at time 48 was 7.17457 and 3.27336 respectively, close to the unit-peak corrected values 7.17460 and 3.27681. Total energies and initial momenta were not independently matched.

## Numerical checks

Run python3 run.py with a C++17 compiler. At time 24 the corrected 0.15 displacement changed from 3.58661 to 3.60026 as h fell from 1/4 to 1/8. For the fast launch both spacings gave reversal by time 24. Halving the time step from h/6 to h/12 on the middle grid at target 0.4 changed the corrected time-48 displacement by 0.00228. Default half-boxes are 18, 26 and 32 at final times 24, 48 and 96. Across 23 runs the largest relative sampled energy and charge drifts were below 0.000036 and $2.6\times10^{-14}$. The simulation imposes reflection symmetry, one internal harmonic per field, and a fixed longitudinal Gaussian. It leaves open arbitrary three-dimensional perturbations and long-time stability.
