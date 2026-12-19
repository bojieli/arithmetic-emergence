# Autonomous successor and the cost of a rare error

**Question.** Can an undriven, homogeneous one-dimensional quantum lattice implement one increment per unit of time? We allow an initial particle at the origin but no switching schedule or precomputed target. A laboratory clock is still needed to select readout times. Below we work on the infinite chain, then use finite rings as numerical approximations. The goal is translation for arbitrary initial cells, not merely one transfer between special endpoints.

## A conditional obstruction

Take one orbital per cell, a real periodic momentum dispersion E, and unitary evolution $U_t(k)=\exp(-itE(k))$. Use momentum wavefunctions $\psi(k)=\sum_x c_x e^{-ikx}$, inner product with normalized measure $dk/(2\pi)$. A right step has multiplier $e^{-ik}$. If E is continuous on the circle, $U_t$ has zero winding by its global continuous lift. The desired step has winding −1. Thus no such Hamiltonian gives an exact successor in finite time. The same lift argument works for time-dependent scalar dispersions. Any finite hopping range, or absolutely summable translation-invariant hopping, yields continuous E. The obstruction actually gives operator norm distance 2 even allowing a constant phase, since the ratio has nonzero winding and attains −1.

For multiple orbitals the determinant of the whole propagator has a periodic logarithm from the integrated trace. This rules out a one-way shift of every orbital. The two opposite driven shifts in the pump experiment cancel their determinant winding. This argument alone does not imply any arbitrary zero-index walk is a single static exponential. See [Gross, Nesme, Vogts and Werner, index theory](https://arxiv.org/abs/0910.3675) for related background on strictly causal walks. We do not assume finite-time Hamiltonian evolutions have strictly finite propagation.

## Two exact identities, then a quantitative bound

For a particle starting in a single cell and continuously differentiable E, the observable X is $i\partial_k$. Hence

$$
\langle X\rangle=t\int E'(k)\frac{dk}{2\pi}=0,\qquad
\langle X^2\rangle=t^2\int |E'(k)|^2\frac{dk}{2\pi}=t^2 v^2.
$$

At positive integer time t let $p=P(X=t)$. On the missed outcomes the unnormalized first moment must be $-tp$. Cauchy–Schwarz then gives $t^2p^2\le(1-p)t^2(v^2-p)$, or

$$
p\le\frac{v^2}{1+v^2},\qquad E[X\mid X\ne t]= -\frac{tp}{1-p}.
$$

The bound concerns this initial state and this Hamiltonian class. No claim of optimal attainability within finite-range dispersions is needed. At 99% accuracy failures must average −99 cells at t=1. Reading only the modal cell would mask that cost. Zero velocity expectation need not mean that motion is absent.

## Construction and singular limit

Set $E_R(k)=2\sum_{r=1}^R(-1)^{r+1}\sin(rk)/r$. This is the [sawtooth Fourier series](https://mathworld.wolfram.com/FourierSeriesSawtoothWave.html) with a finite hopping cutoff. Each finite R is local in the sense of finite range, but the family has no uniform range. Its speed moment is $v^2=2R$ by orthogonality. At t=1 the omitted Fourier tail has squared normalized norm $2\sum_{r>R}r^{-2}\le2/R$. The bound $|e^{-ix}-e^{-iy}|\le |x-y|$ and projection on the orthogonal complement of the target imply

$$
1-2/R\le p_R\le 2R/(1+2R).
$$

At general positive integer t the lower bound becomes $1-2t^2/R$. Thus the one-step error scales as order $1/R$ even though every mean is exactly zero. The sequence tends in probability to a right step while its second moment diverges. One may not pass the expectation through this limit. For a control, use Fejér weights $1-r/(R+1)$. They yield $v^2=R(2R+1)/(3(R+1))$ and change the accuracy tradeoff.

|R|Raw series hit probability|Mean|Second moment|Fejér hit probability|
|---:|---:|---:|---:|---:|
|8|0.84923|0|16|0.73850|
|64|0.97939|0|128|0.96007|
|512|0.99739|0|1024|0.99487|

At R=512 the negative half of the raw distribution holds roughly 0.188% probability but contributes −1.20 cells to the mean. The positive half contributes +1.20. At t=1 the conditional mean of all missed outcomes is approximately −383 cells. A small field of view, saturation, or clipping negative positions invalidates this quantitative test. Measure the full distribution, or explicitly report censoring and calibrated bounds on omitted moments.

**Ideal nonlocal control.** The bounded measurable dispersion E(k)=k on [−π,π) gives an exact shift at integers but has a branch jump and hopping tails of order 1/r. At noninteger t the position probability on the line is $[\sin(\pi(t-x))/(\pi(t-x))]^2$. Its absolute first moment diverges. On a ring of N cells replace the denominator by $N\sin(\pi(t-x)/N)$. This yields 99.967% target probability at t=1.01 for large N but does not supply a free clock or a bounded-error mean in the infinite-line limit.

## Reproduction and scope

Run python3 run.py with clang++ available. static.cpp uses two inverse FFTs, one to evaluate the hopping dispersion and one to propagate the state. Across 92 rows on 32,768 and 65,536 cells it checks mass, the two finite-range moment identities to tolerances of 1e-8 and 1e-5, the probability bound, matched-size finite-range probabilities and exact finite-ring target probabilities for the discontinuous control. The predicted_second column is unused for type 2. The line identities are theorems, not consequences of discretization. A bounded detector, a different initial momentum distribution, nonuniform hopping, extra orbitals, environmental decoherence or driving can invalidate the hypotheses. The calculation establishes a locality and readout tradeoff in this particular family, not an impossibility theorem for all autonomous computation.
