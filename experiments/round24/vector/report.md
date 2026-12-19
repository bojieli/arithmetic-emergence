# Does a positive-energy vector restore universal free fall?

In the stated weak-field family it cannot. A vector coupled to the energy current can indeed lower the inertia of a translating clock relative to its rest energy. Its static force also repels like sources. After requiring attraction and the full leading light deflection at the measured orbital strength, neither of the two Gaussian clocks can have zero inertia mismatch. The obstruction holds for arbitrary positive scalar and vector kinetic parameters in this class.

## The proposed extension and its limits

Take the linear weak-field limit of the scalar family in round 23. Use free matter stress-energy $T^{\mu\nu}$ in the preferred frame. Choose scalar and vector terms
$$
\mathcal L_s=\frac{d_s\dot g^2-|\nabla g|^2}{2\kappa}+g\sigma,
\qquad \sigma=T^{00}+\gamma\sum_iT^{ii},
$$
$$
\mathcal L_v=\frac{|\mathbf E|^2-|\mathbf B|^2/d_v}{2\eta\kappa}
-\rho\Phi+\mathbf j\cdot\mathbf A,\qquad J^\mu=T^{\mu0}.
$$
Here $\rho=J^0$, $\mathbf j=(J^i)$, $\mathbf E=-\nabla\Phi-\dot{\mathbf A}$ and $\mathbf B=\nabla\times\mathbf A$. Positive $\kappa,\eta,d_s,d_v$ give positive free-field energies. The limiting case $\eta=0$ omits the vector. Speeds are $1/\sqrt{d_s}$ and $1/\sqrt{d_v}$. The original scalar kinetic coefficient corresponds to $d_s=1$. We even allow speeds greater than the matter limiting speed in testing the obstruction.

This current is conserved by the free matter equations, which suffices for the first-order calculation. Coupling the spatial momentum current alone while keeping zero charge would generally violate vector gauge invariance. The choice $T^{\mu0}$ singles out a time direction. Interacting matter exchanges energy with the fields. A consistent nonlinear theory would need a conserved completion, and we have not supplied one. The no-go result concerns regular completions retaining this leading action, the prescribed universal linear coupling, and a smooth translating branch. It excludes independent mixed kinetic terms, additional fields or charges, background vector condensates, and arbitrary velocity-dependent contact interactions from its scope.

## Slow bodies and deflection

For a static isolated free source the integrated spatial stresses vanish. The scalar monopole is attractive and the vector monopole is repulsive. In units of the bare scalar strength the net slow acceleration is proportional to $1-\eta$. We have imposed the same linear stress coupling on test light. For a ray along z its stress has $T^{zz}=T^{00}$. Thus the scalar multiplies the light energy by $1+\gamma$ and the vector subtracts η. For a source of rest energy M at large impact parameter b the deflection is
$$
\delta=\frac{2\kappa M}{4\pi b}(1+\gamma-\eta)+O(\kappa^2).
$$
Its ratio to Einstein bending calibrated with the measured slow attraction is $(1+\gamma-\eta)/[2(1-\eta)]$. Matching that benchmark requires $\gamma=1-\eta>0$. This calibration would be missed by treating the new field solely as a force on moving bodies. The optical law here is the linear response of the explicit source coupling. The experiment does not simulate Maxwell rays in a fully interacting spacetime.

## Eliminating the fields

For a translating source with laboratory Fourier frequency $\nu$ and wavevector k, eliminating the Maxwell-like field in Coulomb gauge gives a term proportional to
$$
-\frac{|\rho|^2}{k^2}
+\frac{d_v|\mathbf j_T|^2}{k^2-d_v\nu^2}
=-\frac{|\rho|^2-d_v|\mathbf j|^2}{k^2-d_v\nu^2}.
$$
The equality uses $\nu\rho=\mathbf k\cdot\mathbf j$. The transverse term has positive sign for slow motion. A purely transverse conserved source that vanishes at rest adds positive inertia when it turns on linearly with velocity. In contrast, the energy charge itself also changes under a boost. A usual Lorentz four-current coupled to a Lorentz-invariant Maxwell field gives no net inertia mismatch at this order, since its current contraction is invariant and only the volume contraction remains. The energy current here derives from a rank-two tensor.

Work to first order in $\kappa$ at fixed phase charge. Free profile variations drop out by stationarity of the effective action with the charge times carrier frequency subtracted. Take a free boost at speed v along x and write $\Gamma=(1-v^2)^{-1/2}$. In rest-frame Fourier variables p define $R=T^{00}$, $\tau=R+T^{xx}$ and $S=\sigma$ for the resting source, suppressing Fourier hats. Then
$$
\rho_v=R+\Gamma^2v^2\tau,\quad j_x=\Gamma^2v\tau,\quad
\mathbf j_\perp=\Gamma v(T^{xy},T^{xz}),\quad
S_v=S+(1+\gamma)\Gamma^2v^2\tau .
$$
The laboratory longitudinal wave number is $\Gamma p_x$, with $\nu=\Gamma v p_x$. Including the volume contraction, the correction to the fixed-charge Lagrangian is
$$
L_1(v)=\frac{\kappa}{2\Gamma}\int\left[
\frac{|S_v|^2}{p^2+(1-d_s)\Gamma^2v^2p_x^2}
-\eta\frac{|\rho_v|^2-d_v|\mathbf j|^2}{p^2+(1-d_v)\Gamma^2v^2p_x^2}
\right]\frac{d^3p}{(2\pi)^3}.
$$
Both static binding and inertia enter the desired difference, $\Delta M=M_{\mathrm{in}}-H=L_1''(0)+L_1(0)+O(\kappa^2)$.

## Exact sign test for the clocks

For the rotating logarithmic Gaussian with $\alpha=0.1$, mode j equal to 0 or 3, set $A=1+(\pi j/6)^2+3.5\alpha$. After division by the common factor $(\pi/\alpha)^{3/2}\exp[-p^2/(4\alpha)]$ the free stresses are
$$
R=A-p^2/4,\qquad T^{ij}=(p^2\delta_{ij}-p_ip_j)/4,\qquad S=R+\gamma p^2/2.
$$
Thus $p_iT^{ij}=0$ and the boosted current satisfies continuity. Denote normalized averages over uniform angles and the radial half Gaussian of variance parameter $\alpha$ by brackets. The Coulomb denominator has canceled the radial measure. Write
$$
P=\langle R\tau\rangle,\quad B=\langle p^2\tau/2\rangle,\quad
C=\langle R^2\rangle,\quad J=\langle\tau^2+|T^{xy}|^2+|T^{xz}|^2\rangle .
$$
Using radial moments $\alpha$ and $3\alpha^2$ gives
$$
P=A^2-A\alpha/3+\alpha^2/16,\quad B=A\alpha/2-\alpha^2/8,
\quad C=A^2-A\alpha/2+3\alpha^2/16,\quad J-C/3=2A^2/3 .
$$
Let $D=\langle Rp^2/2\rangle=A\alpha/2-3\alpha^2/8$ and $F=3\alpha^2/4$. With $\mathcal C=(\pi/\alpha)^3\sqrt{\pi\alpha/2}/(2\pi^2)>0$, the leading normalized mismatch is
$$
\frac{\Delta M}{\kappa\mathcal C}
=2(1+\gamma-\eta)P+2\gamma(1+\gamma)B
+\eta[C/3+d_v(J-C/3)]
+\frac{d_s-1}{3}(C+2\gamma D+\gamma^2F)+O(\kappa).
$$

For the original scalar speed, $d_s=1$, positive light bending requires $0\le\eta<1+\gamma$. The expression decreases most strongly with η in the limit $d_v\to0$. Even taking $\eta=1+\gamma$ there leaves $(1+\gamma)(C/3+2\gamma B)>0$ for these clocks since $C/3>2B>0$ and $\gamma>-1$.

For arbitrary positive speeds impose the observed leading relation between attraction and bending, $\eta=1-\gamma$ and $0<\gamma\le1$. Taking both kinetic parameters to zero for a lower bound leaves
$$
\gamma[4P+2(1+\gamma)B-(C+2D+\gamma F)/3]>0.
$$
Indeed $4P>(C+2D+F)/3$ for both modes. The limiting case $\gamma=0,\eta=1$ would eliminate slow attraction. Every fixed admissible parameter choice therefore leaves a positive leading mismatch. This proves failure of the rest-energy and inertia criterion. It does not classify all possible force laws, nonlinear completions or tensor theories.

## Numerical controls

Run python3 run.py. The standalone code integrates the unexpanded moving action with Simpson quadrature at 64×16 and 128×32 intervals in $|p|/\sqrt{\alpha}\in[0,10]$ and $|p_x|/|p|\in[0,1]$. Estimates at v equal to 0.005 and 0.0025 remove the leading even finite-speed error by extrapolation. Across 66 checks the maximum absolute discrepancy divided by $\kappa\mathcal C A^2$ is below $2\times10^{-9}$. Mesh differences in the positive-energy cases are below $5\times10^{-11}$ in the same units. The sampled Fourier continuity residual, after removal of the common Gaussian and one power of momentum, is below $7\times10^{-18}$.

For $d_s=d_v=1$, $\gamma=\eta=0.5$, mode zero has leading $\Delta M/\kappa=2836.34$ compared with 4592.92 for the original pure scalar $\gamma=1$. At fixed measured attraction the coefficient is instead $2836.34/(1-0.5)=5672.67$. The corresponding mode-three coefficients at fixed attraction are 45360.90 versus 36445.91. A formal tuning at $\gamma=\eta=0.5$ and $d_s=1$ requires $d_v=-6.49949$ for mode zero and −6.49994 for mode three. Negative $d_v$ reverses the magnetic gradient energy sign and produces an instability. These are algebraic controls only. All results were reproduced byte-for-byte.
