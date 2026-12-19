# Linear tensor exchange for the Gaussian clocks

**Both clocks recover equal self-energy and inertia shifts and the full leading light deflection under universal massless spin-2 exchange.** A Lorentz-invariant control with a different trace coefficient retains the inertia result and loses one quarter of the bending. This separates two tests of the exchange law. The assumed Lorentz symmetry already implies the inertia result, so numerical agreement checks the implementation.

## Source and exchange assumptions

Work on Minkowski space with signature $(-+++)$ and light speed one. Write $a=0.1$, $\omega^2=1+(\pi j/6)^2+3a$, $A=\omega^2+a/2$ and $f=\exp(-ar^2/2)$. For the round 23 free clock $f e^{i\omega t}$ with potential $f^2[1+(\pi j/6)^2+a-a\log f^2]/2$, the four-dimensional rest stress is

$$
T^{00}=(\omega^2-a+a^2r^2)f^2,\quad T^{0i}=0,\quad
T^{ij}=[a^2 x_i x_j+(a-a^2r^2)\delta_{ij}] f^2.
$$

We keep the internal label fixed and couple to the effective four-dimensional stress only. Fourier transformation with kernel $e^{-i\mathbf p\cdot\mathbf x}$ gives

$$
F=(\pi/a)^{3/2}e^{-p^2/(4a)},\quad
\widehat T^{00}=(A-p^2/4)F,\qquad
\widehat T^{ij}=(p^2\delta_{ij}-p_i p_j)F/4 .
$$

Consequently $p_i\widehat T^{ij}=0$ and integrated stresses vanish. The monopole is $M=A(\pi/a)^{3/2}$. No external confining stress is required for these free solutions.

Assume universal linear exchange between conserved sources in four dimensions. With Newtonian calibration $\kappa=4\pi G$, use the bilinear numerator

$$
B_c(T,U)=\frac{T^{\mu\nu *}U_{\mu\nu}-c\,(\mathrm{tr}\,T)^*\,\mathrm{tr}\,U}{1-c}.
$$

The massless spin-2 value is $c=1/2$. As a separate control $c=1/3$ represents the linear zero-mass limit of massive Fierz–Pauli exchange on conserved sources. We omit finite-range effects and nonlinear screening. Both have $B_c=\rho_1\rho_2$ for real static dust. The projector and the differing bending predictions are discussed in [Hinterbichler, Theoretical Aspects of Massive Gravity, §§2–3](https://arxiv.org/pdf/1105.3735#page=28).

## Uniform motion and self-interaction

Boost along x with $\Gamma=(1-v^2)^{-1/2}$. Write $U=\Lambda\widehat T\Lambda^t$ for the boosted components. Their wavevector is $k^\mu=(\Gamma v p_x,\Gamma p_x,p_y,p_z)$, hence $k_\mu U^{\mu\nu}=0$ and $k_\mu k^\mu=p^2$. Longitudinal propagator terms therefore decouple. For this nonradiating translating source, eliminating the field gives the first correction to the action per unit time

$$
L_1(v)=\frac{\kappa}{2\Gamma}\int
\frac{B_c(U,U)}{k_\mu k^\mu}\frac{d^3p}{(2\pi)^3}
=\frac{L_1(0)}{\Gamma}.
$$

The half avoids double counting self-interaction. Two spatial transforms supply $\Gamma^{-2}$ and the momentum measure supplies $\Gamma$. The numerator is invariant, including the negative contribution $-2\sum_i|U^{0i}|^2/(1-c)$. Thus both the flux and spatial stress participate in the boost cancellation.

Assume a smooth continuation of the translating equilibrium at fixed phase charge. Subtracting the carrier phase rate times charge makes the unperturbed action stationary with respect to frequency and shape. Their first-order changes then drop out. The reduced Lagrangian is $-(M-L_1(0))/\Gamma+O(\kappa^2)$, so $H=M_{\rm in}=M-L_1(0)+O(\kappa^2)$ at rest. This compares rest energy to the quadratic velocity coefficient. Testing gravity sourced by binding energy itself would require the next order in the field.

For an independent static integral use the two transverse stress eigenvalues $p^2F/4$ and the half-Gaussian radial moments $\langle p^2\rangle=a$, $\langle p^4\rangle=3a^2$. Then

$$
\frac{L_1(0)}{\kappa}=
\frac{(\pi/a)^3\sqrt{\pi a/2}}{4\pi^2}
\left[A^2+\frac{6c-2}{1-c}\frac{Aa}{4}
+\frac{3-9c}{1-c}\frac{3a^2}{16}\right].
$$

## Light at finite impact parameter

For a straight zeroth-order null ray along z, the probe stress is traceless. The metric combination $h_{00}+h_{zz}$ is the convolution of $T^{00}+T^{zz}$ with $2G/[(1-c)r]$. Integrating the metric along z and applying half a transverse derivative gives the deflection. Equivalently use the transverse Laplacian of the integrated Green function, $-4\pi\delta^{(2)}$, then radial symmetry and a disk integral. The derivative removes the additive divergent constant of an infinite ray. For impact parameter $b>0$ the inward angle is

$$
\theta(b)=\frac{2G}{(1-c)b}\int_{\rho<b}(T^{00}+T^{zz})\,d^2\rho\,dz
=\frac{2GM}{(1-c)b}(1-e^{-ab^2})+O(G^2).
$$

Here the projected integrand before z integration is $(\omega^2+a^2z^2)e^{-a(\rho^2+z^2)}$. Exterior bending approaches $4GM/b$ for $c=1/2$ and $3GM/b$ for $c=1/3$. The exterior pressure monopole vanishes. The finite-size profile probes the pressure and density together. The same calibration gives exterior spatial metric parameter $\gamma=c/(1-c)$.

## Numerical controls

Run Python 3 on run.py in this directory to regenerate results.json. Simpson integration uses 32×16 and 64×32 intervals in $p/\sqrt a\in[0,10]$ and $|p_x|/p\in[0,1]$. The code boosts all components independently, reconstructs the propagator denominator and checks conservation after dividing out F. For $v=0.002,0.004,0.2,0.6,0.9$, maximum fine-grid conservation residual was $2.5\times10^{-14}$ or smaller and the ratio $L_1(v)/L_1(0)$ differed from $1/\Gamma$ by less than $3\times10^{-15}$. Changes of the static bracket under refinement were below $2\times10^{-15}$.

| j | c | M | $L_1(0)/\kappa$ | $(M_{\rm in}-H)/L_1(0)$ | Same if flux deleted |
|---:|---:|---:|---:|---:|---:|
|0|1/2|237.71609|586.56636|$8.69\times10^{-11}$|7.64444|
|3|1/2|672.19086|4593.79202|$1.75\times10^{-11}$|7.86543|
|0|1/3|237.71609|567.30597|$-5.65\times10^{-11}$|5.92798|
|3|1/3|672.19086|4536.12912|$1.75\times10^{-11}$|5.97406|

The last two columns use Richardson extrapolation of $1+2[L_1(v)/L_1(0)-1]/v^2$ at the two smallest speeds. Deleting the flux in the contraction breaks covariance and would violate conservation if interpreted as a modified boosted source. It is a deliberately invalid diagnostic. The small full residuals reflect numerical cancellation.

Independent cylinder quadrature uses 128 and 256 intervals on each of $[0,b]$ and $[-9/\sqrt a,9/\sqrt a]$ for $b=0.5,2,5,10,20$. The largest mesh change of the projected fraction was $3.74\times10^{-7}$ and the largest fine-grid absolute error was below $2.49\times10^{-8}$. At $b=5$ the two angles divided by $GM$ are 0.734332 and 0.550749 for either clock. This quadrature checks the projection only. It takes the tensor propagator and geometric-optics law as inputs.

This benchmark assumes the spacetime, exchange kernel and universal coupling. It derives no tensor mode from the arithmetic or rotor dynamics and makes no stability, uniqueness or nonlinear completion claim.
