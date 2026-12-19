# Can a localized clock source its own gravitational redshift?

For the chosen weak scalar interaction, yes. The clock creates a spatial variation in rate. Recomputing its profile in the resulting field changes the source again. At coupling 0.001 the strongest tested clock has a rate ratio of 0.986108 after equilibration, compared with 0.986520 if its initial field is held fixed. Both compare with the flat equilibrium at the same charge. The distinction survives grid refinement.

## What we supply

Take the continuum limit of the logarithmic rotor of round 18 with $\alpha=0.1$, internal length 12 and one label $j=0,1,3$ per run. Write $C=1+(2\pi j/12)^2$. For the spherical base radius r the field is $f(r)e^{i\Omega t}$ times the internal character. Use units per internal length. With no self-interaction through gravity, $f=\exp(-\alpha r^2/2)$ and $\omega_0^2=C+3\alpha$. The initial charge is $Q=\omega_0(\pi/\alpha)^{3/2}$.

Introduce a separate scalar potential g with $N=e^{-g}$, fixed spatial lengths and $N\to1$ at infinity. We choose the same scalar energy law as the original model of round 8. This is a gravitational analogue with an assumed coupling and no Einstein field equations. All solutions are stationary in density. Each label sources its own field, so different rate ratios do not constitute a test of universality in a shared background.

## Coupled variational problem

Define $I=\int f^2/N\,d^3x$ and $U(f)=f^2(C+\alpha-\alpha\log f^2)$. Vary f and g together at fixed Q using
$$
H=\frac{Q^2}{2I}+\frac12\int N(|\nabla f|^2+U(f))\,d^3x+
\frac1{2\kappa}\int|\nabla g|^2\,d^3x .
$$
The frequency is $\Omega=Q/I$. The stationary equations are
$$
-\nabla\cdot(N\nabla f)+N(C-\alpha\log f^2)f=\Omega^2 f/N,
$$
$$
-\Delta g=\kappa \rho,\quad
\rho=\tfrac12[\Omega^2 f^2/N+N(|\nabla f|^2+U(f))].
$$
This source is the energy density of the rotating matter, including spatial gradients. Its dependence on the field is included in every iteration.

Two identities constrain the result. Multiplying the scalar equation by g gives $E_g=\frac12\int g\rho\,d^3x$. Differentiating the equilibrium energy with respect to Q at fixed coupling gives $dH/dQ=\Omega$ because both implicit variations vanish at stationarity. In particular, a small first-order field sourced by the unperturbed density lowers the total energy by its own gradient energy to leading order. The clock reads a derivative of the equilibrium energy. Its frequency need not be the central value of N times the flat frequency.

## Direct comparison

At $\kappa=0.001$ the j = 0, 1 and 3 ratios are 0.995404, 0.994423 and 0.986108. Their central lapse samples are 0.993483, 0.992083 and 0.979916. For j = 3, the root-mean-square charge radius changes from approximately 3.873 to 3.563 and the total energy decreases from 672.190 to 667.582. The scalar gradient energy is 4.737. The asymptotic coefficient of $\kappa/(4\pi r)$ is only the integrated matter energy, about 662.845. Thus this scalar law still fails to count all its energy as an active gravitational source.

For the one-way control we solve the Poisson equation once from the flat clock and relax f at the fixed resulting g. The j = 3 shift in the ratio due to further feedback has magnitude $3.95\times10^{-8}$ at coupling 0.00001, $3.97\times10^{-6}$ at 0.0001 and $4.12\times10^{-4}$ at 0.001. This is consistent with a second-order correction at weak coupling. The results field named one_way records this relaxed comparison. The separate control record evaluates the unchanged flat profile in the first field for the leading binding-energy estimate.

## Checks and limitations

Run python3 run.py. The standalone solver adapts the round 8 fixed-charge solver to the new logarithmic coefficient and internal rest term. It uses shell volumes, neighbor gradients with endpoint-averaged lapse, radial Poisson inversion with a harmonic exterior, and alternating Newton updates of f and field updates of g. The interior matter field is regular at zero and approximated as vanishing beyond the last shell. Four grids per label and coupling give 36 equilibria. Increasing radial resolution from 120 to 240 to 480 cells at radius 24 reduced the largest successive change in the rate ratio from $1.52\times10^{-5}$ to $3.77\times10^{-6}$. Enlarging the radius to 32 at spacing 0.05 changed the ratios by less than $4.5\times10^{-10}$.

At radius 32 we solved additional equilibria at relative charge perturbations of ±0.0001. Centered energy differences reproduced the frequencies to relative error below $7\times10^{-11}$. The discretized fixed-charge Hessian has positive lowest eigenvalue in the radial amplitude and potential variables for the nine largest-domain cases. The code checks this by counting negative pivots of a bordered matrix and comparing quadratic forms with finite energy differences. This local radial check does not establish nonlinear time stability, stability to other harmonics, radiation or motion of a self-gravitating clock. A repeat run reproduced results.json byte-for-byte.
