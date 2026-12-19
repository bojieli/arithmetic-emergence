# Does the same arithmetic require the same clock law?

Retain the graph and the refinement $ph^2=12$. Let K denote the positive spatial Laplacian eigenvalue in physical units. Along W in the lowest transverse level of the jth harmonic the limiting value is $K=jB+k^2$, with $B=\pi/6$, for fixed positive j and longitudinal wavenumber k. This test takes that continuum limit before changing the dispersion law. All frequencies and velocities below use a neutral long-wave speed of one.

Use the second-order equation with squared frequency $F(K)=B f(K/B)$, where
$$
f(x)=x+\eta\,x^2\prod_{a=1}^N(1-x/a)^2 .
$$
The empty product is one. The added potential energy is a positive square of a polynomial of the spatial Laplacian. For nonnegative η these laws have a positive conserved quadratic energy and the same calibrated neutral speed. They have the same arithmetic and adjacency. A higher-degree law uses more neighbors in a single evaluation. The degree is independent of h.

At every j from 1 to N the rest frequency and first dispersion derivative agree exactly with the unmodified law. Indeed $f(j)=j$ and $f'(j)=1$. For speed v use the first positive crossing of the group velocity on the branch emerging from k = 0. The relative carrier rate at that velocity is $(\sqrt{F(K)}-vk)/\sqrt{F(jB)}$. At low speed the fraction of the predicted relativistic slowing approaches $1/f'(j)$.

We used η = 0.1 with N equal to 0, 1, 3 and 6, plus the η = 0 reference. For each branch the program locates a crossing on a grid of 0.0005 in dimensionless momentum, refines by bisection and checks the derivative with a centered difference. Dispersion can be nonmonotone and other momenta may produce the same velocity. At N = 6 all six rest and slow-motion calibrations agree, yet at v = 0.6 the sixth mode yields 0.883946 against 0.800000 in the reference. This law was constructed to pass those calibrations. The numerical fit has no statistical significance.

High-frequency group velocities are unbounded in the continuum for each nonzero correction. This motivates the independent speed restriction in the bounds study. The counterexample addresses what arithmetic plus a finite list of calibrations can establish. It does not satisfy a uniform limiting signal speed.
