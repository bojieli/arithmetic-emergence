# The binding shift and the free clock have different velocity laws

At 0.68c the free carrier's phase along its trajectory advances at about 73% of its rest rate. The **detuning from binding** grows to about 8.7 times its rest value in the traveling envelope calculation. This detuning is small. For harmonic 1 at ε = 1/8, binding subtracts 0.00001449 from a moving free rate of 0.340681. The total clock still slows down.

The calculation uses the measured-model dispersion and coupling of the five-residue affine lattice. It predicts a family of stationary envelopes in traveling coordinates at fixed laboratory action. It does not simulate accelerating a microscopic object or prove that these profiles exist in the full dynamics.

## Compute a moving carrier before expanding

Let p point along the untwisted W direction. Put $K=K_0ε^2$, $J=1+K_0-K$, $K_0=0.20890894205034952$ and $h=0.2ε$. With $q=hp$ the spatial eigenvalue is

$$
λ=K l_r+4K\sin^2(q/2)+4J\sin^2(5q/2).
$$

Here $l_r$ is the lowest five-cell magnetic eigenvalue of the unit-weight short transverse hops. To compute the transverse curvature, twist the short hops by a transverse Bloch phase and retain the long-hop contribution separately. The two transverse directions agree by magnetic Fourier symmetry. Let $L_r$ be the coefficient of squared Bloch phase in the expansion of $l_r$.

Write $a=f'(A)$, $b=f'(B)$, with $f'(u)=0.2\log|u|-0.8$, $A=84.79318771573914$ and $B=35.209983648649875$. The four-tick neutral shape is $e=2(1,η,η,1)/(1+η)$ for $η=1+0.04a$. For a reduced mean Φ, the physical mean deviation at tick n is $εe_nΦ$. To linear order set

$$
x=2+0.04[a-λ(1-2γe_0Φ)],\qquad
y=2+0.04[b-λ(1-2γe_1Φ)],\qquad γ=0.001.
$$

The exact zero-field four-tick trace and its first variation follow from

$$
F=\tfrac12[(xy-2)^2-(x-y)^2]-1,\qquad Ω=\arccos F/(4h).
$$

Select p on the lower branch by solving $Ω_p=v$. In coordinates $z=W-vt$ the phase frequency at the carrier is $Ω-vp$. The term linear in envelope momentum cancels by stationarity. Its longitudinal and transverse quadratic coefficients are

$$
D_\parallel=\tfrac12(Ω_{λλ}λ_p^2+Ω_λ λ_{pp}),\qquad
D_\perp=Ω_λ ε^2(J+0.04K L_r).
$$

The attractive coupling is $α=-Ω_Φ=F_Φ/[4h\sqrt{1-F^2}]$ at zero field. For a uniform physical time-mean S, $\partial Ω/\partial S=-α/ε$. The derivative of the trajectory phase at fixed v is the same because $(Ω_p-v)\,dp/dΦ=0$. Differentiating a rest-frame kinetic law and imposing a prescribed boost would bypass this critical dependence on p.

## The moving scalar field

Let $E_j=\langle e^j\rangle$, $Z=1/\langle 1/(e_ne_{n+1})\rangle$, $B_s=E_2(J+0.04K)$, $c^2=B_s/Z$ and $Γ=(1-v^2/c^2)^{-1/2}$. For a stationary profile moving at speed v, $\partial_t^2Φ=v^2\partial_z^2Φ$. The proposed scalar envelope therefore obeys

$$
-B_s(Δ_\perp+Γ^{-2}\partial_z^2)Φ+ε^2E_6Φ^5=α|ψ|^2.
$$

The linear part has Fourier response $[B_s(k_\perp^2+Γ^{-2}k_z^2)]^{-1}$. Its real-space kernel is

$$
G_v(x_\perp,z)=\frac{Γ}{4π B_s\sqrt{|x_\perp|^2+Γ^2z^2}} .
$$

This follows by changing the longitudinal integration variable in the Fourier inverse. It requires subsonic translation and neglects radiation and higher spatial derivatives. The fifth-power term is retained in the numerical solve.

The charged equation in the same frame is

$$
[-D_\perp Δ_\perp-D_\parallel\partial_z^2-αΦ]ψ=-νψ.
$$

The moving phase rate is $Ω-vp-ν$. We use the positive eigenfrequency deficit ν, not the total binding energy per action.

## Fixed action determines the size

The laboratory action is $I=\int|ψ|^2 d^2x_\perp dz$. Stretch the scalar coordinate to $z'=Γz$. The integral in stretched coordinates is ΓI. Keeping this Jacobian is essential. Choose

$$
R=\frac{4π B_s D_\perp}{α^2 ΓI},\quad
Φ_0=\frac{D_\perp}{αR^2},\quad
ψ_0^2=\frac{B_sD_\perp}{α^2R^4}.
$$

Use coordinates $(x_\perp,z')/R$ and amplitudes $a=ψ/ψ_0$, $b=Φ/Φ_0$. Then

$$
-(Δ+δ\partial_3^2)a-ba=μa,\qquad
-Δb+βb^5=a^2,\qquad \int a^2 d^3x=4π,
$$
$$
δ=Γ^2D_\parallel/D_\perp-1,\qquad
β=ε^2E_6Φ_0^4R^2/B_s,\qquad
ν=|μ|D_\perp/R^2.
$$

For finite ε this is a genuinely axisymmetric problem. The resulting frequency ratio is

$$
\frac{ν(v)}{ν(0)}
=\frac{|μ(v)|}{|μ(0)|}Γ^2
\left[\frac{α(v)}{α(0)}\right]^4
\frac{D_\perp(0)}{D_\perp(v)} .
$$

In the soft limit the free dispersion approaches a relativistic square root, while the chosen edge coupling gives a frequency response proportional to Ω. Thus the ratios of the transverse coefficient, longitudinal coefficient and coupling approach $Γ^{-1}$, $Γ^{-3}$ and Γ respectively. Consequently $R/R_{rest}\to Γ^{-4}$ and $Φ_0/Φ_{0,rest}\to Γ^6$. The sextic parameter grows relative to rest as $Γ^{16}$ but vanishes as $ε^2$ for fixed subsonic speed and action. If the solutions approach the same normalized shape, **the predicted binding ratio approaches $Γ^7$**. The result depends on how the field couples. In this scaling formula a coupling ratio $Γ^{-1}$ would instead produce $Γ^{-1}$ for the detuning when the shape factor tends to one.

## Numerical results

Fix each harmonic's laboratory action to the [round 126 reference](../../round126/scale/report.md), 361340.22258 for harmonic 1 and 283697.17749 for harmonic 2. The table uses v = 0.68c. The ordinary dilation factor is 0.733212 and $Γ^7=8.777940$.

| ε | Free phase ratio, harmonic 1 | Binding ratio, harmonic 1 | Binding ratio, harmonic 2 | Harmonic 1 binding ratio at quarter action |
|---|---:|---:|---:|---:|
| 1 | 0.72865 | 5.77864 | 6.04053 | 10.42698 |
| 1/4 | 0.73300 | 8.51972 | 8.54047 | 8.84631 |
| 1/8 | 0.73316 | 8.71159 | 8.71704 | 8.79475 |
| 1/32 | 0.73321 | 8.77375 | 8.77410 | 8.77899 |

At ε = 1/8, harmonic 1, the binding ratios at 0.25c and 0.50c were 1.25342 and 2.73640. At 0.68c the transverse and longitudinal kinetic coefficients were 0.95104 and 0.51023, against rest values 1.29737 and 1.29748. The coupling rose from 0.00046468 to 0.00063392. The rms extent per transverse axis dropped from 1348.54 to 391.14 and the axial extent from 1348.59 to 286.58. The detuning rose from $1.6632\times10^{-6}$ to $1.4489\times10^{-5}$. These are stationary solutions at the same action, with different full energies and momenta.

At ε = 1 and the same speed, the first harmonic has $δ=-0.173$ and β = 178.98. At ε = 1/8 they become −0.00204 and 0.44229. The difference between the two action settings at the coarsest scale reflects the sixth-power response. Its influence becomes small in the weak limit. Across 64 cases the largest computed peak reduced mean was below 0.055, within the specified sensitivity threshold of 0.1.

## Numerical checks and limits

Solve with mass-constrained Newton iteration on a log-radius mesh and even Legendre modes through degree six. Angular integration uses Gauss–Legendre quadrature. The weak form keeps the longitudinal gradient term, including the radial-angular cross derivatives. The outer boundary uses the decaying harmonic condition for each scalar multipole. The charged tail has a natural boundary at the distant cutoff. No angular mode of the neutral field is frozen to a fixed shape.

Increasing angular degree from four to six changed the detuning by at most $1.14\times10^{-7}$ relatively. Halving log-radius spacing from 0.02 to 0.01 changed it by at most $4.64\times10^{-5}$. Restricting the stretched problem to radial functions changed it by up to 0.596%. Finite differences of the transfer formula verified the coupling and longitudinal Hessian within $5.7\times10^{-7}$ relatively. A clean rerun reproduced the JSON byte for byte.

These checks measure numerical sensitivity within the assumed envelope equation. They do not bound corrections from the nonlinear saturation of the edge coupling, finite-amplitude scalar kinetics, higher dispersion, motion-induced radiation, or instability. The large ratio is a testable prediction for a detuning that is very small compared with the carrier. Establishing it in a microscopic moving bound state remains open.

Run `shasum -a 256 -c protocol.sha256` and `python3 run.py` using Python 3 and a C++17 compiler. Each row of results.json includes coefficients, physical scales, shape diagnostics and mesh comparisons.
