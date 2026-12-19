# A vector counter can balance three labels without transporting them together

**Result.** An equal mixture of first harmonics along three internal axes restores cyclic equivalence of coordinate-axis tests. For ordinary nearest hopping, the tag actually separates into direction-dependent components. At t=60 in the larger cube, when the carrier is launched in X, 88.18% of the X harmonic reaches the specified aperture but only 0.026% of either transverse harmonic does. With the additional long hops of R52 all three arrive at roughly 91%. The same relative product can be decoded even from a tiny tail. We therefore score presence and displacement separately from decoding.

## Counter geometry

At each visible point $x=(x_1,x_2,x_3)$ keep $z\in\mathbb F_5^3$, i.e. 125 internal sites. A positive generator carries the point to

$$(x+e_i,\ z+3\,x\times e_i),$$

since 3 is the inverse of 2 modulo five. Its inverse subtracts the same shift, as $e_i\times e_i=0$. A rectangle in the oriented ij plane increments the counter by $ab\,e_i\times e_j$. Apply the same signed pair in YW, WX and XY. This explicitly encodes the common message by a central displacement $ab(1,1,1)$. The product law is part of the graph. This is redundancy of one message, rather than three independent unknown inputs.

On the Fourier character $\chi_r(z)=\exp(2\pi i r\cdot z/5)$, each step sees a **scalar** connection with phase $2\pi(3r\cdot(x\times e_i))/5$. Its bilinear commutator form on visible directions has kernel spanned by r for every nonzero r. A single character still has a preferred direction. Summing X, Y and W harmonics balances some observables but does not merge them into one isotropic irreducible character. The local nonlinear force can generate other harmonics, so we integrated the full field and measured the remaining first-pair powers. Long hops by five restore exactly the original internal address in every sector. As in [R52](../../round52/product/report.md), they supply a propagation channel insensitive to the central twist.

## Field protocol

The [primary design](preregister.md) specified a periodic cube of physical side 30 at t=60. The [extension](extension.md) repeats the equal mixture on side 45 out to t=180, with time refinement and an additional face diagonal. The nearest graph uses h=1 and unit paired differences. The long-hop graph uses h=.2, unit differences at stride 5 and .25 at stride 1. Their neutral squared speeds are 1 and 1.01 respectively. This changes the physical mesh and hopping law simultaneously. Retain the real onsite force $u(-1+.1\log\max(u^2,10^{-100}))$ and the R52 boosted carrier at speed .35 and timestep .2. The time refinement uses .1.

For axis i let j,k be its cyclic successors. In the common boosted Gaussian envelope from R52 the added real tag is

$$\frac{.004}{\sqrt{|I|}}\operatorname{Re}\left[e^{iFT}\sum_{i\in I}g(x_j,x_k)\exp(2\pi i z_i/5)\right].$$

Here $I=\{W\}$ or $\{X,Y,W\}$, $F^2=1.3+\kappa\lambda$ with nearest weight κ, $\lambda=1.03355201$, and T is the boosted time. The cell g is the normalized projection of the central site of a 5×5 plane onto its lowest magnetic eigenspace. With the one-dimensional positive Harper vector G used in R52, its formula in the symmetric gauge is

$$g(x,y)\propto\sum_{j=0}^4 G(x-j)G(-j)\exp[2\pi i(3xy-jy)/5].$$

We normalize $g(0,0)=1$ and check the cell eigenvalue and quarter-turn symmetry in [gpu.py](gpu.py). The equal-weight construction is invariant under cyclic coordinate permutations. It need not be invariant under the full continuous rotation group.

The reference detector and joint criteria are those of R52. Define D(k) as the squared difference between reference and common shift by k in a radius-six sphere around the **predicted** position, divided by twice the non-neutral power of the reference there. Use both field and centered derivative. The fixed readout for input label k observes only D(k) and D(k−1), and chooses the closest pair of ideal values $1-\cos(2\pi k/5)$ and $1-\cos(2\pi(k-1)/5)$. There is no adaptive detector or label-specific time. The solver exploits exact commutation of the entire recurrence with central displacement. One trajectory per configuration suffices, as D(0)=0 and D(k)=D(−k) by permutation symmetry. The archive provides the two distinct positive-lag differences, and [run.py](run.py) walks each actual path to pair the measurements. This reduction tests signal content under a known symmetry. It is not an independent physical reconstruction of the permutation law. Independent two-arm evolution was used in R52.

A trial must decode all 25 pairs, retain over half of final tag power and over one quarter of initial total tag power within the aperture, and place the unwrapped circular tag centroid within 10% of nominal displacement in Euclidean distance. Tag power excludes the central mean. The centroid is measured from all three circular first moments at intervals of 10. It can be unreliable for a broad or split distribution, so the archive also gives the minimum magnitude of these normalized moments. Central harmonic projections are diagnostics, never decoder inputs.

## Primary results

| Graph | Tag | Direction | Aperture fraction | Aperture / initial total | Position error | Joint pass |
|---|---|---|---|---|---|---|
| Nearest | W | X | 4.71% | .0538 | 20.58 | no |
| Nearest | W | W | 88.23% | .905 | 1.27 | yes |
| Nearest | W | Body diagonal | .0743% | .000831 | 16.69 | no |
| Nearest | Equal | X | 29.75% | .335 | 22.60 | no |
| Nearest | Equal | W | 29.75% | .335 | 22.60 | no |
| Nearest | Equal | Body diagonal | .0736% | .000831 | 15.94 | no |
| Long | W | X | 91.25% | .996 | 1.14 | yes |
| Long | W | W | 91.17% | .967 | 1.21 | yes |
| Long | W | Body diagonal | 92.79% | 1.001 | .64 | yes |
| Long | Equal | X | 91.22% | .987 | 1.16 | yes |
| Long | Equal | W | 91.22% | .987 | 1.16 | yes |
| Long | Equal | Body diagonal | 92.79% | 1.001 | .64 | yes |

All 12 primary trials score 25/25 on relative phase, exposing the importance of the additional criteria. In the aggregate nearest axial trials, approximately two thirds of the tag does not follow the planned trajectory. The dominant first harmonic pairs still account for 98.29% of final tag power there. In the long-hop equal mixtures their share remains above 99.98%. The directional failure cannot be explained solely by conversion out of the initial harmonic pairs.

## Larger-box and resolution checks

At side 45 and t=60 the target is 21 units from the origin for all tested directions. At t=180 the nominal displacement is 63 and the aperture can overlap the initial region on a torus. The face-diagonal target is especially close to the initial point after wrapping.

| Equal mixture | Direction | Step | Fraction at 60 | Fraction at 180 | Error at 180 | Joint pass at both |
|---|---|---|---|---|---|---|
| Nearest | X | .2 | .2610 | .2132 | 58.9 | no |
| Nearest | X | .1 | .2711 | .2097 | 58.9 | no |
| Nearest | Body | .2 | .000743 | .00229 | 68.2 | no |
| Nearest | Body | .1 | .000714 | .00187 | 68.5 | no |
| Nearest | Face | .2 | .000906 | .7365 | 63.3 | no |
| Long | X | .2 | .9115 | .7877 | 3.12 | yes |
| Long | X | .1 | .9100 | .7558 | 3.52 | yes |
| Long | Body | .2 | .9277 | .9046 | 1.64 | yes |
| Long | Body | .1 | .9265 | .8913 | 2.03 | yes |
| Long | Face | .2 | .9269 | .8867 | 2.01 | yes |

The apparent 74% return of nearest face-diagonal power at 180 is a false positive for transport. The prescribed location is within one unit of the origin after wrapping, and the unwrapped centroid has not followed the intended displacement. The long-hop model passes all these finite tests, with residual direction dependence. The results give no exact rotational invariance or indefinite stability theorem.

## Resource use and reproduction

The largest spatial grid is $225^3$, containing 1,423,828,125 real unknowns per time slice after including the counters. Three double-precision slices require 34.17 GB in decimal units, plus scratch storage. GPU kernels stream the pointwise force and graph edges without materializing a sparse matrix. The three-harmonic mixture and single-harmonic controls both use all 125 internal sites. Code indices assume the tested maximum width and 32-bit signed indices.

Run `python3 run.py` to validate both archives, the cell and the rectangular walks, and regenerate results.json (`results.json`). With access to the authorized CUDA host, `python3 gpu.py` and `python3 extra.py` regenerate the primary and larger archives respectively using device 3 and isolated temporary directories. The latter inserts a face-diagonal branch in the same kernel. Each archive row contains graph flag, direction (0 X, 2 W, 3 body, 4 face), mixture flag, duration, inverse timestep, box length, time, global energy and tag power, aperture energy and tag power, two squared shift differences, three global and three aperture first-pair powers, three complex tag first moments ordered real and imaginary, total field-plus-velocity power and a reserved zero. Energy uses the doubled convention of R52.
