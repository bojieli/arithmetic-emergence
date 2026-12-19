# Can two sidebands write their sum into a logarithmic field?

A rotating neutral background permits a resonant source for the sum label. With incoming labels 1 and 2 at opposite axial momenta, the source grows a label-3 response at zero momentum. Zero incoming momenta miss the resonance. The effect is a perturbative route to a sum signal. The calculation does not measure a high conversion fraction.

## Which selection rule applies?

Use the untwisted rotor of round 18, with the two transverse Gaussian factors removed as in round 23, their contribution $2\alpha$ retained, and $\alpha=0.1$. The axial spacing is $1/n$, internal spacing $1/n^2$ and period $p=12n^2$. For the positive spatial operator K,
$$
\psi_{tt}+(K+1+2\alpha)\psi=\alpha\psi\log|\psi|^2,\qquad
D_r(k)=4n^2\sin^2(k/(2n))+4n^4\sin^2(\pi r/p)
$$
is the equation and symbol. In the continuum $D_r(k)=k^2+(\pi r/6)^2$. There is no shear coupling here. The continuum and lattice time variables are continuous.

Internal translation and overall complex phase symmetry allow the four-wave channel $r+s\to (r+s)+0$ modulo p. Axial momentum must also match modulo the reciprocal lattice. A nonlinear convolution generally excites many other allowed labels. With **only** labels r and s initially in the field and its velocity, the affine set $r+(s-r)\mathbb Z$ modulo p is invariant. Indeed translation by a subgroup on which the two characters agree acts as a common phase, which the equation respects. Thus the desired output is forbidden unless $\gcd(s-r,p)$ divides r. The analogous continuum condition is $r\in(s-r)\mathbb Z$. A single nonzero harmonic stays single. Introducing a neutral pump removes this obstruction. The complex logarithmic force has no ordinary cubic Taylor expansion around vacuum.

## Local background spectrum

Set $\psi=e^{-i\Omega t}(1+f)$ with $\Omega=\sqrt{1+2\alpha}$. The rotating field is an exact solution at zero f. For $|f|<1$ the equation becomes
$$
f_{tt}-2i\Omega f_t+Kf=
\alpha[f+\bar f+\tfrac12 f^2+f\bar f-\tfrac12\bar f^2]+O(|f|^3).
$$
A relative frequency $\nu$ with phase $X=\exp[i(kx+2\pi r z/p-\nu t)]$ has perturbation $X+v\bar X$. The matrix acting on the positive-phase components of $(f,\bar f)$ is
$$
M(\nu)=
\begin{pmatrix}
D-\nu^2-2\Omega\nu-\alpha&-\alpha\\
-\alpha&D-\nu^2+2\Omega\nu-\alpha
\end{pmatrix}.
$$
Solving its determinant gives
$$
\nu_\pm^2=D+b\pm\sqrt{b^2+4\Omega^2D},\qquad
b=2\Omega^2-\alpha,\quad
v=\frac{\alpha}{D-\nu^2+2\Omega\nu-\alpha}.
$$
Use the positive frequency of the lower branch at $D>2\alpha$. It increases with D there. The interval $0<D<2\alpha$ has an unstable lower branch, including long neutral waves on an infinite line. This limits any extrapolation to long times.

The physical frequencies of the selected sidebands are $\Omega+\nu$. Their sum equals the outgoing sideband plus the neutral pump frequency precisely when
$$
\nu_r(q)+\nu_s(-q)=\nu_{r+s}(0).
$$
This is the resonant condition in the rotating frame. Energy and global phase charge are conserved by the full equation. The energy density integrated over the lattice is the sum of $|\psi_t|^2$, the quadratic form of K and $(1+3\alpha-\alpha\log|\psi|^2)|\psi|^2$. The charge convention is $-2\operatorname{Im}\bar\psi\psi_t$. Expanding about the pump conserves the quadratic part of energy minus $\Omega$ times charge in linear evolution. Matching frequencies is compatible with resonant exchange in that frame. It does not determine how much conserved energy or charge is transferred.

## The coupling is nonzero

For two inputs of amplitude $\epsilon$ let a and c be their respective v values and e that of the output. The product phase $X_1X_2$ has forcing vector $\epsilon^2(A,B)$, where
$$
A=\alpha(1+a+c-ac),\qquad B=\alpha(ac+a+c-1).
$$
Contracting with the null vector $(1,e)$ gives $A+eB$. The secular magnitude coefficient of the first component is
$$
g=\frac{|A+eB|}{2|(\nu+\Omega)+(\nu-\Omega)e^2|},
$$
from the derivative of M at the output root. Resonance therefore gives a leading term of magnitude $g\epsilon^2 t$ in addition to bounded transients. Detuning introduces beating. The calculation holds the pump and inputs fixed, valid as a Taylor coefficient at fixed time and small perturbation. Pump depletion, instability, competing channels and nonlinear detuning are outside it.

For the 15 positive pairs $1\le r\le s\le5$, the solver brackets the equation between zero and the axial band edge, then bisects. In the continuum the incoming sum is unbounded, and 100 suffices as an upper bracket for this list. All 15 pairs admit a match in the continuum and at n of 2, 4, 8 and 16. Only seven do at n of 1. Here momentum is continuous on an infinite axial lattice. Wrapped internal labels on the coarsest mesh change the comparison.

For $(1,2)$ the continuum root is 0.68232844. At $n=4$ it is 0.68273131, with zero-momentum detuning −0.344646. The projected coefficient is 0.11019017 and g is 0.02919381. A direct 24 by 24 phase quadrature of the unexpanded logarithm at $\epsilon=0.005$ gives 0.11019067 after division by $\epsilon^2$. Fourth-order time integration of the driven two-component equation from zero output gives the following magnitudes divided by $\epsilon^2$.

|Time|Matched|Both inputs at zero momentum|
|---:|---:|---:|
|50|1.45713|0.16706|
|100|2.91524|0.22569|
|200|5.83147|0.03105|

Halving the time step from 0.025 to 0.0125 changes both last values by less than $10^{-6}$. A finite axial ring restricts $q=2\pi n j/N$. At N of 36, 37 and 40, the closest allowed mode has detuning 0.01439, −0.00321 and −0.04887. The corresponding time-200 magnitudes are 4.00047, 5.73936 and 1.20108. The 37-site ring also excludes the unstable nonzero neutral momenta at this spacing.

## Why an isolated Gaussian gives a different answer

In the continuum, a unit-peak isolated three-dimensional Gaussian has carrier mass $m_r=\sqrt{1+3\alpha+(\pi r/6)^2}$ and boosted carrier frequency $\sqrt{m_r^2+q^2}$. For positive r,s the strict convexity of m gives $m_{r+s}+m_0>m_r+m_s$. For $(1,2)$ that rest shortfall is 0.278398. Matching carrier frequencies to two stationary outgoing Gaussians would need incoming opposite carrier momenta 0.637027, different from the background calculation.

Even this carrier match fails as a standalone collision prescription. With squared profile integral I, a unit-peak resting Gaussian has charge $2m_r I$ and energy $(2m_r^2+\alpha)I$ by direct integration. For one packet per leg the charge already fails to balance because of the strict mass inequality. Even a formal comparison per equal unit of charge gives rest energy $m_r+\alpha/(2m_r)$. Boosting this energy and momentum at the carrier-matched momenta leaves incoming excess energy 0.010006 and net momentum 0.006944 per unit charge for $(1,2)$. This normalization is diagnostic. Changing an actual Gaussian amplitude would also change its frequency. Radiation, different amplitudes or motion of the outputs would require a new balance calculation.

Run python3 run.py to regenerate results.json. The tests cover kinematics, logarithmic forcing and the exact second-order perturbative response. They do not evolve a full nonlinear converter or show that its output could be reused as an input.
