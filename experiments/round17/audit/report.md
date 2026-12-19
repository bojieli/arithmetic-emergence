# Audit of the bounded-speed selection argument

**Verdict.** A uniform bound on neutral axial group speeds forces a single scalar polynomial law to become linear on bounded spectral intervals whenever its degree times the lattice spacing tends to zero. The conclusion for a moving clock requires two more restrictions. The **input** transverse eigenvalue after rescaling must stay in a compact positive interval and the packet must use bounded physical momentum. A finite measured rest frequency or a fixed group velocity alone does not enforce these restrictions. The argument does not produce an actual localized object, transverse mobility or a common metric for independently coupled fields.

## Precise statement with a quantitative bound

Use continuous time and the scalar equation $u_{tt}+F_h(K_h)u=0$, $K_h=L/h^2$. The positive-sign nearest-neighbor Laplacian L on the marked X,Y,W graph has spectrum in $[0,12]$. The neutral axial line samples the full symbol $t=4\sin^2(\theta/2)$ for $0\le\theta\le\pi$, with physical momentum $k=\theta/h$. Assume a *common* real polynomial of degree $d_h\ge1$, nonnegative on the spectrum, with $F_h(0)=0$ and $F_h'(0)=1$. Put

$$
P_h(t)=h^2 F_h(t/h^2),\qquad Q_h(t)=P_h(t)/t,\qquad Q_h(0)=1 .
$$

Suppose the physical neutral frequency is V-Lipschitz in k, uniformly in h, on the entire half-zone. A uniform derivative bound away from zeros suffices because the nonnegative square root is continuous and piecewise smooth with finitely many zeros. An infinite W axis or a continuum of twists is assumed. A bound at a few sampled momenta does not suffice.

The rescaled frequency $\sqrt{P_h(t)}$ is V-Lipschitz in θ and vanishes at zero. Since $\sqrt t\ge2\theta/\pi$, we obtain $0\le Q_h(t)\le \pi^2 V^2/4$ on $[0,4]$. By the [Markov polynomial derivative inequality on a rescaled interval](https://www.cslib.io/cslib-frontier/CslibFrontier/Foundations/Analysis/MarkovBrothersInequality.html), $\|Q_h'\|_\infty\le(d_h-1)^2\|Q_h\|_\infty/2$. Consequently, with $C_h=\pi^2 V^2[(d_h-1)h]^2/8$, for $0\le h^2x\le4$,

$$
|F_h(x)-x|\le C_h x^2,\qquad |F_h'(x)-1|\le 2C_h x .
$$

Indeed $F_h(x)=xQ_h(h^2x)$. Thus $h d_h\to0$ suffices for compact $C^1$ convergence. The proof needs only a uniform upper bound on neutral frequency divided by momentum. It does not require bounded velocities in charged sectors. The degree bound is sufficient, not necessary for every individual family.

Let $B_h=\lambda_h/h^2\to B\in(0,\infty)$ for the transverse eigenvalue in use. Then

$$
\omega_h(k)=\sqrt{F_h(B_h+4h^{-2}\sin^2(hk/2))}
\longrightarrow \sqrt{B+k^2}
$$

in $C^1$ on compact k intervals. For fixed $0<v<1$, a root of $\omega_h'(k)=v$ exists near $k_*=v\sqrt{B/(1-v^2)}$ by continuity and strict crossing in the limit. Every bounded sequence of such roots tends to $k_*$. The normalized comoving *carrier phase* $(\omega_h(k)-vk)/\omega_h(0)$ then tends to $\sqrt{1-v^2}$. If $B_h$ stays between two fixed positive bounds but has no limit, the same ratio follows by subsequences. A common polynomial in the total eigenvalue is crucial. Sector-dependent laws or matrix-valued wave systems are outside this statement.

## Two loopholes at fixed degree

1. **Wrong branch.** Even for $F_h(x)=x$, a second root has $hk\to 2\arccos v$. Its comoving phase divided by the rest frequency grows as $[2\sqrt{1-v^2}-2v\arccos v]/(h\sqrt B)$. The numerator is positive for $0<v<1$. At $B=\pi/6$, $v=0.6$, $h=1/729$, the low and high roots give 0.800000 and 490.881360. A velocity measurement is not a momentum filter.
2. **Hidden ultraviolet minimum.** Set $b=4-2\sqrt2$, the lower eigenvalue of the period-two XY matrix with diagonal 2,6 and off-diagonal −2 at zero twist. Take $F_h(x)=x(1-h^2x/b)^2+(h^2x/b)^2$. It has degree three, is nonnegative on the positive real axis, and has the required normalization. The neutral rescaled frequency is the Euclidean norm of $(2\sin(\theta/2)(1-t/b),ht/b)$; its derivative is uniformly bounded for $h\le1$. For the band $B_h=b/h^2$ the rest frequency is exactly 1. On compact momentum intervals $t=b+O(h^2)$ gives $\omega_h^2=1+O(h^2)$ with derivative $O(h^2)$. The band flattens. At $h=1/729$ the value at k=1 is 1.00000241. This example uses a fixed period, not a prescribed area refinement. It blocks inferring input compactness from a measured gap alone. A uniform lower bound $F_h(x)\ge c x$ on the tested spectrum plus a finite positive limiting frequency would also exclude the loophole.

## A growing-range counterexample with speed bound one

For odd d and $a=0.35$ use the Chebyshev polynomial $T_d(\cos\psi)=\cos(d\psi)$ and set

$$
P_h(t)=(1-a)t+\frac{6a}{d^2}[1-T_d(1-t/6)].
$$

This gives $P_h'(0)=1$ and $P_h(t)\ge(1-a)t$ on $[0,12]$. Odd d keeps the same lower bound even for $t>12$. Its graph range is d hops. Indeed the top power contains a nonzero coefficient on the displacement $W^d$, which no shorter word reaches. With $\psi=2\arcsin\sqrt{t/12}$, $\sqrt{P_h}$ is the Euclidean norm of

$$
(\sqrt{1-a}\sqrt t,\;\sqrt{12a}\sin(d\psi/2)/d).
$$

For neutral $t=4\sin^2(\theta/2)$ the absolute derivatives of these components are at most $\sqrt{1-a}$ and $\sqrt a$. In fact the axial speed bound holds for *every* transverse eigenvalue $0\le\lambda\le8$. Write $s=4\sin^2(\theta/2)$ and $t=s+\lambda$. Then $\sin^2\theta=s(1-s/4)\le t(1-t/12)$ by concavity in t and evaluation at $s,s+8$. Since $|\psi'|=|\sin\theta|/\sqrt{t(12-t)}$, the same bounds follow by continuity at the endpoints. The norm is therefore 1-Lipschitz. This concerns group speed, not a sharp causal front.

Set $h=1/n$ for odd n and $d=3n$. The physical range stays at three. For bounded x, $d\psi\to\sqrt{3x}$, so

$$
F_h(x)\longrightarrow 0.65x+0.35\frac{2}{3}(1-\cos\sqrt{3x}).
$$

The derivatives converge as well, by $P_h'(t)=1-a+a\sin(d\psi)/(d\sin\psi)$ with removable endpoint limits. The continuum law is nonlinear. At k=0.5 and $B=\pi/6$ its group speed is 0.516411 and normalized phase 0.838406, versus the relativistic 0.856341. This fixed-k witness avoids any ambiguity about which velocity root to choose. The limiting low branch at speed 0.6 gives 0.770518264.

| n | Identity law | d=3 | d=2 floor(√n)+1 | d=3n |
|---:|---:|---:|---:|---:|
|3|0.79937809|0.79669945|0.79669945|0.76962095|
|27|0.79999242|0.79996020|0.79950834|0.77050748|
|729|0.79999999|0.79999995|0.79998329|0.77051825|

The table holds the spectral input $B=\pi/6$ fixed as an idealized axial band. It does not recompute a finite-period magnetic eigenvalue. Any sequence with this same finite limit gives the same bounded-momentum dispersion limit. The counterexample establishes that a uniform bound on physical interaction range alone cannot replace a shrinking range in a theorem for all such polynomials.

## Reproduction

Run `python3 run.py` in this directory with the standard library. Results include six refinements, 4,097 sampled neutral momenta per Chebyshev case, 101 points for the compact bounds, and central-difference checks of selected velocities. The low root is bracketed by a scan at increments of 0.001 then bisected. The identity high root uses a separate bracket. These tests check implementations. The analytic bounds and fixed-momentum limit establish the claims independently of the sampling density.
