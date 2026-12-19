# A five-to-three crossover has three different scales

On the bridge graph, a projected observer always sees three unbounded coordinates X,Y,W. An observer who can distinguish the central residues also sees signed XY area. At large period p this gives two extra powers of radius in a preasymptotic window. The corresponding diffusion time grows as p, whereas the period of the softest extra gauge mode in the round 6 construction grows as p. These equal powers refer to different dynamics. The scalar wave period grows only as the square root of p.

## Measurements

Z is the XY commutator, of period p, with no direct edge. W commutes with the other letters. Use six unit edges and their word distance. A lazy walker stays with probability one half, otherwise takes a uniform edge. Denote ball volume by V and return probability by Q. The measured dimensions are $\log_2[V(2r)/V(r)]$ and $2\log_2[Q(n)/Q(2n)]$.

|p|volume at r = 8|16|32|64|heat at n = 32|64|128|
|---:|---:|---:|---:|---:|---:|---:|---:|
|1|2.8527|2.9290|2.9653|2.9829|3.0232|3.0098|3.0046|
|8|3.2256|2.9948|2.9791|2.9860|5.2492|3.8655|3.0425|
|16|3.8032|3.0719|2.9888|2.9873|5.4136|4.9772|3.7358|
|32|4.5604|3.2796|3.0162|2.9908|5.4155|5.1573|4.8693|
|64|4.8800|3.8782|3.0871|3.0004|5.4155|5.1592|5.0567|
|∞|4.8802|4.9858|5.0033|5.0041|5.4155|5.1592|5.0586|

Short-time overshoot above five also occurs without compactification. The p = 64 return measurement at n = 128 has barely moved off the infinite case. At n = 4096 the spectral comparison bound below places it between 3.00013 and 3.00014. The change does not require a varying number of spatial coordinates in the definition.

## Exact ball formula

Write B for the XY subsystem ball. At fixed W displacement w, the remaining budget is $r-|w|$. Hence $V(r)=B(r)+2\sum_{j<r}B(j)$. Reflect X and Y to take endpoint x,y nonnegative. Put $s=x+y+\lfloor(r-x-y)/2\rfloor$. With i positive X steps and s−i positive Y steps, the largest attainable central coordinate is $i(s-i)$ in the convention that each Y step adds the current x. Indeed any path has horizontal width at most i. If its minimum is −u, the upper bound tightens by uy. Negative Y steps first, then positive X, positive Y and finally negative X attain the maximum. Maximize over $x\le i\le s-y$, taking the closest integer to half s. Padding by cancelling pairs covers all shorter walks of the same endpoint. Reversing the letter order gives the minimum xy minus the maximum. Adjacent swaps change area by at most one, so there are no missing integers. Cap the interval size at p before summing.

In the unbounded model the rescaled width divided by radius squared converges to a piecewise polynomial in x/r,y/r by the formula above. Its integral is positive. Riemann summation gives B of order four with a limiting coefficient, hence V of order five. For $r/\sqrt p\to0$ no interval aliases. For $r/\sqrt p\to\infty$ all residues are attained by appending a loop of cost $O(\sqrt p)$ to each base point with that much slack. Thus V is asymptotic to p times the cubic base volume. The first collision in a radius r ball is determined by a projected closed word of length at most 2r with area a nonzero multiple of p, split into two halves. A loop of length 2s has maximum area $\lfloor s^2/4\rfloor$ by the same rectangle argument. At the first s reaching p, shortening part of the outermost row of the nearly square rectangle realizes p without increasing perimeter. The first collision radius is therefore $\lceil2\sqrt p\rceil$, and first excess return time is twice that. These rare earliest returns do not set the typical diffusion scale.

## Heat scale and gap

Condition on K XY updates, distributed as binomial with n trials and probability 2/3. Both selected subsystems perform their own half-lazy walks. The W return after l updates is $4^{-l}\binom{2l}{l}$. Multiply this by the XY return after K and average. On the infinite center, the XY return is asymptotic to $4/K^2$. At fixed p it is $2/(πpK)$. More precisely the area bridge calculation in the earlier study (emergence/spectral/spectral.md, sections on inversion and uniform control) gives relative enhancement $\sum_{j\in\mathbb Z}\mathrm{sech}^2(4πjp/K)$ at fixed positive K/p in the joint large limit. The underlying bridge area law is [Lévy's conditional formula, Eq. 2.2](https://arxiv.org/pdf/1108.0768#page=6). Applying the XY result here, concentration of K around 2n/3 and the central binomial asymptotic yield

$$
Q_\infty(n)\sim9\sqrt{3/π}\ n^{-5/2},\quad
Q_p(n)\sim (3/π)^{3/2}n^{-3/2}/p\quad\text{at fixed p}.
$$

At fixed positive n/p the relative enhancement becomes $\sum_j\mathrm{sech}^2(6πjp/n)$. Exponentially small binomial tails outside $|K-2n/3|\le n^{2/3}$ are negligible against these polynomial probabilities. Uniformity within this window follows by taking any sequence of K there, all of which have the same limiting ratio to n. The scale is n proportional to p because the enclosed area of a typical diffusive bridge grows linearly in time.

**Independent late-time bound.** In a nontrivial central sector let X,Y be magnetic shifts, $u=|1-\zeta|$, and let l be their total squared displacement of a unit vector f. Expanding $[X-I,Y-I]$ and applying Cauchy–Schwarz bounds its absolute expectation by l. Since $XY=\zeta YX$ and $\|YXf-f\|^2\le2l$, the same quantity is at least $u(1-l)$. Thus the scalar Laplacian gap is at least $g=2\sin(π/p)/(1+2\sin(π/p))$. A matching order upper bound follows at flux $2π/p$ using an L²-normalized smooth bump in a square of side $\sqrt p$. The ordinary difference costs order $1/\sqrt p$ in norm, as does the magnetic phase error across this square. W can be made arbitrarily slow. Hence the scalar stiffness gap is of order $1/p$.

The walk operator is positive and equals I minus the six-edge Laplacian divided by 12. Each nontrivial sector contributes at most $\exp(-ng/12)$ before averaging. The trivial sector is the cubic return C. Therefore the relative error in replacing Q by C/p is nonnegative and at most $(p-1)\exp(-ng/12)/C(n)$. The late interval uses this bound separately at n and 2n. Floating point endpoints are not directed-rounding certificates.

For the scalar wave with squared frequency equal to stiffness, the hidden threshold is order $p^{-1/2}$, matching reciprocal ball length. The gauge wave of round 6 has a different operator. Its proven lower frequency bound is $2\sin(π/p)$ and its projected trial mode gives numerically near-matching upper estimates. That evidence indicates a softer order $p^{-1}$ threshold. The scalar crossover cannot certify that only two gauge polarizations propagate throughout the three-dimensional volume regime.

## Reproduction

Run python3 run.py with C++17. Zero denotes infinite p. The bundled walk.cpp extends the earlier symmetric half-walk recurrence to odd lengths by pairing consecutive layers. At fixed horizontal endpoint, reversing a word negates twice the centered area, so absolute area suffices. Square symmetries reduce horizontal endpoints to one octant. Convolution folds central residues before taking inner products. The support expands through all predecessor extrema. At late times cubic returns use binomial mixtures over active steps and W steps, with independent balanced ±1 counts on the two rotated planar axes. Mixture weights are generated outward from their modes. The outer summation skips relative weights below $10^{-40}$.

An independent exact integer recurrence on all four coordinates verified volumes and returns through n = 10 for all eight periods. Maximum absolute return discrepancy was below $3\times10^{-17}$. Half-layer mass errors stayed below $3\times10^{-16}$. The independent cubic return formula agreed to relative error below $10^{-12}$ at n = 32, 64, 128, 256. Numerical curves are deterministic calculations, not hardware observations.
