# Can a lattice wave source a linear spin-two field consistently?

**Yes for the free scalar tested here.** An explicit local, symmetric energy and momentum tensor obeys all four conservation equations on the lattice. As a result, a linear spin-two field using the same differences can change gauge without changing the exchange amplitude. At short wavelengths the conserved tensor still differs substantially from its continuum value. Conservation and Lorentz symmetry are distinct tests.

## The derivative must act on the beat

Take continuous time, a cubic lattice of spacing $h$, signature $(+---)$ and free fields satisfying $\ddot A=\Delta_h A-m^2 A$ with the usual nearest-neighbor Laplacian. A plane wave has positive energy $E_p$ with

$$
E_p^2=m^2+\sum_i [2\sin(hp_i/2)/h]^2.
$$

Pair a wave of momentum $p$ with the conjugate of a wave of momentum $r$. The product oscillates at frequency $E_p-E_r$ and momentum $q=p-r$. At the midpoint between adjacent sites the spatial difference has symbol $i\,2\sin(hq_i/2)/h$. Define

$$
k=\left(E_p-E_r,\ \frac{2}{h}\sin\frac{h(p-r)}2\right),\qquad
s=\left(\frac{E_p+E_r}2,\ \frac1h\sin\frac{h(p+r)}2\right).
$$

Spatial sines act componentwise. Subtracting the two dispersion relations gives $2k\cdot s=0$ exactly. This identity also works for either sign of each frequency. It produces the symmetric tensor

$$
T^{\mu\nu}=2s^\mu s^\nu-\tfrac12(k^\mu k^\nu-\eta^{\mu\nu}k^2),
\qquad k_\mu T^{\mu\nu}=0.
$$

At fixed momenta the limit is the familiar bilinear scalar stress $P^\mu R^\nu+R^\mu P^\nu-\eta^{\mu\nu}(P\cdot R-m^2)$ with continuum on-shell four-momenta $P,R$. The second term of $T$ ensures this limit. It is independently conserved, so conservation alone leaves its coefficient undetermined. In the trace-half exchange with another conserved source $U$, this term contributes $-k^2\,\mathrm{tr}(U)/4$ to the numerator. That cancels the propagator denominator and gives a local contact interaction.

## A finite real-space construction

Assign diagonal components to sites, $T^{0i}$ to edges and off-diagonal spatial components to square centers. For fields $A,B$ denote the forward edge difference by $D_i^+$ and the backward difference by $D_i^-$. Use the equation of motion to obtain the site energy and outgoing edge flux

$$
T^{00}=\dot A\dot B+m^2 AB+
\frac12\sum_{i,\sigma=\pm}D_i^\sigma A\,D_i^\sigma B,\quad
T^{0i}=-D_i^+ A\,\overline{\dot B}_i-D_i^+ B\,\overline{\dot A}_i .
$$

The bars indicate means over the two endpoints. For a single real field take $A=B=\phi$ and divide all components by two. The energy density is then nonnegative.

For a displacement $d$ let $C_d(x)$ average the two products obtained by placing $A,B$ at $x+d/2,x-d/2$ and interchanging them. With $b_i$ one lattice step in direction $i$, the spatial tensor is

$$
T^{ij}=\frac{C_{b_i-b_j}-C_{b_i+b_j}}{h^2}
+\frac12\delta_i\delta_j(AB)
+\frac{\delta_{ij}}2(\partial_t^2-\Delta_h)(AB).
$$

Here $\delta_i$ differences adjacent values and deposits the result at their midpoint. Twice in the same direction it gives the site second difference. The two $C$ terms give $2s^i s^j$ by the cosine difference identity. This establishes locality without dividing by a momentum or solving a constraint across the grid. Momentum here is a conserved lattice charge. In the forward limit $T^{0i}/T^{00}=\sin(hp_i)/(hE_p)=\partial E_p/\partial p_i$, so this charge follows the group velocity.

We evaluated these real-space expressions independently on a periodic $7^3$ grid at $h=0.7$. Time derivatives came from the differential equation, with no time step. For two random real fields and their velocities, the largest absolute local continuity or momentum residual was $7.11\times10^{-15}$ or less. For a complex wave pair with mode indices $(3,-3,1)$ and $(-2,3,1)$, the real-space tensor agreed with the Fourier expression to within $1.44\times10^{-14}$ including all edge and square phases. Retaining the unwrapped beat momentum accounts for those phases across a zone boundary.

## What changes under a gauge transformation?

Write $w^\nu=k_\mu T^{\mu\nu}$. A pure gauge shift $k_\mu\xi_\nu+k_\nu\xi_\mu$ changes the source coupling by $2w^\nu\xi_\nu$. The diagnostic $W=\|w\|/(\|k\|\|T\|)$ uses Euclidean component norms, with a Frobenius norm for tensors. It measures the maximum normalized coupling over unit gauge vectors. As a direct example, compare two longitudinal completions of a linear tensor self-exchange,

$$
\mathcal A_\lambda=\frac{T:T-\tfrac12(\mathrm{tr}\,T)^2}{k^2}
+\lambda\frac{w\cdot w}{(k^2)^2},\qquad \lambda=0,1.
$$

The contractions in this expression use the Minkowski metric. We report $|k^2(\mathcal A_1-\mathcal A_0)|/\|T\|^2$. This normalization stays meaningful when the original amplitude vanishes.

For 1,024 momentum pairs drawn uniformly across the cubic Brillouin zone with $h=1$ and $m=0.6$, the maximum $W$ was $4.82\times10^{-16}$ or less and the maximum normalized exchange change was below $9.72\times10^{-17}$. The median relative tensor difference from continuum stress was **0.643**.

Three controls isolate why the cancellation works.

- Substituting centered spatial derivatives $\sin(hp_i)/h$ separately for each scalar momentum in the continuum tensor gave median $W=0.365$ and median exchange change 0.116.
- Substituting the individual dispersion momenta $2\sin(hp_i/2)/h$ reduced median $W$ to 0.118. The difference of those two momenta generally differs from the derivative acting on their product.
- Retaining the exact tensor and replacing the divergence symbol by $\sin(hq_i)/h$ gave median $W=0.281$. Replacing it by $q_i$ gave 0.0728. These are symbol mismatch tests with fixed component phases.

In a separate refinement check we held 512 momentum pairs fixed in $[-1.2,1.2]^3$ per wave. Reducing $h$ from 1 to $1/32$ lowered median relative tensor error from 0.129 to 0.000135. The centered-vertex control's median $W$ fell from 0.0594 to 0.0000578. Both converge quadratically, as expected from the sine expansion. A low-frequency test alone could miss this distinction.

## Limits of the result

These positive-frequency massive beats probe **virtual exchange**. Define the complex vector $z(p)=(m,(e^{ihp_i}-1)/h)$ with three spatial entries. Its norm is $E_p$. The reverse triangle inequality gives $|E_p-E_r|\leq\|z(p)-z(r)\|=\|\mathbf k\|$. For positive mass, equality requires identical vectors because the first components agree. Therefore every nontrivial tested transfer is spacelike. No propagating gravitational radiation was generated here.

The construction assumes a matched linear gauge law and a prescribed wave equation. It does not select the trace coefficient, derive dynamical gravity, or establish conservation for interacting matter, finite time steps or metric backreaction. Reproduce with `python3 run.py` using the standard library. The deterministic seed is 25071.
