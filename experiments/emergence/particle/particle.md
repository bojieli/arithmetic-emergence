# Can one scalar wave hold a particle together?

The test asks whether a localized packet can persist in a homogeneous linear medium. It separates persistence near a fixed site, exact translation of a shape, and finite-time concentration along an arbitrary trajectory. Even a positive result for localization alone would leave particle interactions, inertial mass, and quantization unexplained.

Use $H=\mathbb Z^3$ with $(x,y,z)(a,b,c)=(x+a,y+b,z+c+xb)$ and the four right steps $X^{\pm1},Y^{\pm1}$ along the first two axes. With $A$ the adjacency operator and $L=4I-A$, set
$$
u_{t+1}+u_{t-1}=2(I-L_V/8)u_t,\qquad
L_V=L+V|\delta_e\rangle\langle\delta_e|.
$$
The free test takes $V=0$. The positive control $V=9$ explicitly marks the identity site. Counting measure and the four unitary shifts give $0\le L\le8I$.

## Infinite-volume exclusion of pinned packets

**Claim.** The free $L$ has no square-summable eigenvector. Partial Fourier transform in $y,z$ gives operators on the $x$ line
$$
(J_{k,l}a)_x=(4-2\cos(k+xl))a_x-a_{x+1}-a_{x-1}.
$$
For each fixed $l$ and energy $E$, the projection onto the $E$ eigenspace has rank at most two, since two consecutive values determine an entire solution. Moving the $x$ origin by one shifts $k$ by $l$. Thus the normalized $k$-average of the projection's diagonal has the same value at every $x$. Summing any finite number of these equal nonnegative averages gives at most two. They must vanish. Hence for almost every $k$ the projection vanishes on every basis vector. Integration in $l$ proves the claim. This argument allows $E$ to depend on $l$ alone.

**Consequence.** For every nonzero free trajectory bounded in $\ell^2(H)$ for $t\ge0$, the time-averaged squared amplitude in *every fixed finite set* tends to zero. To see this, set $\Omega=\arccos(I-L/8)$ and write
$$
u_t=\cos(t\Omega)u_0+\sin(t\Omega)v,\qquad
v=(\sin\Omega)^{-1}(u_1-\cos\Omega\,u_0).
$$
Initially use this formula on spectral windows $\Omega\ge\epsilon>0$. The time average of $\|\sin(t\Omega)v\|^2$ there tends to half the restricted squared norm of $v$. Boundedness of $u_t$ gives a bound independent of $\epsilon$, so $v$ exists in $\ell^2$ since zero is no eigenfrequency. Each site amplitude is now a Fourier coefficient of a finite atomless measure on the circle. In its squared modulus the Cesàro kernel $T^{-1}\sum_{t=0}^{T-1}e^{it(\theta-\phi)}$ tends to zero off the diagonal and is bounded by one. The product measure gives the diagonal zero mass. This proves the local claim. The global time average of $\|u_t\|^2$ tends to $(\|u_0\|^2+\|v\|^2)/2>0$ by the same trigonometric averaging. Consequently no fixed ball can retain a uniformly positive fraction for all late times. This excludes periodic localized oscillations as well. It permits intermittent returns.

## Motion

Let $\tau_g$ denote left translation, a symmetry of the right-step dynamics. An exact traveler obeys $u_{t+T}=\tau_g u_t$ for an integer $T>0$.

* For two compactly supported initial frames this is impossible except for zero. Choose the frame attaining the largest occupied $x=M$ across the pair, and evolve away from the other frame, using reversibility if necessary. After $j$ steps the outer plane $x=M+j$ contains exactly the original outer plane multiplied by $4^{-j}$ and shifted in $x$. Only the incoming horizontal neighbor can reach that plane. Translation after $T$ steps would preserve the outer plane norm.
* For any square-summable frames and central $g=(0,0,c)$, the recurrence gives $\cos(T\Omega)u_t=(\tau_g+\tau_{g^{-1}})u_t/2$. For each $l$, this forces the fiber spectral support into the finite root set of $\cos(T\arccos(1-E/8))=\cos(cl)$, a polynomial equation in $E$. The fixed-$l$ argument above rules out every such root.

**Stronger result using a spectral theorem.** For any $g\in H$, any $T\ge1$, and any fixed finite set $F$, a bounded free trajectory satisfies
$$
\lim_{N\to\infty}\frac1N\sum_{n=0}^{N-1}\sum_{p\in g^nF}|u_{nT+r}(p)|^2=0
$$
for every fixed offset $r$. Thus even packets with infinite square-summable tails cannot maintain a core moving by repeated translations, including bounded deviations from that path. In particular no nonzero square-summable exact traveler exists.

To prove this, use the two unitary operators $W_\pm=\tau_g^{-1}\exp(\pm i T\Omega)$. For fixed $l$ after Fourier transform in $z$, translations commute with the wave operators. For central $g$, translation is scalar on that fiber. Since the phase map has finite level sets, the fixed-$l$ absence of point spectrum above excludes eigenvectors of either $W_\pm$.

For noncentral $g$ there is an additional ingredient. For irrational $l/(2\pi)$, $4I-J_{k,l}$ is the critical almost Mathieu operator. Its spectrum is independent of $k$ by dense phase shifts and operator-norm continuity. It has Lebesgue measure zero by [Avila and Krikorian](https://arxiv.org/abs/math/0306382), also proved in [Jitomirskaya and Krasovsky](https://arxiv.org/abs/1909.04429). Hence the entire fixed-$l$ wave phase spectrum lies on a null subset of the circle, since $E\mapsto \exp(\pm iT\arccos(1-E/8))$ is Lipschitz on each $[1/m,8]$ and the endpoint adds just one point. Meanwhile $\tau_g$ on this fiber shifts $(x,y)$ by a nonzero vector with unimodular weights. Along each infinite orbit a diagonal phase change removes the weights, leaving a bilateral shift with absolutely continuous spectrum. If $W_\pm a=\xi a$, the commuting unitaries $\exp(\pm iT\Omega)$ and $\xi\tau_g$ agree on $a$ and therefore have identical spectral measures there by equality of all moments. Singularity and absolute continuity force $a=0$. Rational frequencies form a null set, so neither $W_\pm$ has point spectrum on the full group.

In the translated frame the cosine and sine solution is a sum of powers $W_\pm^n$ acting on fixed data. Apply the atomless time-average argument separately to each part. This proves the result. Arbitrary accelerating or irregular moving centers remain open here. The simulation below tracks even a freely chosen center over a finite horizon.

## Positive control with provable stability

In the splitting into the origin and its complement,
$$
L_9=\begin{pmatrix}13&-b^*\\-b&D\end{pmatrix},
\qquad 0\le D\le8I,\quad \|b\|=2,
$$
where $b$ indicates the four neighbors. Above 8 the Schur complement gives the single eigenvalue
$$
\lambda=13+\langle b,(\lambda-D)^{-1}b\rangle,\qquad 13<\lambda\le13.8.
$$
The right side decreases and is bounded by $13+4/(\lambda-8)$. The normalized mode $a$ has complement $-(\lambda-D)^{-1}b\,a_e$, so $|a_e|^2\ge25/29$. Expanding the resolvent in powers of $D/\lambda$ bounds the norm beyond word radius $R$ by $2|a_e|(8/\lambda)^R/(\lambda-8)$, since $D^j b$ reaches at most radius $j+1$. The mode oscillates as $\cos(t\arccos(1-\lambda/8))a$. Its frequency is real since $\lambda<16$. For the zero-centered-velocity initialization $u_1=(I-L_9/8)u_0$, every $\ell^2$ seed perturbation stays bounded by its initial norm at all times, by the cosine formula. This is neutral stability. The defect supplies the trapping site externally and the dynamics provides no attraction to the mode.

## Reproducible comparison

Run **python3 particle.py** in this directory with Python 3.10+ and clang++ supporting C++17. It builds particle.cpp in a temporary directory and writes particle.json. Breadth-first enumeration reaches word radius 50. Initial data are $u_0=\delta_e+\eta\delta_X$, $u_1=(I-L_V/8)u_0$. Through tick 48 support stays inside radius 49, leaving one more layer for all candidate ball centers. No periodic identification or reflecting boundary enters the data.

Use the two-frame density $\rho_t(p)\propto |u_t(p)|^2+|u_{t-1}(p)|^2$ normalized to sum to one. This measures displacement concentration across oscillatory zeros. Energy conservation is checked separately. The best ball maximizes the radius-one sum independently at each tick. Participation is $1/\sum_p\rho_t(p)^2$. Entries are arithmetic means over ticks 33 through 48.

| $V$ | $\eta$ | Origin ball | Best ball | Peak site | Participation |
|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 1.115% | 1.511% | 0.850% | 1305.76 |
| 0 | 0.1 | 1.102% | 1.485% | 0.855% | 1338.41 |
| 9 | 0 | 93.301% | 93.301% | 88.945% | 1.269 |
| 9 | 0.1 | 89.440% | 89.440% | 85.238% | 1.393 |

The invariant $\|u_t-u_{t-1}\|^2/2+\langle L_Vu_t,u_{t-1}\rangle/8$ follows by pairing the recurrence with $u_{t+1}-u_{t-1}$. Maximum relative drift was below $1.6\times10^{-12}$. A separate Python dictionary update verifies the center and peak for ticks 1 through 12 in all runs. After 36 normalized applications of $L_9$ to $\delta_e$, evaluating the full residual through radius 37 gives a Rayleigh quotient 13.43910116025, residual norm $4.18\times10^{-10}$ or less, center weight 0.952365, and angular frequency 2.318406 radians per tick. These are floating-point diagnostics. The infinite-volume existence and exclusion proofs above do not depend on measured thresholds.
