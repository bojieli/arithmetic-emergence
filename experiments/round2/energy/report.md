# Can a finer clock identify energy?

**Finding.** For one resolved scalar oscillator, two carefully chosen offsets can select the continuous generator from a bounded family even with phase error. No finite set of offsets gives uniform noise tolerance for unbounded windings. Even the entire undriven displacement trajectory leaves the overall energy scale free.

## What is measured

Use one tick as the time unit. Take a known nonzero mode of the scalar update with cosine $C=1-L/8=\cos\theta$, $0<\theta\le\pi/2$, and put $b=\sin\theta$. Here $L$ denotes its Laplacian eigenvalue. The tick matrix in displacement and centered velocity is

$$
U=\begin{pmatrix}\cos\theta&1\\-b^2&\cos\theta\end{pmatrix}.
$$

In variables $(bq,p)$ this is a rotation. Every autonomous real linear generator on this two-dimensional mode exponentiating to $U$ commutes with it, hence in these variables is a scalar identity plus a multiple of the quarter-turn matrix. Determinant one forces the real scalar term to vanish. Clockwise angular rates are therefore $\omega_k=\theta+2\pi k$ for integers $k$. We test the positive-energy candidates $0\le k<N$. The zero mode, unresolved degeneracies and arbitrary driven or hidden-state interpolation fall outside this identification.

Prepare $(q,p)=(1,0)$. Then $q(t)=\cos(\omega_k t)$. One phase offset $t$ uses either quadrature readout or two real samples at $t$ and $t+1$, because

$$
\sin(\omega_k t)=\frac{q(t)\cos\theta-q(t+1)}{\sin\theta}.
$$

Subtracting the known principal phase leaves $kt$ modulo one **in turns**. This requires calibrated fractional times. The error bound below concerns recovered phase. Raw amplitude errors are amplified near zero frequency, and timing errors scale in phase as $|\omega_k|\,|\delta t|/(2\pi)$.

## Sharp design for bounded winding

For offsets $t_1,\dots,t_s$, write $\|x\|_{\mathbb T}$ for distance to the nearest integer. The minimum separation in the worst coordinate is

$$
d=\min_{1\le j<N}\max_i\|j t_i\|_{\mathbb T}.
$$

Independent coordinate errors strictly below $d/2$ permit unique decoding. At $d/2$ an adversary can choose the midpoint of a closest pair. One offset has $d\le1/N$ by the circle gap bound, attained by $1/N$.

**Two-offset theorem.** For $N=m(m+1)$, $m\ge2$, the optimal value is $1/(m+1)$. The offsets $1/m$ and $1/(m+1)$ attain it. Coprimality gives every residue pair once on the rectangular torus grid. To prove optimality, suppose the separation exceeds $1/(m+1)$. Center an open square of side $d$ at each phase pair on the unit torus. The interiors are disjoint. Each vertical line intersects at most $m$ interiors since their vertical sections each have length $d$. Integrating the count over horizontal position gives $Nd\le m$, a contradiction.

## Exact aliases and finite precision

Rational offsets in lowest terms leave precisely the aliases separated by multiples of the least common multiple of the denominators. One irrational offset is injective for unbounded integers in exact arithmetic. Nevertheless partitioning the $s$-torus into $M^s$ equal boxes forces two among the first $M^s+1$ windings to be closer than $1/M$ in every coordinate. No fixed finite schedule provides a positive worst-case margin on the infinite family. A finite schedule of machine timestamps expressed as rationals also has a finite exact alias period.

## Numerical results

Run `python3 run.py` here to regenerate `results.json`. The script enumerates all winding differences using rational arithmetic for five sizes from $N=20$ to $4160$. For the irrational offset it brackets $\alpha=(\sqrt5-1)/2$ by verifying the signs of $x^2+x-1$ at rational endpoints $10^{-20}$ apart. An error allowance $N\times10^{-20}$ bounds the gap and certifies the minimizing difference.

| Offsets in ticks, $N=4160$ | Minimum separation in turns | Closest winding difference |
|---|---:|---:|
| $1/4160$ | $1/4160$ | 1 |
| $1/64,1/65$ | $1/65$ | 64 |
| $1/64,1/128$ | 0 | 128 |
| $\alpha$ | 0.00017307027 | 2584 |

A separate simulation used $\theta=\pi/3$ and **four real displacement samples** per candidate for the two coprime offsets. The largest phase extraction error was below $8.5\times10^{-13}$ turns. Adding alternating signed phase errors of $0.49/65$ turns recovered all 4,160 windings by rounding the two residues and applying the Chinese remainder theorem. This is 98% of the sharp error threshold. It is a controlled synthetic test, with no experimental jitter injected.

## Why knowing the generator still leaves an energy scale

With canonical momentum $P=Mp$, any positive mass normalization $M$ gives

$$
H_{k,M}=\frac{\omega_k}{2b}\left(\frac{P^2}{M}+M b^2q^2\right).
$$

Hamilton's equations in observed $(q,p)$ are independent of $M$. At the same observed preparation, energy scales with $M$. The code obtains identical free traces with masses $1/8,1,8$ and principal energies $0.0566812,0.453450,3.62760$ in the chosen units. This freedom persists even with continuous passive observations. Holding the canonical form fixed in measured variables would already impose a normalization.

A calibrated unit impulse in canonical momentum applied at rest gives displacement $1/M$ after one tick, independent of winding. The three responses are $8,1,1/8$. Thus an active calibration and fractional timing answer different questions. The former requires an independently known coupling to the probe. A physical tick duration is also needed to express rates in inverse seconds.
