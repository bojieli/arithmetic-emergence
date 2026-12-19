# Which integer sets the magnetic phase of an isolated clock?

**Spatial circulation can sustain a magnetic field in this model. The sign of the internal integer remains invisible to it.** We found a localized stationary numerical solution with a magnetic loop phase of 0.04249 radians at radius five. Reversing the spatial winding reversed the phase. Reversing the internal harmonic left it unchanged.

## Why the earlier zero-field argument changes

The [isolated clock](../../round35/finite/report.md) has a complex amplitude in ordinary space, a fixed internal harmonic $r$ and a Maxwell field with unit effective matter charge. A smooth spatial phase could previously be removed everywhere. Give the phase an integer winding $m$ around the ordinary $z$ axis instead. Regularity now requires a zero of the matter field on that axis. The phase cannot be removed by a gauge transformation smooth across the axis. Related spinning charged configurations in other scalar potentials are discussed in [Radu and Volkov, section 5, equations 5.108–5.110](https://arxiv.org/pdf/0804.1357#page=53).

In cylindrical coordinates $(\rho,\varphi,z)$ use
$$
u=f(\rho,z)e^{i(\omega t+m\varphi)},\quad
\mathbf A=a(\rho,z)\mathbf e_\varphi,\quad
v=\omega-\Phi,\quad d=m/\rho-a,\quad C=1+(\pi r/6)^2.
$$
Here $a$ is the physical azimuthal component. Put $\Delta=\partial_\rho^2+\rho^{-1}\partial_\rho+\partial_z^2$. With $\alpha=0.1$ the coupled stationary equations are
$$
\begin{aligned}
-\Delta f+(C+d^2-\alpha\log f^2-v^2)f&=0,\\
-\Delta\Phi &=g^2vf^2,\\
(-\Delta+\rho^{-2})a&=g^2 d f^2 .
\end{aligned}
$$
No external currents or uniform fields are applied. We require $f=O(\rho^{|m|})$, $a=O(\rho)$ and $\partial_\rho\Phi=0$ on the axis. Take localized matter, an electric Coulomb tail and a magnetic dipole tail at infinity. These conditions make the energy integrable at the axis and at infinity.

## A signed finite-loop observable

For nonzero $m$ let $y=\rho a/m$. The magnetic equation becomes
$$
(-\partial_\rho^2+\rho^{-1}\partial_\rho-\partial_z^2+g^2 f^2)y=g^2 f^2.
$$
On the axis and at infinity $y$ vanishes. For nonzero coupling and a nontrivial localized profile, the maximum principle applied to $y$ and $1-y$ gives $0<y<1$ off the axis. One can first truncate away from the axis and infinity, then take the boundary limits. The signed flux through a horizontal disk is
$$
\Psi(\rho,z)=\oint\mathbf A\cdot d\mathbf x=2\pi m y.
$$
It has the sign of $m$ for the chosen positive loop orientation and magnitude below $2\pi|m|$. It tends to zero on large disks because a dipole potential falls as inverse distance squared. The field therefore has return flux. A unit-charge probe could measure $e^{i\Psi}$ interferometrically. Distinguishing signs requires orientation and phase sensitivity. A measurement of $\cos\Psi$ alone would fail. The numerical examples lie within the principal phase interval.

Integration by parts gives a second constraint,
$$
0<U_B=\frac{1}{2g^2}\int |\mathbf B|^2\,d^3x
=\frac12\int f^2\frac{m^2}{\rho^2}y(1-y)\,d^3x
\le\frac18\int f^2\frac{m^2}{\rho^2}\,d^3x .
$$
These bounds are conditional on the stationary solution. Existence is investigated numerically. The equations are identical under $r\mapsto-r$, including the charge prescription below. At fixed $r$, the transformation $(m,a)\mapsto(-m,-a)$ preserves all energy terms. Setting $m=r$ by hand would encode a sign correlation in the preparation.

## Coupled numerical checks

Fix $Q=\int vf^2\,d^3x=\sqrt{C+3\alpha}(\pi/\alpha)^{3/2}$, equal to 220.92693 for $|r|=1$. Each iteration updates $\omega=(Q+\int\Phi f^2)/\int f^2$ and relaxes the three field equations on the meridional grid $0\le\rho,z\le L$. Enforce reflection symmetry at $z=0$. Start with $f=(\sqrt\alpha\,\rho)^{|m|}\exp[-\alpha(\rho^2+z^2)/2]$. On the outer faces set $f=0$, match $\Phi$ through the electric quadrupole and $a$ through the magnetic dipole, updating moments from the sources. These approximate boundary conditions are most accurate when the box substantially exceeds the source. The log density floor is $10^{-200}$.

At $g^2=0.01$, $L=24$, spacing 0.25 and $r=m=1$, the radius-five equatorial phase was +0.042533. Independent solves with $r=-1$ and with $m=-1$ gave +0.042533 and −0.042533 respectively. At zero coupling the phase vanished. Halving $g^2$ gave +0.022984. For $m=2$ at the original coupling the phase fell to +0.022703 while the peak moved from radius 5.75 to 10.25. At radius ten the corresponding phases were +0.045921 and +0.080070. A fixed-radius phase need not increase with the integer.

For $r=m=1$ and $g^2=0.01$, spacings 0.5, 0.25 and 0.125 gave radius-five phases 0.0426971, 0.0425332 and 0.0424925. Increasing $L$ from 24 to 32 at spacing 0.25 changed the phase by $3.36\times10^{-6}$ or less. On the finest grid total energy was 299.34626, including magnetic energy 0.014202 and electric energy 2.64693. The largest absolute discrete matter, electric and magnetic equation residuals off the axis were respectively below $7.3\times10^{-10}$, $4.8\times10^{-11}$ and $3.0\times10^{-12}$.

The energy check uses integrated terms
$$
(T,K,P)=\frac12\int\left(v^2 f^2,|\nabla f|^2+d^2f^2,(C+\alpha-\alpha\log f^2)f^2\right)d^3x .
$$
Evaluate the electromagnetic energies from the source forms $U_E=\int\Phi v f^2/2$ and $U_B=\int a d f^2/2$ with the volume measure understood. These include the outside field contribution in the infinite-domain identity. The integrated spatial stress requires $3T-K-3P+U_E+U_B=0$. Its absolute imbalance divided by total energy was $9.85\times10^{-6}$ or less on the finest grid.

**The stronger coupling is sensitive to the box.** At $g^2=0.1$ and spacing 0.25, increasing $L$ through 24, 40 and 48 gave phases 0.025639, 0.009392 and 0.009590. In the largest box the peak was near radius 22. The last two estimates still differ by roughly 2%. This is an exploratory branch.

Run `python3 run.py` with a C++17 compiler to regenerate `results.json`. The calculation establishes numerical stationary candidates within axial symmetry. It does not test stability against splitting, vortex loss or general time evolution. The probe phase is computed from the field. No probe trajectory was simulated.
