# Disjoint multiplication in a low-energy subspace of the 25-counter rule

**Both inputs can remain entirely inside the fifth-link kernel.** At reduced time T=.8 the neutral detector read 200/200 products modulo five across eight lattice scales. Every pair starts on different rows, including all forty tests with second operand zero. The result requires a phase reference, a coherent spatial average and adequate normalized precision. At the stricter of the two planned detection thresholds, 75 of those readings were blank.

## An exact invariant subspace

Take visible periods X divisible by 50 and Y,W divisible by ten, with p=25. For any real array r on five residues in each of x,y,W,z, define a deviation on the full geometry by

    u(x,y,W,z) = ε r(x mod 5, y mod 5, W mod 5, z mod 5).

The full physical field is the sum of u and the undriven checker of [R119](../../round119/affine/report.md). Use this relation on both initial time slices. The construction embeds the [R121 slow calculation](../slow/protocol.md) as well as the disjoint launch below.

1. Every fifth edge leaves r unchanged. A Y fifth edge advances z by 5qx, a multiple of five even when it changes the actual 25-state counter. Every short edge acts on r exactly as the original five-counter edge, including across periodic boundaries.
2. The 25-state counter average P on this array equals the five-state average, since each residue appears five times. Its complementary projection Q=I−P has the same property. Only harmonics divisible by five occur on the 25-state counter.
3. The positive Laplacian L acts on a lifted deviation as εK times the unit short Laplacian of the tile, with K=.20890894205034952 ε². The fifth weight H=1+.20890894205034952−K still contributes to the checker eigenvalue C=12(K+H). The checker itself is annihilated by Q and by T P with T=I−L/C. Thus the density uses only S=TPu and v=Qu+S. Both remain lifts. Every bond difference on a fifth edge vanishes for v.
4. With bε(S)=S/√(ε²+S²), the scaled saturation obeys bε(εs)=b₁(s), b′ε(εs)=b′₁(s)/ε. The quadratic bond density Mᵢ=½ Σⱼ kᵢⱼ(vᵢ−vⱼ)² scales as ε². The two-endpoint variation Jᵢ=Σⱼ kᵢⱼ(bᵢ+bⱼ)(vᵢ−vⱼ) scales as ε. The entire acceleration γ[TP(b′M+J)+QJ] therefore preserves the lift, with the same normalized equation on the tile.
5. The local affine slope is spatially uniform even though the sign of the checker alternates. The centered update consequently preserves the lift by induction whenever the physical deviation stays inside the unit tube. The measured peak over the main runs was .1.

This is an exact restricted dynamics for every tested ε. The larger fifth-link kernel also contains sectors with counter charges indivisible by five. The argument does not impose invariance of that whole space. The [previous fixed-tick experiment](../../round120/lifted/report.md) used other harmonics with no joint kernel projection. Here the short generator carries the twist, all active linear spatial eigenvalues are O(ε²), and the number of ticks at fixed reduced time grows as 1/ε.

## Two disjoint writes

Set δ=2π/5. On the tile the previous and current normalized deviations agree. The first writer puts .1 times the indicator of z=0 at (x,y)=(a,0), with no W dependence. The second writer puts .1 cos[δ(bz+W)] at every x on y=2. These supports never overlap. The second write has counter charge 5b in the full space. The first includes a counter mean and contains every fifth-multiple charge. The choices of a and b are independent.

For b=0 the second write is already neutral, so measuring its W harmonic alone would incorrectly suggest a signal even if the first writer were absent. To require a mixed contribution define

    F(k,l) = mean over x,y,W,z of r exp[−iδ(kx+lW)],
    D = F(1,1) conjugate(F(1,0)).
    answer = 4⁻¹ round[2 arg D / δ] modulo five.

Both magnitudes must exceed the prescribed threshold. The receiver uses the same rule for every operand, including zero. F(1,0) supplies the x origin. A known W phase and orientation remain necessary.

With A absent and b=0, the neutral wave is homogeneous in x. With A absent and b≠0, a W translation can be compensated by a constant counter shift. Both give F(1,1)=0. With B absent there is no W dependence. With γ=0, superposition of these two solutions gives no mixed harmonic. This removes a false detection from a single neutral write.

## Why the phase represents a product

The shear

    (x,y,z,W) ↦ (x+a, y, z+qay, W−2qab)

on the five-state tile preserves the edges, both carrier slopes, all counter averages and the pointwise operations. It maps the (0,b) preparation to (a,b). In the new B phase the z shift adds 2qab and the W shift cancels it. On the neutral output F(k,l) therefore acquires the factor exp[iδ(2lqab−ka)]. At a=0, reversing x,z,W simultaneously preserves both writes and the equation. The resulting Fourier coefficients are real. It follows that D has phase 2qabδ up to a real sign, and doubling it yields the stated decoder whenever its factors are nonzero.

This proves a phase identity. The experiment tests whether both factors become measurably nonzero. An unknown W translation changes D by a fifth root of unity, so this detector is not invariant to that translation.

## What the simulations measured

Use γ=.001, h=.2 and ε=1,1/2,…,1/128. Time T=hεn=.8 requires n=4/ε ticks. The readout time was fixed in the [protocol](protocol.md). Thresholds apply to deviations divided by ε.

* At q=1 and threshold 10⁻¹² all 200 active pairs passed. The 88 omissions and 200 zero-coupling controls were silent. At ε=1/8 and 1/64 the reversed and zero twists passed 50/50 each against their respective negative and zero predictions.
* At T=.8 the smallest |F(1,0)| in the main grid exceeded 7.09 × 10⁻⁴. The minimum |F(1,1)| was 9.51 × 10⁻¹¹. The largest wrapped error of the doubled angle was below 4.77 × 10⁻⁶ radians. For a=b=0, |F(1,1)| measured 9.75 × 10⁻¹¹ and 9.72 × 10⁻¹¹ on the finest two grids. Numerical convergence here is evidence for a nonzero signal at fixed reduced time, without a uniform lower bound.
* With the first writer missing the ordinary W harmonic reached .00995, while the mixed harmonic stayed below 2.75 × 10⁻¹⁹. With zero interaction its largest magnitude was 1.64 × 10⁻¹⁵ or less.
* At threshold 10⁻¹⁰ only 125/200 products were read at T=.8. All 75 failures were blanks. The separate scheduled T=1.6 and 3.2 samples gave 200/200 each at this threshold. Early samples T=.2 and .4 gave no activations at that threshold. At 10⁻¹² the corresponding early counts were 15 and 200. None of these times replaces the primary sample.

The normalized precision has a physical cost. At ε=1/128 the smallest primary mixed coefficient is about 7.43 × 10⁻¹³ in unscaled units. No environmental noise or cost of combining distant measurements was modeled.

## Direct full-graph verification

The independent size check used X=50, Y=W=10 and all 25 counter values, explicitly including both short and fifth edges. The projections concern deviations on a repeated carrier. The proof applies also at Y=50. At ε=1/2, a=2 and b=0,1,4, we compared all 125,000 normalized deviations with the tile through tick eight. We repeated those comparisons for the original R121/slow placement and charge. The largest absolute discrepancy over the six records was 1.36 × 10⁻²⁰. With the original placement, the full graph's W profiles at ticks 2,4,8 agreed with the separate slow_ref.cpp solver within 6.36 × 10⁻¹⁹. These are implementation checks on repeated data.

Run `sh replay.sh` for archived profiles and fresh size checks or `sh replay.sh --fresh` for a complete C++17 and Python 3 replay. The archive follows acquire.py order. Each record has five samples, each storing a running peak and 25 normalized x,W profile entries as little-endian binary64. In results.json x denotes F(1,0), y denotes F(1,1), and raw denotes F(0,1). The reference solver is a snapshot of ../slow/tile.cpp. All checksums matched in a clean rerun.
