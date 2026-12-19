---
title: Can a physical cycle write an integer?
subtitle: A geometric pump, an operational readout test, and a counterexample to automatic counting
---

**Finding.** Three objects have to be distinguished. A *degree* is an exact integer of a whole map. *Transport* is an integrated physical response which approaches that integer in a controlled limit. *Memory* is the state from which someone can recover the answer later. The first can survive when the second fails. The second can be accurate when a single position measurement is unreliable.

This is a numerical study and mathematical derivation, with proposed laboratory tests. No hardware data, independent experimental replication, or claim of priority. Thresholds and comparisons are exploratory. The simulations use dimensionless, isolated, noninteracting models. The two-dimensional torus here consists of momentum and drive phase, not two spatial directions. No identification with the preprint's Poincaré sphere is assumed.

## 1. A precise route around the conserved-degree obstruction

A continuous evolution of a nonvanishing field cannot change its homotopy class on a fixed domain. A pump instead uses **the topology of the entire evolution**. A cyclic Hamiltonian can return to itself while transporting a nonzero amount. The drive is externally prescribed. Nothing in these calculations establishes a self-starting or indefinitely reliable clock.

For a reference two-band model write $H=\mathbf h\cdot\boldsymbol\sigma$ in a fixed orbital basis. Set $\hbar=1$, lattice constant one and use a particle-number current with the sign chosen below. Define

$$
h_x=1+\delta+(1-\delta)\cos u,\quad h_y=(1-\delta)\sin u,\quad
h_z=1.2\sin v,\qquad \delta=0.6(\cos v+o).
$$

The basic pump uses $u=k,v=\theta=2\pi t/T$. It is a driven Rice–Mele model. The generalized variants may require longer-range hopping and extra phases, so the original realization of a pump does not validate all those variants. For context see [Nakajima et al., experimental Thouless pump](https://www.nature.com/articles/nphys3622) and [Privitera et al., finite-speed breakdown](https://arxiv.org/abs/1709.08457).

Let $n=h/|h|$. Define the signed invariant

$$
C=-\frac{1}{4\pi}\int_{T^2} n\cdot(\partial_k n\times\partial_\theta n)\,dk\,d\theta .
$$

**Sign and normalization.** At $o=0$, the north pole has just one preimage, $u=\pi,v=\pi/2$. The two tangent vectors in the x,y chart point along negative y and negative x, in that order, giving degree −1 and hence C=1. For $0\le o<1$ the same argument works with $\cos v=-o$ and positive sine. At $o=1$ the gap closes at $(\pi,\pi)$ and the invariant is undefined. Above 1 the north pole is missed and C=0. These statements apply before coordinate mixing.

## 2. Multiplication becomes a determinant

For integers a,b,c,d let $x=ak+b\theta$, $y=ck+d\theta$, with periodic angles. We also allow $u=x+w\sin y,v=y+w\sin x$. The warp w is continuously removable at fixed open gap. Write A for the matrix with rows (a,b) and (c,d).

**Proposition.** At offset zero $C(A)=\det A=ad-bc$. In particular $C(AB)=C(A)C(B)$, including negative and rank-deficient cases.

**Proof.** A induces an endomorphism of the two-torus, acting on the two fundamental cycles by its columns. Its action on the oriented top class is the exterior square, i.e. multiplication by the determinant. Equivalently the pullback of $dx\wedge dy$ is $(ad-bc)dk\wedge d\theta$. Composition multiplies degrees; the periodic nonlinear deformation is homotopic to the identity. The reference sign fixes the result. This is an application of standard degree theory, not a new classification. See [Hatcher, Algebraic Topology, chapters 2–3](https://pi.math.cornell.edu/~hatcher/AT/ATchapters.html).

This calculation contains a resource constraint. For a nonzero determinant, the linear map has exactly $|\det A|$ preimages of a regular point, by the lattice index. A reversible torus coordinate change only has determinant ±1. For a larger magnitude this linear construction is a many-to-one covering. A general smooth map of the same degree need not be a covering but cannot be injective. This restriction concerns the coordinate map, not the unitary quantum time evolution. An exact inverse cannot be reconstructed from one integer. Even matrices with the same determinant can have different windings on each cycle.

For instance $A=((2,1),(1,2))$ gives 3, while $((1,2),(2,1))$ gives −3. The time-evolved current integrals were 3.00878 and −2.98949 at T=160. A rank-one map with all entries 1 gave 0.00312. A diagonal 2,3 covering gave 5.99670. Whenever bc=0, including triangular shears, the prediction is the diagonal product ad.

## 3. Two independent readouts

**Geometry.** Triangulate the periodic parameter mesh. Each oriented triangle with unit vectors x,y,z contributes the solid angle

$$
2\operatorname{atan2}\big[x\cdot(y\times z),1+x\cdot y+y\cdot z+z\cdot x\big].
$$

Sum and divide by $-4\pi$. Both 48² and 96² meshes agreed with the predicted integer to within 0.1 for all 190 primary cases. Agreement is a diagnostic rather than a general guarantee against aliasing.

**Dynamics.** Initialize every momentum in the lower band $s=-n$ and evolve its Bloch vector via $\dot s=2h\times s$. The measured particle transport per cell over one cycle is

$$
Q=\int_0^T dt\int_0^{2\pi}\frac{dk}{2\pi}\ s(k,t)\cdot\partial_k h(k,t).
$$

The code evaluates a midpoint Hamiltonian on each interval, rotates s exactly about it, and analytically integrates the rotated current on that interval. The current solver never consults the determinant, Chern number or target charge. With a filled gapped band the leading slow-drive correction is $s\simeq-n+n\times\dot n/(2|h|)$. The first term integrates to zero as a periodic energy derivative. The second gives precisely C. This is an adiabatic argument, not an error bound for finite T. At sudden onset there can be transients.

**Design.** run.py uses seed 55259, samples 64 distinct matrices from entries −3 through 3 with both products nonzero and determinant nonzero, then applies the same warp 0.33 at T=160 and T=4. The restriction deliberately makes competing predictions distinct. It is not a random sample of nature. The exact records are pump.csv. The main slow comparison uses 128 momenta and 3,200 time steps, the fast run 400 time steps. In four resolution checks with fixed T and warp, varying both resolutions from 64/1600 to 256/6400 changed Q by less than 0.001. Across primary runs the largest Bloch-vector norm drift was below $2\times10^{-14}$. Norm conservation alone does not bound phase error.

|Predictor|Slow within 0.1 of Q|Fast within 0.1 of Q|
|---|---:|---:|
|Signed determinant|64/64|1/64|
|Diagonal product|0/64|0/64|
|Permanent|0/64|3/64|
|Trace|2/64|2/64|
|Absolute determinant|35/64|1/64|

The slow signed mean absolute error was 0.0155, maximum 0.0603. At fast speed the mean error rose to 4.99. A static topological label alone is insufficient to predict the current away from the protected regime.

**Separate composition check.** For 24 pairs A,B selected to be noncommuting and to distinguish sum and product, simulate A, B, AB and BA separately at T=256. Compare the last two transports with the product of rounded individual measurements. Both orders fell within 0.1 for all 24 pairs. The worst deviation was 0.0992. No pair matched the sum in both orders within 0.5. The matrices were composed in software before constructing each drive. This verifies the response of pulled-back Hamiltonians. It is not a device that accepts two unknown physical inputs and mechanically cascades them.

## 4. Four ways to break a topological counter

1. **Occupancy.** At T=160 the same basic drive transported +0.99979 with lower occupation, −0.99979 for the upper band and zero for an equal incoherent mixture. The current is linear in the density matrix.
2. **Closing the gap.** At offsets 0.99 and 1.01 the geometric labels are 1 and 0, yet the corresponding finite-speed currents are 0.54144 and 0.43103. The topological limit and approaching a gap closing cannot be interchanged without checking scale.
3. **Shear.** All matrices with rows (1,b),(0,1) have degree one. At b=0, 16, 32 the currents were 0.99979, 1.23260, 1.80485 at the same T. The speed of traversing the texture changed. No universal cycle duration follows from degree alone.
4. **Resolution.** For the diagonal 8,1 covering at T=160, momentum grids with 8, 16, 64 and 256 points yielded 2.012, 11.467, 8.000 and 7.998. A finite ring samples only a limited set of momenta. In numerics this is quadrature aliasing. As a physical ring, those are different finite systems.

PLOTINSERT

## 5. Where is the answer stored?

A separate spinor solver uses an initial equal-amplitude superposition over momenta with the lower eigenvector fixed to $(-n_x+i n_y,1)/\sqrt{2}$ at drive phase zero. This gauge choice fixes the initial center at zero. Inverse discrete Fourier transformation gives final cell probabilities, summing the two orbital intensities. We measure the mean and most likely position on a centered finite ring. For forward (p) and reverse (m) sequences, no reset or intermediate measurement is performed. The packet is a single particle, not a filled band. Its velocity expectation averages over the same momentum weights.

**Crucial distinction.** Flattening $H\mapsto H/|h|$ leaves the eigenspaces intact and reduces dynamical dispersion. With flattened energies and T=80, all 30 nonempty p,m words up to length four gave a mean within 0.05 cells of the signed count. The most likely cell matched in only 16 cases. For ppp the mean was 2.99835, standard deviation 2.273, and the most likely cell was 1 with probability 0.305. With original dispersion the mean was 2.99948 and standard deviation 82.23 on a 1,024-cell ring. Tiny end tails were checked in the data. A spatial average over a distribution is not the result of a single projective measurement.

### Constructive control with a sharp answer

On the same two-orbital lattice apply two pulses with Hamiltonians $X=\sigma_x$ and $Y(k)=\cos k\,\sigma_x+\sin k\,\sigma_y$. Each has duration $\pi/2$ at unit coupling. The one-cycle evolution is

$$
U(k)=(-iY)(-iX)=-\operatorname{diag}(e^{-ik},e^{ik}).
$$

With Fourier convention $e^{ikx}$ the A component moves right by one cell, the B component left by one. Reversing the pulse order reverses both. All 30 input words placed an initially localized A particle in the correct cell with probability one to numerical precision. B gave the opposite sign. An equal A/B superposition gave mean zero. This protocol deliberately engineers a translation, with zero net shift across the two components. It is a control experiment, not evidence that an arbitrary smooth pump produces an exact shift.

**A directly testable reliability law.** For N forward cycles with identical fractional timing error ε on both pulses, the furthest reachable right cell can be reached only by making both swaps each cycle. Each amplitude has modulus $|\cos(\pi\varepsilon/2)|$. Thus on an unwrapped chain with no competing paths around the boundary,

$$
P(X=N)=\cos^{4N}(\pi\varepsilon/2).
$$

At N=32 this is 98.43% for 1% timing error and 67.36% for 5%. For a target probability at least 99% the small-error branch requires

$$
|\varepsilon|\le (2/\pi)\arccos(0.99^{1/(4N)}).
$$

The bounds are approximately 0.80% for 32 cycles and 0.14% for 1,000. These are ideal coherent-model predictions with systematic timing error. They exclude disorder, dephasing, losses and readout imperfections. On 8- and 16-cell rings, 12 perfect forward steps both read −4 in centered coordinates. A 32-cell ring reads 12. Perfect dynamics still require adequate memory.

## 6. Proposed discriminating measurement

Use a two-sublattice photonic or atomic array with independently addressable intracell and intercell couplings. A photonic intensity profile can realize the single-particle linear propagation test. A filled-band current requires appropriate preparation or averaging. Do not infer a filled band from one beam at a single momentum.

* Calibrate the two isolated swaps using a single dimer and freeze settings before sequences. Prepare a localized A or B input. For the 32-step trial use at least 129 cells centered on the input. Independently characterize coupling inhomogeneity, detector dark counts and loss.
* Randomly interleave 0%, 1% and 5% duration offsets and reversed order. Preserve the full output histogram. Report both the fraction of total incident signal arriving at the target and its conditional fraction among detections. An intensity fraction is not a sample of independent particle shots unless the counting model justifies it.
* The ideal target fractions at 32 steps are 1, 0.9843 and 0.6736. Fit no extra scale to these three outcomes. For independent particle trials, freeze trial counts and simultaneous confidence intervals before unblinding. Reject the calibrated ideal model if a predicted fraction lies outside the interval enlarged by measured timing and detection uncertainty. Do not infer universal failure of topological arithmetic from experimental imperfections.
* Compare the distribution with a slow smooth pump measured by both mean displacement and target occupancy. An integer mean together with low target occupancy would directly reject the claim that quantized expectation guarantees a readable integer in every run.

## Reproduction and scope

From this folder, with Python 3 and clang++ supporting C++17, run the following in order.

    python3 run.py
    python3 composition.py
    python3 readout.py
    python3 check.py

The first command generates pump.csv and summary.json. The second writes coordinate_composition.csv. The third generates memory.csv and readout.json. The last checks timing and composition results. For memory.csv, modes 0 and 1 use original and flattened energies. Modes 2, 3 and 4 use the swap protocol with A, B and balanced inputs. T in swap rows is the single pulse duration. The integer net is computed after propagation. The field upper in pump.csv reports final upper-band occupation and return_distance the momentum average of half the Bloch-vector difference. C48 and C96 always refer to the lower-band invariant, even for the upper and mixed controls.

The topology lives on a chosen parameter space. The drives supply winding data and a time standard. A measurement of integrated current requires a recorder; a position record needs distinguishable cells. These tests support a limited physical realization of arithmetic and do not show how the universe chooses its own clock, generates arbitrary integers from an unlabelled vacuum, or reads them without resources.
