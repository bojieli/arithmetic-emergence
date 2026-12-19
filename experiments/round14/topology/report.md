# A finite mass from a unit winding and an extra gradient cost

The standard continuum Skyrme hedgehog gives a localized, finite-energy candidate in a relativistic model. With the normalization below our finest radial estimate gives rest energy 72.9241 and radius 0.87628 enclosing half the degree. Removing the fourth-order gradient cost leaves a shrinking path of arbitrarily small energy at fixed degree. Simple coarse Cartesian differences can also miss the continuum protection.

## Model change

Take a unit real four-vector n on ordinary three-dimensional space, approaching a fixed value at infinity. This is an added target sphere and interaction. It embeds in a neutral sector independent of the extra graph residue in the continuum limit. The earlier complex field and arithmetic relation do not imply these choices. Use metric signature (+,−,−,−) and
$$
\mathcal L=\tfrac12\partial_\mu n\cdot\partial^\mu n
-\tfrac\kappa4(\partial_\mu n\wedge\partial_\nu n)\cdot
(\partial^\mu n\wedge\partial^\nu n).
$$
The squared wedge is the product of squared lengths minus the squared inner product. The gradient interaction is fourth order in first derivatives. The equations are second order in time. This is the established Skyrme construction, see Manton and Sutcliffe, [Topological Solitons](https://doi.org/10.1017/CBO9780511617034), chapter 9. Our normalization divides by $6\pi^2$ at unit coupling to recover the usual dimensionless mass near 1.232.

Set $n=(\cos f,\hat x\sin f)$ with $f(0)=\pi$ and $f(\infty)=0$. The radial and two tangential strain magnitudes are $|f'|,|\sin f|/r,|\sin f|/r$. Thus
$$
E=4\pi\int_0^\infty\left[\tfrac12 r^2 f'^2+\sin^2 f+
\kappa\left(\sin^2 f\, f'^2+\tfrac{\sin^4 f}{2r^2}\right)\right]dr .
$$
The oriented degree $B=-(2/\pi)\int f'\sin^2 f\,dr=1$ follows from the endpoints. At any point the energy density is one half the sum over cyclic permutations of $s_1^2+\kappa s_2^2 s_3^2$ for the three strain singular values. The arithmetic-geometric mean inequality bounds this below by $3\sqrt\kappa\,s_1 s_2 s_3$. Integration gives $E\ge6\pi^2\sqrt\kappa|B|$ for smooth fields with the fixed boundary.

## A collapse control with an exact answer

Write E₂ and E₄ for the two derivative orders. Under $f(r)\mapsto f(r/\lambda)$ the energy becomes $\lambda E_2+E_4/\lambda$. This identity gives the control for all positive scales. At zero coupling the same profile and degree approach zero energy as the scale tends to zero. With both terms positive the scale minimum is $\sqrt{E_4/E_2}$. No smooth nonzero degree can cost arbitrarily little. These statements do not exclude singular evolution.

## Numerical equilibrium

Fix f at both ends of [0,R], integrate the piecewise linear profile with midpoint quadrature, and minimize with damped Newton steps using the exact discrete tridiagonal Hessian. The initial guess is $\pi(1-r/\sqrt{r^2+2.5\kappa})$ with the outer value set to zero. All recorded final Hessian pivots are positive. This tests a local minimum within the radial discretization. The endpoints impose the degree. Its numerical integral checks quadrature.

At unit coupling and R = 48 the masses at spacings 1/20, 1/40, 1/80, 1/160 are 72.922347, 72.923668, 72.923983, 72.924060. At spacing 1/80 the masses for R = 12 and 24 are 72.973821 and 72.929543. The finest R = 48 calculation gives E₂ = 36.460812, E₄ = 36.463248, degree 1.00000017 and mass divided by $6\pi^2$ equal to 1.231459. The fractional virial residual is 0.0000334. Scaling the coupling from one to 1/4 and 4, with matching changes to the radial domain and spacing, scales both mass and half-degree radius by 1/2 and 2. The overall physical mass is free.

## Moving-slice check

Use $n(\gamma(x-vt),y,z)$ with the numerical radial profile and Cartesian centered differences in all four directions, time step equal to mesh spacing. At unit coupling integrate the Hamiltonian density
$$
\tfrac12\left[|n_t|^2+\sum_i|n_i|^2+\sum_{i<j}|n_i\wedge n_j|^2+\sum_i|n_t\wedge n_i|^2\right]
$$
and momentum density $-\partial\mathcal L/\partial n_t\cdot n_x$. Integrate $-\det(n,n_x,n_y,n_z)/(2\pi^2)$ independently for degree. Use midpoint cells over a cube of half-width eight and reflection and y-z exchange symmetries. At speed 0.6 the estimated invariant mass $\sqrt{E^2-P_x^2}$ at spacings 1/8, 1/16 and 1/32 is 70.8560, 72.3552 and 72.7380. At spacing 1/16 enlarging the half-width to 12 changes it to 72.3961. At 1/32 the rest estimate is 72.7477, moving degree 0.998255, energy 90.9325 and momentum 54.5701. Reversed velocity at 1/16 reverses momentum. This checks a supplied boost on an initial slice. It does not evolve a traveling soliton.

## What a coarse lattice loses

At spacing 1/2 the same centered-difference estimate of the static degree is only 0.693. On shrinking the profile to half size it falls to 0.253 and estimated energy decreases from 51.52 to 19.76. At spacing 1/8, shrinkage to one quarter size raises the energy from 71.15 to 91.68. Further shrinkage to one sixteenth lowers it to 1.88 as the core becomes unresolved between sites. Neither the quadrature nor this naïve discrete energy preserves a continuum topological sector on arbitrarily small scales.

Run python3 run.py with a C++17 compiler. Two runs reproduced results.json byte-for-byte. All values are in model units.
