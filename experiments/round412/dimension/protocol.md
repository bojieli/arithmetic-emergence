# Round 412: is d=3 selected for bound matter under the same local rule?

Written before any run of this round.

## Question
The model takes three spatial axes as input. Hold the per-link rule fixed (R372 cell, R406 revised counter rule,
smooth limit of R404) and change only the number d of commuting spatial axes in the Laplacian. For which d do
(a) an isolated lump have a static scalar field of finite energy, (b) self-bound rotating lumps exist below the free
threshold at arbitrarily small charge, (c) those lumps pass linear stability, (d) two lumps have stable bound orbits,
(e) lumps persist in direct evolution? This is a selection argument conditional on the rule, not a derivation of d.

## Equations (reduced sector of R406/lift, unchanged)
X = Y + sqrt2 Re(psi exp(4 pi i z/5)); Y five real x-cell components, psi five complex ones; y,w residues uniform.
B=M(0), C=M(2), D=M(4), M(k)=(diag(4-2cos(2 pi k x/5))-U-U')/8, a=(Y^2+|psi|^2)/2, brackets = mean over x.
V = <a B a>/2 + <conj(Y psi) C (Y psi)>/2 + <conj(psi^2) D psi^2>/16.
Y_tt = Lap_d Y - [Y Ba + Re(conj(psi) C(Y psi))];  psi_tt = Lap_d psi - [psi Ba + Y C(Y psi) + conj(psi) D(psi^2)/4].
Rotating ansatz psi = u(r) exp(-i w t): radial Laplacian f'' + (d-1) f'/r. Charge J = w * int <u^2> d^dx.
Free threshold m = sqrt(min eig C) = 0.415627 (pattern-two gap; same cell matrix for every d).
d=1 is a formal continuation: the twisted step needs two lattice axes, so the lattice rule exists only for d>=2.
The conformal-metric rewriting of R404 holds only for d=3 (quartic V); other d use the field equations directly.

## Tests
1. Stationary lumps. Cell-centred radial finite-volume discretisation of E = int <Y'^2+u'^2>/2 + V + J^2/(2 int<u^2>);
   damped Newton at fixed J (or fixed w). Exterior: for d>=3 the harmonic tail energy S_{d-1}(d-2)R^(d-2)(1-Y_R)^2/2;
   for d<=2 Dirichlet Y(R)=1 and the box radius R is reported as a parameter (no infinite-volume limit is assumed).
   Report E/(mJ), rms radius, Y(0), w, versus J, for d=1,2,3,4,5 and fractional d between 3 and 4 as a continuation check.
   Control: d=3 must reproduce R406 (b=1: J=38.3958, E=15.70235; b=1.2: J=44.4771, E=18.07553).
   Convergence: halve h, change R.
2. Linear stability. (i) slope dJ/dw along each branch; (ii) full quadratic eigenproblem in the rotating frame
   (Y, Re, Im perturbations with the Coriolis term), angular index l=0,1,2 with barrier l(l+d-2)/r^2. Unstable = eigenvalue with
   positive real part that survives h and R changes. Not covered: y-dependent cell directions (R406 found one at b>=1.6 in d=3).
3. Infrared test for d<=2 and collapse test for d>=4 by radial time evolution of all 15 fields from a packet in vacuum
   Y=1 with no initial scalar field: record Y(0,t), core frequency, charge inside a fixed radius.
4. Orbits. Point-particle Lagrangian L = -M rho(r) sqrt(1-v^2) with rho harmonic in d dimensions,
   rho = 1 - A/r^(d-2) (log for d=2, linear for d=1). Circular orbits and the sign of the radial restoring term, exactly, not
   only in the Newtonian limit. Check against numerical integration of orbits.
5. Dimension-variable full-grid field simulations on GPUs (d=2,3,4, matched charge and energy density).

## Predictions fixed now (classical reasoning; each may fail)
P1. Weak-binding scaling: localisation cost ~ J/R^2, gain ~ J^2/R^(d-2). d=3: bound for all J, 1-E/(mJ) ~ J^2.
    d=4: no bound lump below a critical charge J_c (scale-free balance); d=5: none at small J.
P2. d<=2: no static finite-energy exterior; in vacuum the core Y(0) drifts (linearly in t for d=1, ~log t for d=2), so no
    stationary lump in infinite vacuum, although a box-confined one exists for every J.
P3. d>=4 above threshold: Newtonian collapse; whether the full equations halt it (the charged mass is m*Y and cannot go
    below zero) is NOT predicted; measure it.
P4. Orbits: Newtonian argument gives stable circular orbits only for d<=3. The exact rho^2 = (1-A/r^(d-2))^2 has a second
    order repulsive term; whether that restores stable orbits for d>=4 is to be computed, not assumed.

## Decision
d=3 is "singled out" only if it is the unique d passing (a)-(d). If d=2 (log confinement) or d>=4 (relativistic compact
branch, second-order orbit stabilisation) also pass some tests, the table says so.
What would falsify the selection claim: a small-charge stable lump with finite static field energy and stable weak-field
orbits in some d other than 3 under this rule; or failure of the d=3 lumps themselves (e.g. the y-direction instability
extending to all charges).
