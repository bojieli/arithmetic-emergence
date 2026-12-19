# Can a mobile vortex ring survive a second-order time equation?

For the same radius-five ring released from rest, the winding disappeared at the first sampled times 3.75 and 11.00 for b = 0 and −1. At b = −4 a single closed loop survived all 321 observations through time 80. Its center advanced 12.870 lattice units and its moving tube contained 69.63 percent of the total energy at arrival. This is a finite-time comparison with one initial profile.

## What changed

Take the same unit-spacing six-neighbor graph with central period 12 and the same on-site potential as in the earlier vortex experiment. Work in the exact sector independent of the central residue. It reduces to a three-dimensional Cartesian lattice. The new equation is
$$
\psi_{tt}+i b\psi_t=\Delta\psi-(|\psi|^2-1)\psi .
$$
Comparisons use the same time coordinate. For b = −4 an additional run uses four times the previous first-order simulation duration. Ignoring the second time derivative for motions slow on the scale set by b gives the original first-order equation in time t/4. The measured displacement 12.870 at time 80 is within 0.43 percent of the earlier 12.816 at time 20. The first-order estimate does not impose a trajectory on the new integrator.

The gyroscopic term does no work. Summing over sites i and undirected edges ij, the exact energy and background-subtracted charge are
$$
H=\sum_i\left(|\dot\psi_i|^2+\frac12(|\psi_i|^2-1)^2\right)+\sum_{ij}|\psi_i-\psi_j|^2 ,
$$
$$
Q=\sum_i\left[\operatorname{Im}(\bar\psi_i\dot\psi_i)+\frac b2(|\psi_i|^2-1)\right].
$$
Time differentiation cancels the potential and bond terms in H. The remaining term is proportional to the real part of $i b|\dot\psi_i|^2$, which vanishes. In Q the bond contributions cancel in pairs, while the time derivative of the density term cancels the gyroscopic force. Different b values therefore hold initial energy fixed at the same launch velocity but change charge.

## Preparation and tracking

Use an open cube, normally 48 sites on each side. Let r be distance to the W axis and $D^2=(r-5)^2+w^2$. At half-integer sites use modulus $D/\sqrt{1.8+D^2}$ and phase half the oriented solid angle of a 64-sided polygon in the w = 0 plane, exactly as in round 12. For reversed circulation negate this phase. Set the initial velocity either to zero or to $-0.25(\psi_{w+1}-\psi_{w-1})/2$. The latter approximates translating the initial profile, without a dynamical constraint on its subsequent speed. No rotational symmetry is imposed in the update.

Integrate field and velocity together by classical fourth-order Runge–Kutta. Every quarter time unit count the signed windings on elementary square faces. Count one loop when all pierced faces form a connected dual graph of degree two with equal edge and vertex counts and unit signed flux through a half-plane. The mean radius and axial coordinate of the face centers define a circle. The fitted tube includes sites within distance three of it. Split each bond's energy equally between endpoints. Refine the axial marker using weights $\max(0,1-|\psi|^2)^2$ inside the tube. For samples without a loop, fitted positions and tube energies are placeholders. The original tube centered at w = 0 and radius five remains defined throughout.

## Observations

| b | Initial translation speed | First sample without winding | Last sampled winding through time 20 |
|---|---|---|---|
| 0 | 0 | 3.75 | 8.25 |
| 0 | 0.25 | 4.00 | 9.00 |
| −1 | 0 | 11.00 | 11.25 |
| −1 | 0.25 | 15.75 | 15.50 |
| −4 | 0 | None | 20.00 |
| −4 | 0.25 | None | 20.00 |

At b = 0 the ring briefly reappears with opposite winding, from time 6.25 to 8.25 at zero initial velocity and from 6.5 to 9 at the other launch. At b = −1 and zero initial velocity it reappears for one sample at 11.25. At b = −4 the two launches advance 3.194 and 3.152 units through time 20. Reversing the circulation of the zero-velocity launch reverses the displacement. Reflection symmetry predicts this sign change.

Extending the b = −4 zero-velocity case to time 80 gives a final fitted radius 4.407. The tube contains at least 65.98 percent of energy throughout and the original tube contains 0.157 percent at the last sample. Halving the step from 1/16 to 1/32 changes the final displacement by 0.000283 or less. At the coarser step, increasing the side from 48 to 60 changes displacement by 0.00192 and final tube fraction by 0.00214 or less. Across all runs the maximum sampled relative energy drift stays below 0.000080. In the extended finer run it is below 0.00000251 with absolute charge change below 0.000116 on initial charge 2526.99. The short-run first-loss samples agree between step sizes. These observations do not establish long-term persistence, stability against non-neutral disturbances or simultaneous successful transport for every launch.

## Relation to relativistic clocks

For a mode of negative graph Laplacian eigenvalue K, linearizing around the uniform state gives
$$
(K+2-\omega^2)(K-\omega^2)-b^2\omega^2=0 .
$$
At small K the gapless phase mode has speed $\sqrt{2/(2+b^2)}$ in lattice units, while the spatially constant amplitude mode has frequency $\sqrt{2+b^2}$. At b = 0 both branches obey the same relativistic dispersion in the long-wavelength limit. At b = −4 the phase speed drops to 1/3. A traveling vortex alone cannot establish a common relativistic clock law.

One can also substitute $\psi=e^{-ibt/2}\phi$. Then $\phi_{tt}=\Delta\phi-(|\phi|^2-1+b^2/4)\phi$, with the original uniform background now rotating. The difference in phase speed can thus be viewed as a property of perturbations about a charged background. The survival comparison does not establish a general conflict between relativistic microscopic equations and moving localized solutions.

Run python3 run.py alongside ring.cpp with a C++17 compiler. Labels b and speed indicate the gyroscopic coefficient and initial approximate translation speed. The recorded charge is background-subtracted. Individual loop checks refer to the recorded samples only.
