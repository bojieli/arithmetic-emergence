# When does the far field count all the energy?

Keep the rotating source and matter energy of the selfgravity experiment. Replace the static scalar gradient density with
$$
N^a |\nabla g|^2/(2\kappa),\qquad N=e^{-g}.
$$
Here a is a tunable dimensionless coefficient. The original model has a = 0. Use the field variable $y=2(1-e^{-ag/2})/a$ with y = g when a = 0. Its gradient energy is the ordinary quadratic $E_g=\int |\nabla y|^2/(2\kappa)$. Let ρ denote the weighted matter density including N, and M its integral. With asymptotic lapse one, stationarity gives
$$
-\Delta y=\kappa\rho/(1-ay/2),\qquad
M_{\rm active}=\int\rho/(1-ay/2).
$$
The second equation follows by integrating the first, defining active mass as the coefficient of $\kappa/(4\pi r)$ in y. This is also the leading coefficient in g. The identity follows directly since $1/(1-ay/2)=1+(ay/2)/(1-ay/2)$. Multiply the Poisson equation by y, integrate by parts and use decay. Then
$$
M_{\rm active}= M + a E_g,\qquad H=M+E_g.
$$
Thus for nonzero static gradient energy, equality of active mass and total Hamiltonian energy selects a = 1 within this family. This is an imposed equivalence criterion. No microscopic rule yet selects the family or the criterion. It leaves inertial response to motion, the spatial metric, radiation and the propagation of gravity undetermined.

The computation repeats the radial fixed-charge Newton solve, using a finite-volume inverse Laplacian in y with the same harmonic exterior condition. At finite spacing the definition differentiates edge energy with endpoint-averaged N. Each half edge contributes to its own endpoint's ρ. Discrete summation by parts with the exterior term gives the same identity. The numerical equality therefore checks the implementation of the identity, not its validity in nature. The static gradient law is evaluated in y coordinates. We have not simulated time-dependent stability of the modified family.

At coupling 0.1, radius ten and 500 shells, active mass divided by total energy is 0.936678, 0.966100, 1.000000, 1.040002 and 1.088921 for a = 0, 0.5, 1, 1.5 and 2. At a = 1 the total is 23.309335 and the scalar energy is 1.706727. Across 60 solves with three couplings and four grids the active-mass identity holds to absolute error below 10⁻⁹. The cases are dimensionless with no external fit. This model still keeps spatial rods fixed, so it does not repair the weak-field lensing failure.

Run python3 run.py. The selfgravity fixed-charge routine is included with the modified potential update. Both solvers share the matter discretization.
