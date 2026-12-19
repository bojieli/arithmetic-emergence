# Does the revised rule generate a universal static interaction?

A localized static solution tending to zero cannot have a $1/r$ tail in the fundamental field of this model. This conclusion holds on the infinite revised graph and in its smooth continuum limit. A separate time-dependent test of two oscillating packets found motion that changes with relative sign and initial tails. It did not reveal a dominant universal attraction. Neither result excludes all possible collective fields or radiation-mediated effects.

## Which continuum fields survive?

Let $p=5$, $h=H/p$, $\tau=0.2H$ and $\kappa=0.25$. Each micro step X or W advances its base index. Y advances y while adding x to z modulo p. Write $L_1$ for six times the identity minus the six-neighbor adjacency, and $L_p$ for the same positive Laplacian with every generator replaced by its pth power. The real rule is
$$
\delta_t^2 u=-H^{-2} L_p u-\kappa L_1 u-(1-\alpha\log u^2)u,\quad \alpha=0.1.
$$
Define the last product by continuity at zero.

Write each base index as $p n_i+a_i$ and hold $A=(a_x,a_y,a_w,z)$ fixed while $H\to0$. The smooth envelopes $\phi_A(t,Hn)$ have $5^4=625$ real components. The long steps move one coarse cell without changing A since $Y^p$ adds $px=0$ modulo p. They supply the ordinary three-dimensional Laplacian. The micro steps permute components and can cross a cell boundary. With their coefficient held finite, the shift of the coarse argument vanishes to leading order. The limit of $L_1$ is the finite cell graph Laplacian L. This is a formal smooth-envelope expansion. The log derivative at zero prevents assuming uniform high-order error control through crossings.

For $\eta=\operatorname{diag}(1,-1,-1,-1)$ the resulting flat-space action density and symmetric stress are, up to one common positive normalization,
$$
\mathcal L=\tfrac12\partial_\mu\phi\cdot\partial^\mu\phi-V(\phi),\qquad
V=\tfrac\kappa2\phi^T L\phi +\tfrac12\sum_A(1+\alpha-\alpha\log\phi_A^2)\phi_A^2,
$$
$$
T^{\mu\nu}=\partial^\mu\phi\cdot\partial^\nu\phi-\eta^{\mu\nu}\mathcal L .
$$
Thus $T^{00}=(|\dot\phi|^2+|\nabla\phi|^2)/2+V$, $T^{0i}=-\dot\phi\cdot\partial_i\phi$. Differentiation gives $\partial_\mu T^{\mu\nu}=(\Box\phi+\nabla_\phi V)\cdot\partial^\nu\phi=0$ on shell. The continuum equations already use a flat metric. This stress does not supply an equation for a dynamical metric. At finite time step the explicit update need not conserve the continuum energy exactly.

The neutral internal harmonic gives ordinary cell Fourier eigenvalues $4\sum_i\sin^2(\pi k_i/p)$. Each nonzero z harmonic q gives a magnetic shift in y. At cell Fourier labels $k_y,k_w$ the x operator is
$$
(6-2\cos[2\pi(k_y+q a_x)/p]-2\cos[2\pi k_w/p])f(a_x)-f(a_x-1)-f(a_x+1).
$$
The graph is connected because a unit XY commutator changes z by one. The only zero eigenvector of L is constant. All these components are spacetime scalars. Around a common nonzero instantaneous value B the frozen squared gaps are $1-2\alpha-\alpha\log B^2+\kappa\lambda$. General backgrounds mix modes. At zero the derivative diverges, so the zero cell eigenvalue does not imply a free massless linear field.

## Two static results

**Static equilibria.** In a finite periodic system or for sufficiently decaying finite-energy data, take any nonzero unforced static equilibrium u and scale it by c. The spatial gradient and internal coupling terms of its energy scale as $c^2$. The logarithm adds $-\alpha c^2\log c\,\|u\|^2$. Stationarity at $c=1$ implies
$$
\frac{d^2}{dc^2}E(cu)\big|_{c=1}=-2\alpha\|u\|^2.
$$
There is a descending direction even if some sites vanish. This excludes stable unconstrained nonzero static energy minima. It says nothing about periodic or externally supported states.

**Exterior decay.** Consider a stationary solution outside a bounded source, uniformly tending to zero at infinity. Beyond some radius R assume $|\phi_A|\le\delta\le1$ and put $m_\delta^2=1-\alpha\log\delta^2$. The continuum solution satisfies
$$
|\phi_A(r)|\le W(r)=\delta\frac Rr\exp[-m_\delta(r-R)],\qquad r\ge R.
$$
To prove it, take a hypothetical positive maximum of $\pm\phi_A-W$ over positions and components. The selected signed component is strictly positive. Applying $-\Delta+\kappa L+m_\delta^2$ there gives a strictly positive value by the maximum property. But the static equation gives a nonpositive value because the field-dependent coefficient is at least $m_\delta^2$ and the same W in every component solves the homogeneous comparison equation. Boundary and infinity exclude a maximum there. This proves the bound.

For the actual infinite graph use an axial half-space outside the source. Bound the field by δ from one long step before the plane $w=R$ onward. The barrier $W=\delta\exp[-q(w-R)]$ covers this boundary strip and satisfies the same static comparison with
$$
\frac{2(\cosh qH-1)}{H^2}+2\kappa(\cosh qh-1)=m_\delta^2 .
$$
The proof uses only nonnegative edge weights and a positive maximum. Apply it on both sides of each of the three base axes, since the barrier ignores z. At $H=1$, $\delta=0.1$, one obtains $q=1.14031$. This finite-spacing proof needs no continuum extrapolation. It concerns the bare static field outside localized sources with zero asymptotic background. It does not apply to a finite torus at arbitrary distance, a field approaching a nonzero background, or a time average of an oscillating nonlinear solution.

## Two localized clocks

The prospectively recorded test uses the invariant sector constant in z. Launch unit-amplitude Gaussians $\exp(-R^2/20)$ cut at radius eight at W equal to 0 and d. Both starting slices are identical. The distant pulse has either sign. The initial supports are disjoint with no connecting links, so total energy diagnostic and initial local energy histogram coincide between signs. The GPU code exploits exact transverse reflection to store half of each transverse axis, with multiplicities restored in the measurement.

In a radius-eight sphere at the left center, use $u^2+[(u_n-u_{n-1})/\tau]^2$ as the weight. Subtract isolated right-packet moments before forming the centroid and remove the isolated left centroid. Call the displacements $x_+,x_-$ and form $x_e=(x_++x_-)/2$, $x_o=(x_+-x_-)/2$. These are displacement diagnostics, not direct force measurements. The output also records a central-difference momentum proxy and a smaller radius-five readout. A moving center, distortion, and overlapping radiation can all affect the diagnostic.

In the main 48 by 48 by 160 box at $H=1$, compare at physical time $d+10$ for separations 20, 26, 32, 40, 50 and 60. At d=20 the two displacements were +0.01149 and −0.00618. No separation met the prespecified requirement $|x_o|\le0.1|x_e|$. The products $d^2 x_e$ were approximately +1.064, +0.240, −0.094, −0.014, −0.000276 and +0.000021. A common attractive inverse-square response did not dominate. The comparison time approximates equal age after unit-speed propagation. Different group velocities and finite-time transients prevent interpreting it as an exact force-law estimator.

Box enlargement to 64 by 64 by 200 largely preserved this matched-time pattern. Changing cutoff to nine reversed several small signs. Halving H changed the d=60 even displacement from $5.72\times10^{-9}$ to $-9.72\times10^{-6}$. At d=20 the smaller measurement radius also changed the sign of the even displacement. These failures prevent treating the small remainder as a resolved universal force.

## Follow-up on radiation

A Gaussian is not an exact lattice profile. The separate follow-up used normalized relaxation on each axis for a positive profile f satisfying
$$
-\Delta_{H,h} f-0.1 f\log f^2=\lambda f,\qquad f(0)=1
$$
with the same two weighted differences on that axis. Maximum absolute residuals were below $10^{-13}$. Before truncation the product of three profiles times a scalar oscillator separates exactly by the log product identity. For disjoint packets we cut the axial profile beyond $d/2-1$. This changes energy between distances while preserving equality across signs at each distance.

For d=20 the two displacements were +0.00630 and −0.00408. By d=40 they were about $-6.1\times10^{-11}$ and $-9.1\times10^{-11}$. At 50 and 60 both were at order $10^{-15}$ or smaller, unresolved numerically. A much smaller distant response with smoother profiles supports sensitivity to the launched tails and radiation. It does not isolate a unique mechanism.

Run `python3 run.py` to analyze `raw.txt`, `smooth.txt` and regenerate `results.json`. Two reanalyses were identical. To rerun the GPU simulations on the assigned cloudml host, use `sh launch.sh` and `sh smooth.sh 2>profile.log`. The latter generates its spatial-profile variant from `pair.cu`. The local design files and their hash records separate the prespecified tests from the follow-up.
