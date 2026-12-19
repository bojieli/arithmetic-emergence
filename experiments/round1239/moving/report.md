# R1239 · Can a moving detector follow a free packet indefinitely?

**Any ball of radius 24 moving at up to .5c must lose the 80% retention test at one of two times 256 units apart.** By 768 units it must have less than half at one of three equally spaced observations. At .25c the second obstruction already holds at 560 units. A speed limit βc for any β<1 suffices at a finite time. The required horizon scales as 1/(1−β) near the light speed.

The [protocol](protocol.md) keeps the lab-frame continuum KG energy of [R1233](../../round1233/ball/report.md). Write c=√.95 and let the ball center X satisfy |X(t)−X(s)|≤βc|t−s|. The detector may accelerate, turn or be chosen from the measured field. Let F(t) be the fraction inside the ball of the whole-space integral of |q_t|²+c²|∇q|²+m²|q|². The certificate (`proof.log`) allows arbitrary initial data, all angular modes and both frequency signs of the free equation q_tt=c²Δq−m²q. The two masses are .415626938 and .359435671.

| Speed cap | Horizon T | Weights on times 0, T/2, T | Ordinary upper | Central upper |
|---|---:|---:|---:|---:|
| .25c | 256 | 1/2, 0, 1/2 | .683580 | .647810 |
| .50c | 256 | 1/2, 0, 1/2 | .795819 | .738218 |
| .25c | 560 | 3/8, 1/4, 3/8 | .494309 | .465538 |
| .25c | 600 | 3/8, 1/4, 3/8 | .479226 | .453786 |
| .50c | 768 | 3/8, 1/4, 3/8 | .491375 | .463239 |
| .75c | 1400 | 3/8, 1/4, 3/8 | .480888 | .455052 |
| .90c | 3000 | 3/8, 1/4, 3/8 | .478898 | .453484 |

Each outward rounded upper bound controls the indicated weighted average of F. It also bounds the minimum. For a mixture of free modes, use the corresponding weighted average of the two columns with weights proportional to conserved mode energies. No single final-time claim follows without information about earlier observations. For example, .99 at launch and a speed cap .5c imply at most .601638 at 256 in any mixture. The free equations are time-translation invariant so any launch time works.

## From the spinor kernel to a moving ball

Use the [local Clifford embedding](../../round1233/ball/report.md) H=cα·∇+mγ, where αᵢ are Hermitian Clifford generators, γ is skew-Hermitian, γ²=−I and γ anticommutes with each αᵢ. The columns of q_t I+H(qI) evolve by exp(tH), and their summed squared magnitudes divided by matrix size equal the KG density pointwise. Let Pᵢ restrict to the lab ball at observation i. Stacking √wᵢ Pᵢ exp(tᵢH) bounds weighted energy by the norm of the output Gram matrix. Its diagonal is wᵢ I. The norm of the i,j block is at most √(wᵢwⱼ) b(|tᵢ−tⱼ|) if b bounds propagation from one ball into the other. This statement is simultaneous over allowed centers, so it also applies to a field-dependent choice.

Set D=2R/c. For lag t, assume (1−β)t>D, so all ball-point pairs are strictly timelike and the wavefront terms vanish. Write d=|x−y|/c, j=√(t²−d²), z=mj. From the 3D retarded kernel in R1233 the matrix kernel has operator norm times ball volume at most

    G(t,d) = m² R³ (t+d) B(z) / (3 c³ j²)
    B(z) = √[2/(π z (1−3/(4z²)))] (√(1+g²)+g),    g=3/(4z).

Indeed u=√z J₁(z) solves u″+p u=0 with p=1−3/(4z²). The energy u′²+p u² increases to 2/π since its derivative is p′u² and by the Bessel asymptotic. The map (u,u′)↦(u,2gu−u′) has norm √(1+g²)+g. Its image is √z (J₁,J₂), giving the stated bound when p>0. All certified intervals have z>1. The envelope G increases with d.

Pointwise domination by the scalar kernel of matrix norms followed by its Hilbert–Schmidt bound allows the choice b(t)²=E[G(t,d)²], where x and y are independent uniform points in their respective balls. This avoids a factor for spinor dimension. The largest expectation is attained at maximal center displacement βct. To see this, the density of the difference of two uniform centered ball points is radial nonincreasing since it is proportional to the overlap of two balls. Integrating its superlevel balls against a displaced ball shows that the probability of any distance below a threshold decreases with center separation. This proves stochastic monotonicity without assuming the actual path is straight.

## Verified integration and the three-time calculation

In units of 2R let a=βt/D. The certificate only invokes the following formula for a>1. The norm r of a centered difference has cumulative distribution F₀(r)=8r³−9r⁴+2r⁶ on [0,1], from the volume of the two spherical caps in the overlap. Its direction is uniform. At maximal displacement the separation s=d/D has cumulative probability, for |h|≤1 and s=a+h,

    F₀(max(h,0)) + ∫ from |h| to 1 of [(s²−(a−r)²)/(4ar)] F₀′(r) dr.

The integrand is the conditional angular fraction times the radial density. [proof.py](proof.py) evaluates polynomial primitives with 300-bit Arb arithmetic. It splits h∈[−1,1] into 512 bins and uses the right endpoint for the increasing squared envelope times the exact enclosed bin probability. [A separate check](validate.py) directly integrates over r and the direction cosine. Its estimates (`validate.log`) lie below the certified sums.

Use endpoints of weight w and midpoint of weight u=1−2w. With v=w(1+b(T)), the largest eigenvalue of the scalar matrix of block bounds is

    [v+u+√((v−u)²+8wu b(T/2)²)]/2.

This follows by splitting the equal endpoint components from their antisymmetric difference. The choice w=3/8 improves the bound here compared with equal weights. No search for optimal observation times is assumed.

## Every speed cap below c

There is a simpler pointwise guarantee at T=512/(1−β), independent of the table. Write L=(1−β)t for each lag, either 256 or 512. The worst separation is d=βt+D, giving t−d=L−D and t+d≥L+D. Since G contains (t+d)/j^(5/2), this factor is bounded by

    1 / [(L−D)^(5/4) (L+D)^(1/4)].

Bound the remaining m^(3/2) by the ordinary value and the decreasing Bessel correction by its value at the central mass times √(L²−D²). This yields b(T/2)≤.327396 and b(T)≤.102266. The weights 3/8,1/4,3/8 give an upper bound of **.495286**. This also works for β=0.

A matching order-of-growth obstruction comes from a very high positive-frequency carrier k₀e with a smooth localized envelope. As k₀ tends to infinity, the normalized energy profile converges to the envelope intensity translated at ce on each fixed finite time interval. In Fourier variables the phase difference ω(k₀e+k)−ω(k₀e) tends to c e·k. The gradient and time derivative multipliers normalized by k₀ converge to constants. Plancherel and dominated convergence with the rapidly decaying envelope transform give uniform convergence in the energy components on that interval. With a detector moving at βce, start the beam center (1−β)cT/2 behind the detector. For every T<2R/[c(1−β)] a compact envelope fits with strictly positive margin for the entire interval. Thus the retained fraction can approach one, and no uniform finite horizon survives taking β arbitrarily close to one. This construction uses arbitrarily high spatial frequencies.

The result assumes free continuum evolution, the lab spatial ball and the lab energy fraction. A rest-frame slice, substantial binding, nonlinear exchange, lattice dispersion or a larger radius requires a separate argument. The theorem leaves persistence in any particular nonlinear model unresolved.

Run `sh replay.sh` with the repository numerical interpreter and cached Python 3.13 with python-flint 0.9.0. The certificate itself needs only [proof.py](proof.py) and python-flint. Preliminary floating-point estimates have been superseded by the interval results.
