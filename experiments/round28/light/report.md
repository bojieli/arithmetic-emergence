# A photon and a clock on the same circle

**Classical Maxwell theory on the full circle predicts an extra long-range field.** A charged clock that winds around the circle sources it. Two modifications illustrate the cost of avoiding it. Reflection removes the field and destroys most of the original geometric translations. A periodic potential preserves those translations and makes the field massive, at the cost of a new interaction spanning the circle.

## What the clock would source

Take a fixed flat spacetime with an extra spatial circle of length $L=12$. Give the electromagnetic potential all five components $(A_\mu,A_s)$, with Maxwell density $-F_{AB}F^{AB}/4$ in mostly plus signature. Use $D_A=\partial_A-ieA_A$ and kinetic density $-|D\phi|^2/2$ for the complex logarithmic clock. In the probe limit its resting solution is
$$
\phi_r=\exp(-\alpha |x|^2/2+i\omega_r t+i k_r s),\qquad
\omega_r^2=1+3\alpha+k_r^2,\quad k_r=2\pi r/L,\quad \alpha=0.1.
$$
This calculation adds electromagnetism to the [earlier clock](../../round18/gaussian/report.md) and holds the radius fixed. It does not address a dynamical radius, gravitation, or the microscopic origin of Maxwell theory.

The circle average $a=L^{-1}\oint A_s\,ds$ has a kinetic term $-L(\partial_\mu a)^2/2$ in four dimensions. Constant $a$ costs no Maxwell energy. A periodic gauge function cannot shift it. Large gauge transformations shift $a$ by $2\pi n/(eL)$ and $r$ by $n$, preserving both the Wilson loop $\exp(ieLa)$ and the mechanical momentum $k_r-ea$ in a gauge with constant internal component along the circle. Thus an absolute charged winding number depends on gauge. Differences between equal-charge windings survive.

The internal current $j_s=e\,\mathrm{Im}(\phi^*D_s\phi)$ has a nonzero circle average even at zero applied field. To leading order,
$$
-\nabla_x^2 a=e k_r \exp(-\alpha |x|^2).
$$
At unit winding the integrated source per unit circle length is $e(2\pi/L)(\pi/\alpha)^{3/2}$. This is a counterexample to simply deleting the scalar in a charged theory. Even a neutral clock would leave a free scalar in the spectrum. The calculation treats the Gaussian as a prescribed source at first order in $e$. Field corrections to the clock enter at order $e^2$.

## How much does reflection preserve?

Identify $s$ with $-s$. The interval $[0,L/2]$ then has even $A_\mu$ with Neumann boundary conditions, odd $A_s$ with Dirichlet conditions and an even gauge parameter. The constant photon mode survives. All remaining internal components can be expressed as derivatives of even gauge functions. On a lattice this statement follows by counting the rank of the oriented vertex-to-link difference $D$. Massless vectors count $\dim\ker D$, and independent massless internal components count $\dim\ker D^\mathsf T$. The second count measures directions orthogonal to infinitesimal gauge shifts.

Exact integer elimination at 24, 48, 96 and 192 circle sites gave one vector and one scalar on every circle, one vector and zero scalars on every reflected interval. However, a translation by $\delta$ must map both representatives of each equivalence class to the same class. For generic $s$ this requires $2\delta=0\bmod L$. Enumeration found only 0 and 6 on every grid. The half-turn distinguishes only even from odd winding. The constant mixed derivative of the [earlier circuit](../../round23/circuit/report.md) is itself odd under this reflection.

A single even clock identifies opposite windings. Projecting the initial field onto a cosine gives zero internal current and generally fails to solve the nonlinear clock equation as a single harmonic. There is a more informative alternative. Introduce two equally charged clock fields with separate identical logarithmic potentials and impose
$$
\phi_+(s)=\phi_-(-s),\qquad \phi_\pm=\exp(-\alpha |x|^2/2+i\omega_r t\pm ik_r s).
$$
Their sum is even and difference odd. These fields obey the corresponding endpoint conditions. Their internal currents cancel pointwise while their temporal currents add to $2e\omega_r\exp(-\alpha|x|^2)$ at leading order. This permits ordinary photon coupling. It makes zero net circulation compatible with a local record of the winding.

At the chosen interior point $s=L/24$, the normalized product $\phi_+^*\phi_-/|\phi_+^*\phi_-|$ is $\exp(-2\pi i r/12)$. Recovering all twelve residues requires a detector that distinguishes the two fields, measures both quadratures and knows their relative phase convention. The imaginary part changes sign on exchanging the fields, so the detector must also carry that orientation, for example through an odd weighting on the covering circle. The real part alone yielded seven distinct outputs. These noiseless tests use a supplied reference and prepared harmonics. The interval readout changes the physical observable and cannot restore the missing circuit translations.

## Preserving translations on the circle

An alternative is to add a periodic energy density per unit internal length
$$
V(a)=\frac{m^2}{e^2 L^2}\big[1-\cos(eLa)\big].
$$
It respects gauge invariance and all internal translations. It is nonlocal along the circle. Its curvature at the trivial vacuum is $m^2$, so the zero vector remains massless and the scalar acquires mass $m$. A related mechanism with a loop-induced potential is described by [Arkani-Hamed, Cheng, Creminelli and Randall](https://arxiv.org/abs/hep-th/0301218). We supply both the sign and size of the potential. They have not been calculated from the logarithmic matter theory.

For a displacement $L/12$, divide a gauge-transported clock phase change by that of an equal-charge reference winding zero along the same path. The link phases cancel, leaving $\exp(2\pi i r/12)$. All twelve labels survived random link phases and a gauge transformation with three turns on every grid. This checks the kinematics of translation. It does not simulate the return of two interacting packets.

For the static source the linearized equation becomes $(-\nabla_x^2+m^2)a=e k_r\exp(-\alpha |x|^2)$. The central amplitude follows directly from the three-dimensional Yukawa kernel. For nonzero winding,
$$
\frac{a_m(0)}{a_0(0)}
=2\alpha\int_0^\infty R \exp(-\alpha R^2-mR)\,dR
=1-\sqrt{\pi}\,v e^{v^2}\operatorname{erfc}(v),\qquad
v=\frac{m}{2\sqrt{\alpha}}.
$$
The fractions at masses 0, 0.1, 0.5, 1 and 2 were 1, 0.76350, 0.31005, 0.13461 and 0.04391. These measure the field at the center, with no inference about observational bounds. Even when the long-range force disappears there is a residual short-range response.

## Reproduction and limitations

Run `python3 run.py` in this directory to regenerate `results.json`. The radial solver independently inverts the tridiagonal equation for $u=R a/(e k_r)$ with $u(0)=0$ and the decaying discrete vacuum continuation beyond radius 32, constant there for $m=0$. The omitted source there is below $10^{-44}$ in normalized density. Halving the step from 0.1 through 0.00625 gave a final error reduction factor near four in all five cases. The largest final absolute discrepancy in the ratios was $3.26\times10^{-6}$. The assumed charge is 0.01. The ratios are independent of it at this order.

These are spectrum counts, prepared-state checks and a static weak-field calculation. A coupled stability test would need the dynamical matter equations, electric Gauss constraint and perturbations across internal harmonics. Neither the reflected pair nor the extra potential follows from integer arithmetic.
