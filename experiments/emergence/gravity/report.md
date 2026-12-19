# Test 5. Static response and backreaction

**Verdict.** With the canonical symmetric walk, long-distance scalar response on the free two-generator class-two Cayley graph has the scaling of four spatial diffusion dimensions. The bare generator dynamics has zero response of its geometry to an appended passive scalar source. These are two distinct failures of a proposed route to three-dimensional Newtonian gravity. Neither result excludes other dynamical models on the same group.

## Probe and prediction

Use the group normal form $Y^y X^x [X,Y]^z$, with $[X,Y]=XYX^{-1}Y^{-1}$. Right multiplication by $X^{\pm1}$ changes x by ±1. Right multiplication by $Y^{\pm1}$ changes $(y,z)$ by $(\pm1,\pm x)$. These exponents implement equality and adjacency. No embedding or Euclidean metric enters the walk. Radius r is shortest word length. In particular $X^r$ is at radius r by projection onto the X exponent.

Ball volume is of order $r^4$. Indeed $|x|,|y|\le r$ and $|z|\le r^2$ give an upper bound. Take $s=\lfloor r/10\rfloor$, choose x and y up to s in absolute value, and realize every $0\le z<s^2$ as $z=su+v$ with $0\le u,v<s$. The product $[X^s,Y^u][X,Y^v]$ costs at most $6s+2$ letters. This gives a matching lower bound. A nearest-neighbor signal can reach this ball *by* r steps if all directions are available. This spatial volume excludes repeated counting over ticks. A diffusing particle typically samples a smaller radius of order $\sqrt{t}$.

As a favorable test, append a massless scalar potential sourced at the identity e. Write P for uniform generator averaging and choose

$$
(I-P)G=\delta_e,\qquad G(g)=\sum_{t\ge0} P^t(e,g).
$$

This law is an extra hypothesis. The lazy walk $(I+P)/2$ removes parity and its Green kernel is twice G by binomial expansion. For symmetric finite-range generating walks with holding on polynomial-growth groups, [Hebisch and Saloff-Coste, Gaussian Estimates for Markov Chains and Random Walks on Groups](https://pi.math.cornell.edu/~lsc/papers/gauss-aop.pdf) give two-sided Gaussian estimates. Up to constants the bounds have form $t^{-D/2}\exp(-c r^2/t)$ on the reachable range, with possibly different c. Summing the upper bound over time and the lower one over $r^2\le t\le 2r^2$ yields $G(g)\asymp r^{2-D}$ for $D>2$. Thus potential exponents 2 and 1 are predicted here and on the cubic lattice respectively. A smooth power profile suggests a gradient exponent one larger. Two-sided bounds alone do not prove a pointwise derivative asymptotic. We test this separately on the X axis.

## Calculations

All entries are deterministic. Fits are ordinary least-squares slopes in log coordinates.

|Diagnostic|Heisenberg|Cubic lattice|
|---|---:|---:|
|Reachable ball at radius 32|446,969|45,825|
|Volume slope, r=12…32|3.99818|2.91887|
|Spectral dimension from −2 times return slope, even t=64…256|3.99641|2.98845|
|Return probability at t=256|0.00003049|0.00016062|
|Potential decay exponent, r=8…24|2.01724|1.05223|
|Gradient decay exponent, same r at r+1/2|3.04125|2.00982|
|Potential at r=8 and 16|0.010191, 0.002495|0.058427, 0.028365|

The measured gradient is $G(X^r)-G(X^{r+1})$. Its exponent near three contrasts with the inverse-square force recovered by the cubic positive control. No spherical symmetry is presumed. A central word $[X,Y]^z$ has radius of order $\sqrt{|z|}$, so fitting against raw z changes the apparent exponent.

**Checks.** Breadth-first search enumerates balls to depth 32. Explicit path counts through t=12 verify the Fourier walk solver to absolute error below $10^{-11}$. To avoid truncation of the static tail we separately solve a tridiagonal system. After Fourier transformation in y,z with frequencies u,v, the Heisenberg walk has neighbors at $x\pm1$ and diagonal term $2\cos(u+xv)$, all divided by four. The cubic control replaces that diagonal with $2\cos u+2\cos v$ and divides by six. Elimination from both ends gives the static solution for each frequency pair. Inverse transformation at y=z=0 averages the results.

The domain has absorbing endpoints at $x=\pm(L+1)$ and periods Y,Z. For static calculations the Heisenberg triples (L,Y,Z) were (96,256,4096) and (192,512,16384). The cubic control used Z=Y. Coarse potential and gradient exponents were 2.02155 and 3.03899 versus 1.10969 and 2.00162 on the cubic graph. The cubic potential shows appreciable boundary bias. On fine domains the infinite-volume origin identity $G(e)-G(X)=1$ holds to within $10^{-6}$. Heat runs used (64,64,512) and (80,128,1024), with Z=Y for the cubic control. Spectral dimension changed by less than $10^{-6}$. Infinite-volume potential order is supported separately by the theorem above.

## Does matter change the geometry?

Attach source strength A and take $φ_A=AG$. The original generator action and adjacency do not contain A or φ. Distances, transition probabilities and reachability are identical for every A. The fastest X-directed signal from $X^{-12}$ to $X^{12}$ takes 24 unit steps. This is an exact structural obstruction for the specified update rule.

For a sensitivity control, replace the time cost to leave g by $1+λφ_A(g)$ and constrain the probe to the same path. For A=0,1,2,4, the accumulated times with λ=0 remain 24. With λ=0.5 they are 24, 25.80053, 27.60107 and 31.20214. This inserts a detectable clock change by hand. The constrained path need not be fastest with the new weights. There is no self-consistent stress-energy equation, dynamical curvature, universality of coupling, or derivation of general relativity. Even a successful static inverse-square test would establish none of these.

Run `python3 gravity.py` here. It compiles green.cpp in a temporary directory with clang++ or the compiler named by CXX, then writes gravity.json. Requires Python 3.10+ and a C++17 compiler.
