# Can a charged clock supply its own field?

A localized stationary clock survives the move to an isolated electromagnetic system in this numerical model. The transverse magnetic force disappears. At the coupling used in round 34, two far-separated half-charge clocks have lower total energy than one clock. Stationarity alone gives insufficient evidence for a stable particle.

## Why magnetic bending disappears

Take one internal harmonic $r$ and retain its continuum contribution $C=1+(\pi r/6)^2$. Replace the prescribed connection with a dynamical Maxwell field of coupling $g^2$, using unit effective charge for each separate harmonic as in round 34. This changes the microscopic model. There is no imposed flux or external current. The winding is internal, and the spatial phase has no vortices.

In a smooth gauge with spatial phase removed, $j=-Af^2$ for amplitude $f$. Static Ampère's law gives $\nabla\times\mathbf B=-g^2Af^2$. Multiply by $A$ and integrate by parts with vanishing surface term to obtain
$$
\int (|\mathbf B|^2+g^2 f^2 |A|^2)\,d^3x=0.
$$
This rules out a self-supported magnetic field under these assumptions. Spatial vortices, nontrivial bundles or boundary currents require separate treatment. The retained harmonic shifts the rest frequency. Opposite windings give identical solutions. The flux of the original arithmetic connection is absent, and the sign-dependent trajectory of round 33 is lost.

## Stationary boundary problem

Use $u=f(s)e^{i\omega t}$, radius $s$, $D_t=\partial_t-i\Phi$, $v=\omega-\Phi$, electric field $E_s=v'$, and $\alpha=0.1$. The two equations in flat spacetime are
$$
-(s^2 f')'+s^2(C-2\alpha\log f-v^2)f=0,\qquad
(s^2v')'=g^2s^2 f^2v .
$$
Both radial derivatives vanish at zero. The scalar decays to zero, $\Phi(\infty)=0$, and the prescribed charge $Q=\int vf^2 d^3x$ fixes the asymptotic flux $s^2v'=g^2 Q/(4\pi)$. Outside the packet, $v=\omega-g^2Q/(4\pi s)$. Charge entails nonzero outward electric flux even without an applied field.

Fix $Q=\sqrt{C+3\alpha}(\pi/\alpha)^{3/2}$, the charge of the unit-peak ungauged Gaussian. Thus changing $r$ across the controls changes the reference charge too. A block tridiagonal Newton method continues positive solutions in coupling on radial finite-volume shells. The scalar is set to zero at the first ghost center. The electric field at the last face carries the specified charge. Match to the analytic Coulomb solution from the last cell center $s_b$ and include $g^2Q^2/(8\pi s_b)$ beyond that point.

Define $T,K,P,U_E$ as integrated densities $v^2f^2/2$, $f'^2/2$, $(C+\alpha-2\alpha\log f)f^2/2$, and $v'^2/(2g^2)$ respectively. Total energy is their sum. A localized static conserved stress has zero integrated spatial trace by integration by parts. Here this requires
$$
3T-K-3P+U_E=0.
$$

## Checks

Run `python3 run.py` to regenerate `results.json` using the standard library. For $r=1$, $g^2=0.1$, $Q=220.92693$, radius 24 and spacing 0.05, the energy is 317.46094. The scalar stress trace integrates to −19.17033 and the electric contribution is +19.17034, including 8.10026 from the exterior. The fractional imbalance is $3.21\times10^{-8}$. The maximum enclosed flux error divided by total charge is $1.21\times10^{-12}$ or less. The infinity frequency is 1.485601 and the central covariant phase rate is 1.267013. The peak amplitude 0.170 lies near radius 7 while the central amplitude is 0.130. The charge RMS radius is 9.487, compared with 3.873 for the ungauged Gaussian.

- Halving the spacing from 0.2 to 0.025 in three steps reduces successive energy changes from 0.0000531 to 0.0000133 to 0.00000332. At spacing 0.05 increasing the box radius from 24 to 32 changes energy by 0.00000186. Radius 16 biases the virial by 0.79%.
- The third harmonic is especially sensitive to truncation. Radius 24 gives a 1.21% virial discrepancy. Radii 40 and 56 agree in RMS radius to within 0.00001 near 25.186.
- Independent neighboring charge solves give $dE/dQ=\omega$ to within 0.00000060 at ±0.5% charge increments. The error falls about fourfold per halving.

## A test of stability

At fixed $r=1$ and fixed total charge, compare $E(Q)-2E(Q/2)$ with both solutions recomputed. The separated state has zero mutual interaction in the infinite-separation limit. At $g^2=0.1$ the gap is +6.16341. At 0.01 the gap is −3.75942. Bisection at radius 32 gives a crossing near 0.03086 for both spacings 0.1 and 0.05. This is an energy comparison for one channel along one solution branch. The stronger coupling rules out global energy minimization for the single packet. Evolution, a possible barrier to splitting, and other decay channels remain untested. No gravitational dynamics or quantization of the continuously varied charge is assumed.
