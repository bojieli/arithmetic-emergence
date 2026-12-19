# Does stabilizing the compact radius make gravity universal?

A finite range for changes in the circle's circumference can recover the correct distant light bending while leaving a measurable difference between the accelerations of two model clocks. A separate interaction from momentum around the circle can survive at arbitrarily large distances. In this effective model the second effect cancels if the source has no net internal current and currents cancel locally, or if both test bodies carry no internal current.

## Assumptions and observables

Take the static Gaussian rotors in the preceding self-field calculation, with internal length 12, $\alpha=0.1$, $k_r=2\pi r/12$ and $\omega_r^2=1+3\alpha+k_r^2$. We treat the internal coordinate as a physical fifth spacetime dimension. Work to first order in $G=G_5/12$ with prescribed, undeformed sources. The radius fluctuation is called the radion. We add a mass m to this scalar channel alone while preserving the linear couplings, tensor propagator and flat background. This is an assumption about an effective action. No microscopic stabilizing interaction is derived here. For a discussion of Yukawa screening from compactification see [Remarks on gravitational interaction in Kaluza–Klein models](https://arxiv.org/abs/1201.1756). Our specific coefficients are fixed by the massless limit of the round 19 model.

At distance R define $x=mR$ and $Y(x)=(1+x)e^{-x}$. A static Yukawa potential $e^{-mR}/R$ gives a force $Y(x)/R^2$. At separations much larger than the clock size, and with size small relative to the force range, the attraction in units $GE_a E_b/R^2$ is
$$
F_{ab}=1+\frac{\sigma_a\sigma_b}{3}Y(x)-4 j_a j_b,\quad
e_r=\omega_r^2+\alpha/2,\quad
\sigma_r=1+\frac{2(k_r^2-\alpha/2)}{e_r},\quad
j_r=\frac{\omega_r k_r}{e_r}.
$$
The tensor term is one. The scalar charge includes internal pressure. The last term comes from the mixed time-circle metric component, a massless vector called the graviphoton. Its sign depends on the internal momentum. We also test omitting this term as a mathematical control. A model without the vector needs a reason for its removal. Ordinary pressureless neutral dust has $\sigma=1,j=0$.

Two consistency tests use **illustrative tolerances** rather than observational data.

* A neutral light ray with zero compact momentum passes an isolated transparent source. The scalar contribution to the ordinary metric is conformal, so it does not deflect this ray. The far angle at impact b is $4GE/b$. The mass parameter inferred from a slow neutral orbit at R instead contains a factor $F_{a,\mathrm{dust}}$. Normalize the bending to the Einstein prediction calibrated by this orbit. The ratio is $1/F_{a,\mathrm{dust}}$. Define a light-test discrepancy as twice the absolute difference of this ratio from one, and require it below 0.00002. For a distance-dependent force this discrepancy is a proxy, not a constant post-Newtonian metric parameter.
* Compare the accelerations of two test bodies falling toward a fixed source using $\eta=2|F_1-F_2|/(|F_1|+|F_2|)$. Take $\eta<10^{-13}$ as a separate stringent benchmark. This comparison concerns the specified model charges. It does not assign any such charges to actual experimental materials.

## A light test and a free-fall test can disagree

For dust as both source and calibrator the light discrepancy is $2Y/(3+Y)$. For harmonics 0 and 1 falling toward dust, the differential acceleration is
$$
\eta_{01}=\frac{|\sigma_0-\sigma_1|Y}{3+(\sigma_0+\sigma_1)Y/2}.
$$
The point-source light threshold is crossed at $x=13.05746$. The acceleration threshold requires $x=31.25927$. The thresholds concern different observables even at the same R.

A toy solar-style geometry compares an exterior ray at $b=1$ with an orbit at $R=100$ around a uniform dust sphere of radius $a_s=0.5$ in arbitrary units. In this example the test bodies are treated as point carriers of the stated scalar charges. The ray samples the total tensor mass. Integrating the Yukawa Green function over the sphere multiplies the scalar field outside it by
$$
D(z)=\frac{3(z\cosh z-\sinh z)}{z^3},\qquad z=m a_s .
$$
Accordingly replace Y by $D Y$ at the orbit. At $x=14$ the light discrepancy is $8.32\times10^{-6}$, within its benchmark. The model free-fall difference at the orbit is $1.46\times10^{-6}$, far above its benchmark. At the ray's closest radius the scalar share of the potential relative to the tensor potential remains $D e^{-mb}/3=0.290$. A local clock comparison there could reveal a large effect hidden by the distant calibration. No fit to solar observations or conversion to physical length units is made.

## The effect of internal currents

Even in the limit of infinite radion mass, a +1 harmonic source attracts the +1 and −1 probes with force coefficients 0.34559 and 1.65441. Their differential acceleration tends to 1.30882. Both have the same resting energy and scalar charge. The different vector force remains because stabilization was applied only to the scalar.

If one takes a source made of equal coincident distributions of separate opposite-current species, its mixed stress cancels point by point. This restores equality for the ±1 pair at every m. The calculation adds their stresses incoherently. A coherent superposition in the original nonlinear field need not have this property. The same sign equality follows in the control without vector exchange. Neither neutralization nor deleting the vector removes a scalar difference between harmonics 0 and 1. As a further point-probe control, giving the vector its own mass $m_v$ after fully suppressing the scalar would multiply the current difference by $Y(m_v R)$, requiring $m_v R>33.75094$ at our differential benchmark.

## Finite Gaussian sources and probes

Let $q$ be the magnitude of the ordinary spatial Fourier momentum. After integrating over the circle and dividing by total energy, define $g(q)=e^{-q^2/(4\alpha)}$, $\kappa=1/(4e_r)$ and $t=\kappa q^2$. Transforming the stress components of the Gaussian gives
$$
T_{00}=(1-t)g,\quad T_{ij}=t(\delta_{ij}-\hat q_i\hat q_j)g,\quad T_{0s}=j_r g,\quad T^\mu{}_\mu\text{ (ordinary trace)}=(-1+3t)g.
$$
With $T_{ss}=[(\sigma_r-1)/2+t]g$, the scalar density $2T_{ss}-T^\mu{}_\mu=(\sigma_r-t)g$. Contracting ordinary conserved stresses for the tensor exchange gives $[1+t_a+t_b-3t_a t_b]g_a g_b$. For a point dust source set $g=1,t=0$. For two Gaussian profiles the product $g_a g_b=e^{-q^2/(4A)}$ has $A=\alpha/2$, or $A=\alpha$ for a single Gaussian and point probe.

The normalized radial force for polynomial P with mediator mass m is
$$
\frac{2}{\pi}\int_0^\infty e^{-q^2/(4A)}P(q^2)
\frac{q^2}{q^2+m^2}
\left(\frac{\sin(qR)}q-R\cos(qR)\right)dq.
$$
Use $P=1+t_a+t_b-3t_a t_b$ at zero mass for tensor exchange, $P=(\sigma_a-t_a)(\sigma_b-t_b)/3$ at radion mass m for the scalar, and $P=-4j_a j_b$ at zero mass for the vector. We evaluate these kernels without resolving the internal coordinate on a mesh. For $P=1$, put $u=\sqrt A R,v=m/(2\sqrt A)$. The force kernel is
$$
\frac{e^{v^2}}2\left[(1+mR)e^{-mR}\operatorname{erfc}(v-u)
-(1-mR)e^{mR}\operatorname{erfc}(v+u)\right]-\frac{2u e^{-u^2}}{\sqrt\pi}.
$$
Polynomial factors reduce by $q^2/(q^2+m^2)=1-m^2/(q^2+m^2)$ to derivatives of the Gaussian. The neutral ray deflection through the source relative to the tensor point-mass limit is $1-e^{-\alpha b^2}$ because $T_{00}+T_{zz}$ at $q_z=0$ reduces to g. Through finite matter the table in the JSON distinguishes this geometric suppression from the scalar change to orbital calibration.

For a +1 source and neutral point orbit at $R=48$, the light discrepancy relative to the same finite-size Einstein source requires $x>13.54382$. At this distance, falling Gaussian 0 and 1 clocks toward a point dust source need $x>32.39063$. At $R=32$ the corresponding thresholds are 13.84619 and 34.07000. In these units a Gaussian's intensity falls by a factor of e at radius 3.162. The calculations concern first-order exchange. Overlap and deformation prevent interpreting arbitrary small separations as equilibria of two objects in the same nonlinear field. The third harmonic in the finite-size sweep is a diagnostic because it suffers the internal instability in round 18.

## Checks

Run python3 run.py. A sweep over five radii and ten values of $mR$ skips mediator masses above three. At m = 0, the large-R comparison recovers the round 19 formulas including the normalization change from Einstein to dust units. We independently computed the radial integral using Simpson quadrature on $0\le q\le16\sqrt A$ for 168 configurations. The largest absolute difference over all three force terms was below $7.1\times10^{-14}$ at 4096 intervals. The most demanding sample at $R=48,m=0.01$ gave errors of $1.34\times10^{-5}$, $2.33\times10^{-8}$, $6.99\times10^{-14}$ and $2.22\times10^{-16}$ as the number of intervals increased from 1024 to 8192. To avoid subtracting nearly equal total accelerations the differential calculation subtracts each term separately. The small threshold estimates use the analytic kernels at large R and bisection. The thresholds are indicative model values, not rigorous interval bounds.
