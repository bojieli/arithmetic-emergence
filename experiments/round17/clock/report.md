# Can two different soliton clocks recover time dilation without prescribing their frequencies?

Two parameter choices give different rest frequencies and similar relative rates at comparable measured velocities. On the finer mesh the ratios of moving to resting frequency were within 0.002 of the special-relativistic prediction for the four tested launches. This tests two members of the same theory family. Changing a potential coefficient changes the theory, so these are separate examples. Coexistence of two clock species in one field remains open.

## A size perturbation without an assigned period

Use the axial unit four-vector Skyrme evolution of round 16, replacing the potential coefficient 4 by $\mu^2$, for μ = 2 and 3. Solve only for the static hedgehog by midpoint energy minimization with radial step 1/160 and outer radius 32. Its rest energies are 97.26363 and 109.38549. No eigenmode, target frequency or periodic forcing enters either the initial data or the evolution.

Expand or compress the equilibrium radius by 2.5 percent. With signed change a, nominal speed V = 0 or 0.6, $\gamma=(1-V^2)^{-1/2}$, $z'=\gamma(z+10V)$ and $r=\sqrt{\rho^2+z'^2}$, form $f=f_0(r/(1+a))$. Initially set $n=(\cos f,\sin f\,\rho/r,\sin f\,z'/r)$ and $n_t=-\gamma V\partial_{z'}n$. This supplies a translation and the usual initial Lorentz contraction. It allows oscillations and radiation to emerge from an out-of-equilibrium configuration. Then independently evolve the full nonlinear axial field for 20 time units. No trajectory is imposed after launch.

The code tracks the centroid of the signed degree integral with centered fourth-order spatial derivatives. Estimate speed by the slope of a linear least-squares fit to this center over the entire trajectory. The measured slope differs from the nominal speed. In particular, expanded and compressed launches have different energy and momentum. At each recorded time read the first field component at transverse radius 0.5 in the plane of the measured center. The rest and moving runs of a given sign are analyzed separately.

## Frequency estimate

Use 16 readings per time unit. In each window subtract the Hann-weighted mean, apply a Hann taper, and maximize the squared Fourier amplitude over angular frequencies from 0.4 to 6 on an initial grid of step 0.04 followed by local interval refinement. The window from time 4 to 20 discounts early transients while retaining several cycles. Also repeat with starts at 0 and 8. This extracts one dominant frequency. The displayed digits compare deterministic runs and do not quantify uncertainty in a long-time rate.

| μ | Preparation | Measured speed | Rest angular frequency | Moving/rest ratio | Predicted ratio |
|---|---|---|---|---|---|
| 2 | Expanded | 0.59313 | 1.84947 | 0.80336 | 0.80511 |
| 2 | Compressed | 0.60633 | 1.84957 | 0.79324 | 0.79522 |
| 3 | Expanded | 0.59228 | 2.36518 | 0.80409 | 0.80574 |
| 3 | Compressed | 0.60682 | 2.36513 | 0.79295 | 0.79484 |

The prediction is $\sqrt{1-v^2}$ using measured speed v. These are individual readings at spacing 1/12, time step 1/64. All four estimates in this window lie below the prediction. Changing the start to 8 makes the four errors positive. The largest absolute difference across these windows on the finer mesh stays below 0.002. This sensitivity limits claims about agreement more precise than a few parts per thousand. The paired diagnostic in the data file uses half the difference of the opposite launches and the average of their speeds. It mixes two distinct trajectories, so it is secondary.

## Numerical limits

At spacing 1/8, step 1/48 and the same box, the time 4–20 absolute errors ranged from 0.00298 to 0.00443. Halving the step at this spacing shifted the four measured rate ratios by less than 0.000051. Enlarging the radius and axial half-width from 8 and 13 to 10 and 16 shifted them by less than 0.000017. The largest relative energy drift on the finer mesh was 0.000375 or less and the largest absolute departure of the degree integral from unity was 0.00293 or less. Coarser μ = 3 runs reached about 0.00474 relative energy drift. Only axisymmetric deviations are allowed. The simulation incorporates a Lorentz-invariant continuum model from the outset. Agreement checks whether the emergent oscillation is readable while the object travels in this model.

Run python3 run.py alongside radial.py and evolve.cpp with a C++17 compiler. It computes both static profiles and 32 independent trajectories. The diagnostic outputs include complete centroid and clock traces.
