# Do ring transport and phase timing agree on a finer lattice?

Both tests use the same gyroscopic field equation and parameter choices. They use distinct preparations. The ring has no internal coordinate dependence. The phase clock uses the first nontrivial internal harmonic of a weak disturbance. We keep the physical area per full cycle $p h^2=12$ fixed. A change in h changes the microscopic graph, spacing and coupling. These two spacings are a sensitivity check.

| Spacing h | Period p | b | First sampled absence of winding | Phase rate at 60% of acoustic speed |
|---|---|---|---|---|
| 1 | 12 | 0 | 3.75 | 0.794121 |
| 0.5 | 48 | 0 | 4.00 | 0.798600 |
| 1 | 12 | −4 | None through 8 | 0.861044 |
| 0.5 | 48 | −4 | None through 8 | 0.864160 |

The relativistic reference rate is 0.8. The b = 0 clock approaches this value as the grid is refined. The b = −4 clock moves slightly farther away. The two choices exchange advantages for these particular probes. This comparison cannot exclude alternative initial states or different clock observables.

## Matched lengths and times

Solve $\psi_{tt}+ib\psi_t=\Delta_h\psi-(|\psi|^2-1)\psi$ in the exact neutral sector with $\Delta_h$ equal to the six-neighbor difference sum divided by $h^2$. Use open boundaries in cubes of physical side 32, with 32 or 64 cells per side. At h = 0.5 the 80-cell control has physical side 40. The central period cancels from the neutral sector. It remains essential to the non-neutral clock calculation.

Use the same radius-five solid-angle ring as in the rings study. Scale all radii, modulus profile lengths, the polygon used for initialization and the tracking tube in physical coordinates. Set all initial velocities to zero. Scale bond energies by $h^{-2}$ and total energy and charge by the cell volume. Use fourth-order Runge–Kutta at step 1/32 and sample every 0.25 through time 8. Measure elementary face winding, connected loops, and the weighted center exactly as in rings, with all coordinates in physical units. The cube-grid field is evolved without rotational reduction.

With b = 0, at both spacings the original loop disappears and a smaller loop of opposite circulation first appears at time 6.25. With b = −4 a single loop survives all 33 samples. At h = 1 the axial displacement is 1.2012 and 70.96 percent of energy lies in the tube at time 8. At h = 0.5 the displacement is 1.2964, radius 4.699 and tube fraction 70.08 percent. The displacement changes by about eight percent. Over this short interval the initial and final tubes overlap, so tube energy alone cannot establish transport over many radii.

At h = 0.5 doubling the box volume approximately (side 40 instead of 32) leaves the displacement unchanged at recorded precision and reduces the tube fraction to 69.83 percent. Halving the time step on the side-32 box changes displacement by less than 0.00000002 and the tube fraction by less than 0.0000001. The observed first-loss times remain unchanged under both controls. The maximum sampled relative energy drift is below 0.00000028 across all eight runs.

## Independent calculation of the clock

Repeat the lower-branch harmonic-one calculation from the shared-clock study. Use positive power iteration on $8I-L$, where the planar dimensionless operator is $(Lf)_j=(4-2\cos(2\pi j/p))f_j-f_{j+1}-f_{j-1}$ with periodic indices. This determines the lowest eigenvalue λ. The maximum componentwise residual is below $10^{-13}$. For axial wavenumber q use $K=(\lambda+4\sin^2(qh/2))/h^2$. The frequency is the smaller positive root of
$$
(K-\omega^2)(K+2-\omega^2)-b^2\omega^2=0.
$$
Locate the first positive q where the group velocity equals $v=0.6/\sqrt{1+b^2/2}$ by a scan followed by bisection using a centered numerical derivative at spacing 0.00001. The comoving phase rate is $(\omega(q)-vq)/\omega(0)$. These four independently calculated ratios agree with the corresponding shared-clock entries to better than $10^{-12}$. The rate is a linear dispersion estimate. No clock travels inside the ring in this experiment.

Run python3 run.py with ring.cpp and a C++17 compiler. All eight ring trajectories and four clock ratios reproduced byte-for-byte on a second run.
