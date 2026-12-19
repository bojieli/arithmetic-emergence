---
title: "Which parts have been published?"
subtitle: "A comparison with earlier mathematics and physics"
lang: en
---

The graph and the wave equations belong to established research traditions. The closest published match to the revised dynamics is equation (3) of [Kobayashi and Nitta, Physical Review D 92, 045028 (2015)](https://doi.org/10.1103/PhysRevD.92.045028). The match can be checked directly. Calling the article a discovery of a new fundamental equation would be misleading.

## 1. The exact graph

Write $H(\mathbb Z)$ for the group of upper triangular three-by-three integer matrices with ones on the diagonal. The three remaining entries can be written x, y and z, with z in the upper right. Ordinary matrix multiplication gives
$$
(x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy').
$$
The XY rectangle adds ab to z by a standard central commutator identity. Our six-neighbor graph has vertex group
$$
\left(H(\mathbb Z)/\langle Z^p\rangle\right)\times\mathbb Z
$$
with marked generators X, Y and the extra commuting direction W. Only the central coordinate is reduced modulo p. Literature on a finite Heisenberg group that also wraps x and y uses different boundary conditions.

[Blachère (2003), theorem 2.2, case I.1](https://www.impan.pl/shop/en/publication/transaction/download/product/87092#page=3) gives the central word length $d(0,0,p)=2\lceil 2\sqrt p\rceil$ by setting x and y to zero. This is exactly the length used in our echo prediction. Connecting it to the first unequal return derivative requires the extra observation that contributions involving fewer moves agree, and that the shortest new paths enter with the same sign.

[Béguin, Valette and Żuk (1997)](https://doi.org/10.1016/S0393-0440(96)00024-1) studied the connection between the ordinary discrete Heisenberg random walk and Harper's magnetic operator. [Ouvry and Wu (2018)](https://arxiv.org/abs/1810.04098) tackled counting closed walks by signed area using the Hofstadter problem. These are direct precedents for using a wave or walk to read an arithmetic area.

## 2. The original evolution

Let $L$ sum the differences between the value at a site and its neighbors. Our first rule is
$$
i\dot\psi=L\psi+(|\psi|^2-1)\psi.
$$
This is defocusing discrete nonlinear Schrödinger dynamics, also called a lattice Gross–Pitaevskii equation. The substitution $\psi=e^{it}u$ removes the constant linear term. Restricting the field to one internal Fourier harmonic makes the Y hop carry a phase $e^{2\pi i kx/p}$. The local cubic term preserves a single harmonic. A superposition generally mixes harmonics.

[Powell and colleagues (2011)](https://doi.org/10.1103/PhysRevA.83.013612) studied interacting lattice bosons in a synthetic magnetic field, including a Gross–Pitaevskii description. [Gassot (2019)](https://arxiv.org/abs/1904.07010) studied cubic Schrödinger waves on the continuous Heisenberg group. The geometries, sign conventions and questions differ. Neither reference by itself identifies the entire discrete construction above.

## 3. The revised evolution

Rearrange [equation (3), on page 5 of the open manuscript](https://arxiv.org/pdf/1505.03299#page=5) by Kobayashi and Nitta to obtain
$$
c^{-2}\psi_{tt}-2i\mu\psi_t=\nabla^2\psi-g(|\psi|^2-\rho)\psi .
$$
Choose $c=g=\rho=1$, write $b=-2\mu$, and replace the continuum Laplacian by the six-neighbor graph Laplacian divided by squared spacing. This yields exactly
$$
\psi_{tt}+ib\psi_t=\Delta_h\psi-(|\psi|^2-1)\psi .
$$
Taking the first-order limit with $2\mu=1$ and dropping the inertial term recovers the original dynamics. At b equal to zero the second-order continuum operator already contains relativistic wave propagation along neutral directions. At finite spacing the graph breaks continuous rotation and boost symmetry. A clock converging to the expected rate in a free direction serves as a consistency check.

The match extends to the small-oscillation spectrum. Equation (8) of their manuscript gives a low-wavenumber speed that reduces to $1/\sqrt{1+b^2/2}$ in these units. On the graph, replacing squared wave number by a Laplacian eigenvalue K gives the two branches in our shared-clock study. The unusual question here concerns which eigenvalues and directions the arithmetic graph allows.

## 4. Gravity, particles and computation

[Girelli, Liberati and Sindoni (2008)](https://arxiv.org/abs/0807.4910) previously found very short-range analogue gravity in a condensate model. [Sindoni (2010)](https://arxiv.org/abs/1011.4411) explored long-range potentials in multicomponent condensates. The auxiliary coupling in our collective study is a specific choice, and has a different source normalization. Our topological particle calculation uses the established Skyrme model described in [Manton and Sutcliffe, chapter 9](https://doi.org/10.1017/CBO9780511617034). [D’Ariano and Perinotti](https://arxiv.org/abs/1306.1934) explored a related foundational question using quantum cellular automata on Cayley graphs. Their unitary discrete-time framework differs from our classical continuous-time dynamics.

## 5. What remains worth investigating?

The useful contribution of this project is a reproducible comparison. We infer a hidden period from noisy returns, predict finite-scale neighborhood growth, and test whether the same choice of arithmetic supports direction-independent clocks, localized excitations and a gravitational response. The experiments deliberately change assumptions between models. They do not establish a single physical theory.

I found no single reference in this targeted search covering the exact central quotient times W, both field laws, the refinement requirements and this set of tests together. That is a statement about the search. It does not establish publication priority. A serious novelty claim would need a separate comparison of each proposed theorem and algorithm with earlier results, including equivalent formulations in other notation.


## 6. Why the internal coordinate scales as an area

[Heisenberg dilations](https://arxiv.org/pdf/1301.6013#page=17) already scale horizontal coordinates linearly and the central coordinate quadratically. The weak-flux relation between [Hofstadter spectra and Landau levels](https://www.sciencedirect.com/science/article/pii/037596019290977T) is also established. One flux quantum per p cells at spacing h gives fixed flux density when the product of p and squared spacing stays fixed. The additional refinement studies ask exactly which cyclic periods preserve marked words at every integer resolution and which individual phase patterns can be tracked across them. Work on [Heisenberg odometers](https://arxiv.org/abs/1109.1807) treats nested finite-index subgroups. Our quotient keeps the three base directions infinite. This targeted comparison leaves priority for the specific classification and compatibility results unresolved.
