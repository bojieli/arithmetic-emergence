# Which spatial dimensions permit restoring circular orbits?

In a cold, isotropic test-particle model with force magnitude proportional to $R^{1-d}$, small radial disturbances oscillate in dimensions two and three. In four dimensions a radial push produces steady drift. In five it causes exponential departure near the circular solution. The measured force from round 110 is consistent with this threshold, with important changes near compact dimensions and finite boxes.

**These are effective trajectories.** The source strength used in the measured three-dimensional example would give a wave much longer than its putative orbit. We have no direct demonstration of a wave packet following such an orbit.

## Derivation

Let inward acceleration be $a(R)>0$ and write $s=-d\log a/d\log R$. With angular momentum per unit inertial mass ℓ held fixed, the radial equation is

$$
\ddot R=ℓ^2/R^3-a(R).
$$

At circular balance $ℓ^2=R^3a(R)$ and $Ω^2=a(R)/R$. Linearizing in a small radial displacement gives the squared radial oscillation frequency $κ^2=(3-s)Ω^2$. Thus an unscreened force with s = d−1 requires d below four for positive restoring stiffness. This tests radial stability only. It says nothing about decay through radiation or stability of an underlying source.

For exactly d = 4 and a pure inverse-cube force, the centrifugal and force terms cancel at **all** radii for the tuned ℓ. A small radial velocity therefore persists. If one additionally requires finite field gradient energy at large radius, the integral scales as $\int^∞ R^{1-d}dR$, finite only for d above two. The two assumptions then single out three extended dimensions. Neither assumption derives dimensionality from the graph.

## Local force slopes and finite geometry

We extended [round 110's heat sum](../../round110/flux/heat.cpp) to measure forces around radii 160, 320 and 640 lattice sites. The source is an imposed compensated point with matched temporal profile. We treat the measured axial force as a radial law locally. Full rotational symmetry away from the measured axis is a further assumption.

Use centered logarithmic differences in R with steps 5 and 10 and combine them by fourth-order Richardson extrapolation. A step-one check probes short-scale variations. The following values use 24,000 sites in each long direction and 24 log-time subdivisions per unit.

| Spatial model | s at 160 | s at 320 | s at 640 |
|---|---:|---:|---:|
| 2 extended | 1.00058 | 1.00121 | 1.00451 |
| 3 extended | 2.00141 | 2.00041 | 2.00034 |
| 4 extended | 3.00378 | 3.00101 | 3.00026 |
| 5 extended | 4.00795 | 4.00209 | 4.00052 |
| 4 with compact length 100 | 2.01072 | 2.00042 | 2.00034 |
| 4 with compact length 400 | 2.86328 | 2.31625 | 2.00907 |
| 4 with compact length 1600 | 3.00294 | 2.98866 | 2.85986 |
| 4 with uniform source along compact cycle | 2.00141 | 2.00041 | 2.00034 |
| 3 with detuning 0.001 | 2.50723 | 3.34751 | 5.22979 |

At radius 160 with compact length 1600 the original doubling slope was 2.99784, suggesting stability. The local slope 3.00294 gives the opposite sign, also recovered by the step-one check at 3.00113. An average over a factor of two can straddle the transition. A source uniform along the fourth cycle removes that direction from the measured exponent. Even a three-dimensional model loses restoring stiffness at sufficient screening.

For four extended dimensions the slope at 640 was 3.00308, 3.00042 and 3.00026 as the box grew from 6,000 to 12,000 to 24,000. The small excess over three depends on finite scale. We retain the marginal classification for the ideal infinite unscreened law. The calculation uses the R110 residual detuning and cannot establish its asymptotic behavior by extrapolation.

## Effective trajectory controls

Set nominal circular radius, speed and period divided by $2π$ to one. Launch at (1,0) with velocity (ε,1) for ε equal to 0 and ±0.001. Integrate by classical fourth-order Runge–Kutta for two nominal revolutions or until radius leaves [0.5,2]. For each local measured slope use a power law with that slope throughout the integration. Trajectories far from radius one therefore illustrate a local extrapolation.

For two and three ideal dimensions the kicks kept radii within 0.00071 and 0.00101 of one respectively. In four dimensions the final radial changes were ±0.0125664, agreeing with $±0.001(4π)$. Both kicks in five dimensions crossed the stopping limits before the second revolution. An unperturbed unstable numerical circle can temporarily look stable.

The [round 107 dispersion](../../round107/lapse/report.md) gives slightly different acceleration coefficients at rest along transverse X and axial W. We used only the static low-momentum coefficients. Normalize their mean to one. For harmonics one and two their half-difference divided by the mean is δ = 0.0033882 and 0.0021699. The anisotropic diagnostic uses

$$
(\ddot X,\ddot W)=-R^{-(s+1)}((1-δ)X,(1+δ)W).
$$

This equation is the leading constant inverse-mass approximation. It has no general conservation of ordinary angular momentum. Its nominal circular initial conditions need not lie on a periodic orbit. In three dimensions the first-harmonic trajectory without a radial kick stayed between 0.98877 and 1.00066 over two revolutions. In four dimensions it reached 0.68460, and the second harmonic reached 0.81338. This is sensitivity to anisotropy and initialization, without proof about every possible periodic orbit.

The longitudinal acceleration reversal at speed 0.68 in round 108 cannot be inserted as a radial force coefficient. Along a circle the force is transverse to velocity. Even in an isotropic continuation of the local Hamiltonian $H=ω(p)+B(p)Φ(R)$ at a radius with Φ = 0, the radial stability ratio changes to

$$
κ^2/Ω^2=2-s+pω''/ω'-2pB'/B.
$$

This follows by taking the radial second derivative at fixed angular momentum, with $p=ℓ/R$ at zero radial momentum and $BΦ'=pω'/R$. It approaches the cold result near a quadratic band minimum with a smooth nonzero shift. The actual anisotropic lattice has no established isotropic continuation at high momentum.

## Can the wave realize these orbits?

For the unit point source at radius 160 in three dimensions, use the original spacing h = 0.2, coupling γ = 0.001 and axial response coefficient A. Circular balance gives $v^2=γ A R F(R)$ with R in sites and F the per-site gradient. The cold dispersion gives $p\simeq v(-B)/(γ A)$. For the two harmonics the dimensionless products $phR$ are 0.00208 and 0.00241. A short-wavelength ray approximation would require this quantity to be much larger than one. No such scale separation is present.

At fixed source strength in the ideal unscreened law $pR$ scales as $R^{(4-d)/2}$. It improves with distance only below four dimensions. A naive three-dimensional extrapolation for harmonic one would require roughly 37 million sites in radius merely to reach one. Such an extrapolation ignores finite-volume and detuning effects well beyond the tested range.

## Replay and numerical limits

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py` with Python 3 and C++17. The folder includes the R107 lapse data and the R110 flux outputs for comparison. The heat sum uses long double where the compiler supports it and omits times below R/200 to suppress short-time cancellation. Recomputed forces differ from archived values by at most 0.13% across all boxes and cases.

The initial step-halving check exceeded the 0.0001 radial tolerance for the strongly screened, unperturbed unstable orbit at 640. Its discrepancy was 0.0436. Refinement to 8,192 steps per nominal revolution reduced it to 0.000012. Both results are recorded. Other trajectories met the tolerance with 512 versus 1,024 steps. A clean repeat reproduced results.json byte for byte.
