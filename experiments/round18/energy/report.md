# Internal localization at fixed charge and internal momentum

**Classification for the candidate parameters.** At circle length 12 and $\alpha=0.1$, the homogeneous internal modes $|r|\le1$ are constrained local energy minima at fixed charge and internal momentum. They minimize over all shapes if the squared field norm is also held at its initial value. Every $|r|\ge2$ admits arbitrarily small mixed-mode perturbations that lower the energy even with the same norm, charge, momentum and winding. In particular $r=3$ has such a direction. At fixed charge and momentum alone the energy is unbounded below for **every** mode. These are variational statements about initial data.

## Invariants and the Gaussian

Let $u=\phi$, $p=\partial_t\phi$ on $\mathbb R^3\times(\mathbb R/L\mathbb Z)$, $L=12$, $q=2\pi/L$. Use the real inner product on complex functions, integrating over both factors. For the proposed equation $u_{tt}=\Delta_x u+u_{ss}-(1-\alpha\log |u|^2)u$ the conserved energy, charge and signed internal momentum are

$$
2E=\|p\|^2+\|\nabla_xu\|^2+\|u_s\|^2+
\int |u|^2(1+\alpha-\alpha\log |u|^2),\quad
Q=\langle p,iu\rangle,\quad P=\langle p,u_s\rangle .
$$

The sign of P is chosen to give $P=kQ$ for the waves below. The identities follow by integration by parts for regular decaying solutions. Assume finite integrals with $0\log0=0$. Write $M=\|u\|^2$, which generally varies in time. For $u_0=e^{-\alpha |x|^2/2+iks}$, $k=rq$, $p_0=i\omega u_0$, $\omega=\sqrt{C+k^2}$, $C=1+3\alpha$, the solution is $e^{i\omega t}u_0$. Consequently

$$
M_0=L(\pi/\alpha)^{3/2},\qquad Q=\omega M_0,\qquad
P=kQ,\qquad E_0/M_0=\omega^2+\alpha/2 .
$$

## Lower bound allowing general mixed modes

Take $v=k/\omega$, $\beta=1-v^2=C/\omega^2$, $J=\langle iu,u_s\rangle$. Complete the square in $2(E-vP)$ to get $\|p-vu_s\|^2+\beta\|u_s\|^2$ for its temporal and internal terms. With $A=|u|$, Cauchy–Schwarz and the radial/phase decomposition bound this below by

$$
\frac{(Q-vJ)^2+\beta J^2}{M}+\beta\|A_s\|^2
=\frac{\beta Q^2+(J-vQ)^2}{M}+\beta\|A_s\|^2 .
$$

In the second term one uses $J^2\le M(\|u_s\|^2-\|A_s\|^2)$, valid also with zeros by applying the pointwise decomposition off the zero set. Drop the nonnegative phase cost in the three unbounded directions.

Use probability measure $d\nu=M_0^{-1}e^{-\alpha|x|^2}dx\,ds$ and write $A=\sqrt{M/M_0}e^{-\alpha|x|^2/2}f$, $\int f^2d\nu=1$. Put $m=M/M_0$. Integration by parts gives

$$
\frac{\|\nabla_xA\|^2-\alpha\int A^2\log A^2}{M}
=3\alpha-\alpha\log m+\int |\nabla_x f|^2d\nu-\alpha\,\mathrm{Ent}_\nu(f^2).
$$

Here $\mathrm{Ent}_\nu(H)=\int H\log H\,d\nu-(\int H\,d\nu)\log\int H\,d\nu$. The sharp circle inequality is $\mathrm{Ent}(f^2)\le (2/q^2)\int |f_s|^2$ for normalized circle measure, by rescaling [Émery and Yukich, p. 173](https://www.numdam.org/article/SPS_1987__21__173_0.pdf#page=2). Perturbing a constant by $\epsilon\cos(qs)$ attains this ratio in the limit. The Gaussian factor gives $\mathrm{Ent}(f^2)\le\alpha^{-1}\int |\nabla_x f|^2$. To see the constant, evolve $H=f^2$ by the stationary Gaussian averaging semigroup with generator $\Delta-2\alpha x\cdot\nabla$. Entropy dissipates at rate $\int |\nabla H_t|^2/H_t$. Differentiating the Gaussian average multiplies the input gradient by $e^{-2\alpha t}$, so Cauchy–Schwarz bounds the rate by $e^{-4\alpha t}\int |\nabla H|^2/H$. Integrate to equilibrium. The product bound follows by conditioning on s and applying the circle inequality to the root mean square in x, whose squared derivative is bounded by the mean squared derivative. These calculations can first use compact smooth amplitudes, regularizing zeros, then approximate by cutoffs and smoothing for finite gradient and absolutely integrable entropy. In particular the final bound requires no second moment assumption.

Putting the estimates together yields

$$
2E\ge 2vP+\frac{\beta Q^2}{M}
+ M(C+\alpha-\alpha\log m)
+\frac{(J-vQ)^2}{M}
+(\beta-2\alpha/q^2)\|A_s\|^2.
$$

At the specified Gaussian all inequalities saturate. For $r=0,1$ the margin $\beta q^2-2\alpha$ is 0.074156 and 0.026409 respectively. Thus additional internal amplitude variation costs energy at $M=M_0$. No separability was assumed for the competitor.

## Escape barrier and runaway

With these nonnegative margins, $2(E-E_0)/M_0\ge b(m)-b(1)$ at fixed Q,P, where

$$
b(m)=C/m+m(C+\alpha-\alpha\log m),\quad b'(m)=C(1-m^{-2})-\alpha\log m.
$$

The derivative vanishes at 1 with $b''(1)=2C-\alpha>0$. It is negative below 1, positive until its second root near 442413.392, then negative. This follows by differentiating once more. In particular, continuous evolution from $m=1$ reaching either $1/2$ or 2 requires at least $0.30568528 M_0$ extra energy. Crossing the second root would cost at least $22119.3196 M_0$ extra. These are lower bounds only. They do not establish compactness, global existence, or orbital stability. The margin controls the squared internal amplitude gradient throughout the well at fixed Q,P.

For **any** r, use $u=\sqrt m\,u_0$, $p=i\omega u/m$. This preserves Q and P exactly while

$$
2E/M_0=\omega^2/m+m(\omega^2+\alpha-\alpha\log m)\to-\infty.
$$

The mass barrier in the low harmonics is compatible with this global runaway because the path first climbs in energy. An energy minimum at fixed M alone would not be a dynamical conservation argument.

## Exact charge and momentum compensation in a concentrating family

For $0<\epsilon<1$ take

$$
u_\epsilon=u_0 f(s)\exp[i(y\epsilon/q)\sin(qs)],\quad
f=\frac{1+\epsilon\cos(qs)}{D},\quad D^2=1+\epsilon^2/2.
$$

Here $u_\epsilon$ denotes the perturbed field. The positive periodic modulation preserves M and winding. Put $j=J/M_0-k=y\epsilon^2/D^2$ and $V=\|u_s-i(k+j)u\|^2/M_0>0$. Set

$$
p=i\omega u-\frac{\omega j}{V}\left(u_s-i(k+j)u\right).
$$

The vector in parentheses is orthogonal to iu. The corrective term changes P by exactly $-\omega j M_0$ while leaving Q unchanged. This p minimizes kinetic energy for the prescribed field and charges by orthogonal projection. With normalized circle average denoted by brackets,

$$
2(E-E_0)/M_0=V+j^2+2kj+\omega^2 j^2/V-\alpha\langle f^2\log f^2\rangle,
$$

where $V=\epsilon^2[q^2/2+y^2(1/2+3\epsilon^2/8)]/D^2-j^2$. Hence

$$
\frac{4(E-E_0)}{M_0\epsilon^2}
=q^2+y^2+4ky+\frac{4\omega^2y^2}{q^2+y^2}-2\alpha+O(\epsilon^2).
$$

Choose $y=-kq^2/(2\omega^2)$. The constant term is at most $\beta q^2-2\alpha+y^2$, with $y^2\le q^4/(16C)$. At $|r|=2$ this upper bound is already below −0.047 and decreases if the uniform bound on $y^2$ is used for all larger modes. Thus the entire remaining integer family admits strict energy descent at arbitrarily small amplitudes. The sign of the sufficient low-mode margin alone would not prove descent. The explicit compensation handles the momentum constraint, including its second-order contribution.

| r | Lower-bound margin | Trial quadratic coefficient | Energy change per M₀ at ε=0.9 |
|---:|---:|---:|---:|
|0|0.074156|0.074156|+0.015014|
|1|0.026409|0.028128|+0.008590|
|2|−0.051290|−0.049323|−0.002342|
|3|−0.105398|−0.104246|−0.010248|
|6|−0.168092|−0.167912|−0.019643|

At ε=0.9 the maximum-to-minimum internal density ratio is 361. This is an energetically allowed high-contrast competitor. It does not imply dynamical formation of a singularity, nor a stationary localized solution. The conserved charge, momentum and energy of a perturbation are distinct from those of a prescribed dissipative relaxation process.

## Verification

Run `python3 run.py`. The standard-library script integrates the unbounded Gaussian analytically and samples the circle at 256 and 1,024 midpoints for six amplitudes per mode. It independently sums the original kinetic, gradient and potential terms, checks the reduced energy formula, verifies normalized errors in M,Q,P below $10^{-12}$ and checks energy changes between meshes within $10^{-11}$. The analytic sign proof, not the finite sample, establishes the result for all integer r.
