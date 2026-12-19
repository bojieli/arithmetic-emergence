# What interaction do two static defects experience?

For like density defects the weak interaction is attractive and exponentially screened. For equal phase twists of two bonds the interaction is long range, with a force proportional to the inverse fourth power of distance. Turning both bonds from parallel to perpendicular to their separation changes repulsion into attraction. These channels fail the test of a universal inverse-square attraction.

## What is held fixed

Use the same graph, internal period 12, unit spacing and background $\psi=1$ as round 10. Work in the sector uniform across internal residues, equivalently the cubic lattice. Defects repeat over all twelve residues and energies are per residue. The Hamiltonian generating $i\dot\psi=-\Delta\psi+(|\psi|^2-1)\psi$ is
$$
H=\sum_{i\to j}|\psi_j-\psi_i|^2+\frac12\sum_i(|\psi_i|^2-1)^2 .
$$
Each bond is counted once, in the positive direction. We add static external probes to the Hamiltonian. A density defect at i adds $-\epsilon(|\psi_i|^2-1)$. A phase defect replaces one bond term by $|\psi_j-e^{i\epsilon}\psi_i|^2$. Both preserve global phase symmetry. The latter remains a time-independent conservative interaction. We do not infer that the unforced model creates such defects.

Use the equilibrium branch reached from the uniform state at fixed chemical potential. Allow the total density to relax during minimization. Define
$$
U(r)=\lim_{\epsilon\to0}\frac{H_{12}(r)-H_1-H_2+H_0}{\epsilon^2},\qquad F(r+1/2)=U(r)-U(r+1).
$$
Here H with subscripts denotes the relaxed energy for the indicated defects, and $H_0=0$. F is a discrete energy difference for externally repositioning one defect. Positive F favors greater separation. The calculation supplies no inertial law for moving defects.

## Exact weak interaction

Write $\psi=1+\epsilon(u+iv)$, $L=-\Delta$ and $G_s=(L+sI)^{-1}$ with decay at infinity. On a torus use the zero-mean inverse for $s=0$. Let $b=\delta_j-\delta_i$ on a twisted bond. At order $\epsilon^2$ the energy is
$$
u^T(L+2I)u-2S^Tu+v^TLv-2B^Tv+n_b ,
$$
where S counts density defects, B sums the bond vectors b and $n_b$ counts distinct twists. Minimization and subtraction of self energies give $-2G_2(r)$ for the like density pair and $-2b_1^TG_0b_2$ for the bond pair. Density and twist do not couple at this order. The static massless phase operator is excited only by the discrete divergence of the imposed twists. Every finite collection has zero net source. A single phase monopole requires different forcing or a boundary flux.

Separate defects by r sites along X, with both bonds pointing in the same direction. Along X the pair energy is
$$
U_\parallel=2[G_0(r-1)+G_0(r+1)-2G_0(r)].
$$
For either transverse direction $U_\perp=-U_\parallel/2$ follows from lattice harmonicity at nonzero separation and transverse symmetry on the infinite lattice. In the periodic comparison the zero-mode removal modifies that identity, so we evaluate the finite Fourier sums directly.

Integrating over the axial Fourier momentum gives
$$
G_s(r)=\frac{1}{\pi^2}\int_0^\pi\!\int_0^\pi\frac{e^{-qr}}{2\sinh q}\,dk_y\,dk_w,
\qquad \cosh q=3+s/2-\cos k_y-\cos k_w.
$$
For $s=0$, near zero transverse momentum $q\sim |k|$. The second difference contributes a factor $2(\cosh q-1)\sim |k|^2$. Rescaling the transverse momenta by $1/r$ gives $U_\parallel\sim1/(\pi r^3)$ and $F_\parallel\sim3/(\pi r^4)$. For $s=2$, the minimum q is $\operatorname{arcosh}(2)$, giving $U_\rho\sim-e^{-\operatorname{arcosh}(2)r}/(2\pi r)$. These limits take the weak-defect limit first. Higher nonlinear orders at fixed strength need separate analysis.

## Independent numerical check

Run python3 run.py with a C++17 compiler. The infinite-lattice integral uses product Gauss–Legendre quadrature on a triangular half of the transverse momentum square. Increasing the order from 64 to 96 per coordinate changes sampled energies and forces by less than $7\times10^{-10}$ relatively. At $r=128$ the longitudinal energy times $\pi r^3$ is 1.000153. The force times $\pi(r+1/2)^4/3$ is 1.000303.

As a separate test, the program minimizes the full nonlinear energy directly on a periodic $12^3$ lattice by sequential exact-site updates to numerical precision. With the neighbors held fixed, align the site with their gauge-adjusted sum of magnitude w. Its magnitude t solves $t^3+(5-\epsilon S_i)t=w$. The stopping criterion is maximum site change below $3\times10^{-14}$ per sweep. This checks a local equilibrium branch, with no assertion of a global minimum or a physical dissipative time evolution.

For separations 2, 3 and 4 the 36 comparisons span four strengths and three channels. Reducing the strength from 0.04 to 0.005 decreases the maximum relative discrepancy against the finite-volume quadratic prediction from 0.5551% to 0.06941% for density, 0.05928% to 0.000927% for longitudinal bonds and 0.03189% to 0.000499% for transverse bonds. The distinct convergence orders agree with a linear correction for density and the conjugation symmetry under reversal of all twists.
