# Hearing a central period from one site

**Result.** In a known family of scalar networks, an unlabeled return trace determines the central period p, hence its prime factors. The first informative tick is exactly $2\lceil2\sqrt p\rceil$. At that tick the signal can already be exponentially small in the elapsed time. Restricting the **frequency band** is a different experiment. Below a proven gap, an unknown overall gain hides the period completely.

## Observable and assumptions

The infinite base has coordinates $(x,y,w)\in\mathbb Z^3$ and a fiber $z\in\mathbb Z/p$. Allow every positive integer p. The six neighbors apply X, Y, W or their inverses. X increments x, Y increments y and adds x to z, W increments w. Their sum A is unweighted adjacency. Rectangles of sides a,b record $ab\bmod p$, and concatenating loops adds these residues. The observer knows this family and the clock, drives one site and measures only that site's signed response. No directional control, path selectivity or coordinate readout is used.

Take $u_0=\delta$, $u_1=A\delta/6$, $u_{t+1}=Au_t/3-u_{t-1}$. The return is $r_t=\langle\delta,T_t(A/6)\delta\rangle$ with $T_t(\cos\theta)=\cos(t\theta)$. Its temporal frequencies lie in $[0,\pi]$ up to reflection. Observing through tick T measures the first T cosine harmonics of the local spectral distribution, with the full discrete wave band admitted. This is a scalar discrete wave, distinct from the edge gauge field. The comparison trace $r_t(\infty)$ uses an unbounded center.

## Sharp finite-time theorem

Project a returning walk to the xy plane. Its lifted central displacement is signed area $\sum x\,\Delta y$. If it uses a east and a west moves, b north and b south moves, its horizontal span is at most a. Its absolute area is at most $ab\le\lfloor t^2/16\rfloor$. Therefore all moments of A of order less than $n=2h$, $h=\lceil2\sqrt p\rceil$, agree with the infinite center. So do the returns. This holds for every polynomial probe of that degree.

At n, the excess count of closed walks is
$$
C(p)=2n\sum_{a+b=h,\ a,b\ge1,\ ab\ge p} P_4(ab-p),\qquad
\sum_{d\ge0}P_4(d)q^d=\prod_{j\ge1}(1-q^j)^{-4}.
$$
Thus $r_n(p)-r_n(\infty)=C(p)/(2\cdot3^n)$ by the leading coefficient of the Chebyshev polynomial.

**Counting proof.** A nonzero multiple of p requires all n steps in the plane, since $\lfloor(h-1)^2/4\rfloor<p$. For any feasible a,b the deficit $d=ab-p$ is smaller than both a and b, by decreasing either side by one. Hence $ab<2p$, and it suffices to count positive area p and double. A span less than a loses at least b units of area. Attaining span a forces the cyclic horizontal subsequence to be all east then all west. Put the left extreme at zero. Each north step costs $a-x$ units of deficit and each south step costs x. There must be a north step on the right and a south step on the left, since $d<b$. An opposite step on either extreme costs a and is impossible.

Between the two extremes on the east path, any north step followed by a south step would cost at least a, so all internal south steps precede the north steps. On the west path north precedes south. The positive costs for each of these four groups give four partitions of total d. Conversely each such quadruple assigns each internal vertical step uniquely to its column and path. The south and north groups on each path cannot overlap because the sum of their maximum costs is less than a. Each sign uses at most d internal steps, leaving a positive run at its required extreme. Starting with the first east step after the left run fixes the cyclic origin uniquely. All n rotations are distinct and contribute rooted walks. This proves the formula including self-intersection concerns without assuming a polygon ensemble.

**Decoding.** Within a fixed h the count strictly decreases as p rises. Each surviving term decreases strictly since adding a part of size one to the first partition is an injection missing some quadruples. At least one term survives up to $\lfloor h^2/4\rfloor$. Therefore the first excess and its magnitude determine p uniquely. The shell prior matters if p is already bounded or known to belong to a restricted set. Without an upper bound, no earlier observation distinguishes p from all larger periods. Through tick T every period exceeding $\lfloor\lfloor T/2\rfloor^2/4\rfloor$ has the same trace. Ordinary trial division after decoding supplies prime factors. No factorization speedup or direct prime-specific dynamics follows.

## Conditioning

Take $p=m^2$ versus $m^2-1$ for $m\ge2$. At $n=4m$ the partition sums are 1 and 6 respectively, from a square and its two neighboring rectangles. The trace distance through n is exactly $5n/3^n$. Under independent additive Gaussian errors with standard deviation $\sigma$ and equal binary priors, the optimal error is $\Phi(-D/(2\sigma))$ for Euclidean trace separation D, by projection along the difference of the two signals. Averaging R independent repetitions multiplies the argument by $\sqrt R$. At the first informative tick a fixed error target below 1/2 thus requires order $\sigma^2 9^n/n^2$ repetitions for fixed nonzero noise. Longer records can change detectability substantially.

| Candidate periods | First tick | Separation then | Separation through 48 | Optimal error through 48 at $\sigma=10^{-6}$ |
|---|---:|---:|---:|---:|
| 15, 16 | 16 | 1.86e-6 | 0.03174 | <1e-100 |
| 35, 36 | 24 | 4.25e-10 | 0.002239 | <1e-100 |
| 63, 64 | 32 | 8.63e-14 | 5.78e-5 | 9.06e-184 |
| 99, 100 | 40 | 1.65e-17 | 3.07e-9 | 0.499388 |
| 143, 144 | 48 | 3.01e-21 | 3.01e-21 | 0.500000 |

These are model-based binary risks, with Gaussian tails that underflow represented by zero in JSON. They do not estimate multiclass success.

## Frequency cutoff and calibration

Let $L=6I-A$, $\lambda=6(1-\cos\theta)$. In a nontrivial central character $XY=\zeta YX$, a unit vector f has energy $E=\langle f,Lf\rangle=\sum_{U=X,Y,W}\|(U-I)f\|^2$. Expand the commutator of $X-I$ and $Y-I$ and use Cauchy–Schwarz to get
$$
|1-\zeta|\,|\langle f,YXf\rangle|\le2\|(X-I)f\|\|(Y-I)f\|\le E.
$$
The real part of that overlap is $1-\|(YX-I)f\|^2/2\ge1-E$. Thus for $p\ge2$ all nontrivial sectors have $\lambda\ge s/(1+s)$ with $s=2\sin(\pi/p)$. Below this bound only the trivial sector contributes. The single-site impulse has squared projection $1/p$ there, and that sector is the ordinary cubic graph. Consequently every ideal low-pass return in a band below the bounds for both candidate periods has identical shape, scaled by $1/p$. Normalization or unknown gain destroys identifiability. With absolute calibration the signal separation for p and p+1 is the corresponding cubic amplitude divided by $p(p+1)$. An exact spectral cutoff requires nonlocal filtering or an unlimited time record, so this does not evade the finite-time theorem.

## Independent numerical check

Run python3 run.py. Integer dynamic programming accumulates all signed planar areas, then inserts balanced W moves by binomial coefficients. Integer-scaled Chebyshev polynomials convert the moments into return numerators before any floating point subtraction. This recovers all 144 periods through tick 48 against the partition formula. A separate propagation of the wave on actual quotient coordinates including W agrees at all 150 site-time comparisons for periods 1 through 10 and ticks 0 through 14. Reproducible numbers appear in results.json. These tests use exact homogeneous couplings and no laboratory data.
