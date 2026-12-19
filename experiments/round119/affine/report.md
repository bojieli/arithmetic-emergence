# A quadratic arithmetic signal with an affine local force

**The bond interaction alone reads all 81 modular products on nine counters at ε=1 and ε=1/8.** The successful preparation retains the mean of a counter impulse, and the receiver uses the sum and difference frequencies of the inputs. The original five-counter experiment loses its phase signal by an exact symmetry. Shrinking the amplitude together with ε preserves the normalized nine-counter response while requiring finer absolute measurements.

## Law and scope

Let L be the positive graph Laplacian of [R117](../../round117/arithmetic/report.md). Each short generator has weight K=κ₀ε² and its fifth power has weight H=1+κ₀−K, κ₀=.20890894205034952. A Y step of length r shifts the counter z by rqx modulo p. Let P average over counters, Q=I−P, T=I−L/C and C=12(K+H). For a deviation u from the alternating carrier write

    S=TPu,    v=Qu+S,    bᵢ=Sᵢ/√(ε²+Sᵢ²),
    Mᵢ=½ Σⱼ kᵢⱼ(vᵢ−vⱼ)²,    E=−γ Σᵢ bᵢ Mᵢ,
    Jᵢ=Σⱼ kᵢⱼ(bᵢ+bⱼ)(vᵢ−vⱼ),
    −∇E = γ [TP(b′M+J)+QJ].

Here γ=.001 and b′=ε²/(ε²+S²)^(3/2). The first variation of b gives TP(b′M), while the two endpoints of each bond give J, pulled back by Q+TP. An independent centered difference of the undirected-edge energy on a small twisted lattice at ε=1 and 1/32 agreed with the directional gradient within 2.41 × 10⁻¹¹ relative error at increment 10⁻⁶.

Within one unit of each carrier value, the restoring force is exactly affine. The centered difference of u divided by τ=.04 is therefore

    −Lu + (.2 log|Uₜ|−.8)u −∇E.

The absolute carrier magnitudes alternate in the repeating sequence A,B,B,A, with A=84.79318771573914 and B≈35.20998364864988. Both S and v annihilate the unperturbed checker. No nonlinear term from the on-site logarithm acts within this interval. The largest absolute deviation was below .233 across all 500 primary records, and below .00669 in 184 additional records. The solver evolves deviations and uses no comparison trajectory to infer products.

## Why the five-state code loses the signal

Each distinct nonzero counter Fourier pair ±k can be rotated by its own constant phase, with complex conjugate phases for the two signs. This orthogonal operation commutes with every counter shift, L and P. It preserves the neutral field and the sum over counters of each bond square. Consequently the affine update is equivariant under these rotations as long as it stays in the affine range.

In the [old p=5 launch](../../round107/arithmetic/report.md) the two inputs occupy different pairs, ±1 and ±2. An axial translation of either wave changes its phase. Translating both is exactly a combination of the two independent rotations. The neutral deviation must therefore be axially constant, even after nonlinear evolution. The maximum observed magnitude in either target bin across 84 records was 2.23 × 10⁻¹⁶. This obstruction refers to this encoding and receiver.

## Two common counter modes give a measurable product

For p=9 use the [two fifth-link placement](../../round117/arithmetic/report.md), y period 40, axial period 80, θ=2πw/80 and δ=2π/9. The previous deviation is zero. On the current slice the first input selects x=a modulo nine at y=8, and writes e 1_{z=0} cos(4θ). The second at y=18 writes e cos(5θ+bδz) for all x. The letter b here denotes the second operand. The impulse contains every counter harmonic. Its mean was subtracted in the original composite code. Retaining it gives a common neutral mode even when b=0. Neither write uses both labels.

Measure twice the Fourier coefficients Z₁,Z₉ of the transverse sum of Pu at axial indices 1 and 9. As in R117, the receiver reconstructs twenty selected x columns by periodicity, takes paired axial differences to suppress single-input signals and divides by the known response at each target bin. An activation requires both magnitudes above 10⁻¹⁰, starting on the launch slice. The first such frame through tick two gives

    answer = (16d)⁻¹ round[2(9 arg Z₁−arg Z₉)/δ]   modulo 9,    d=10.

The axial origin cancels because 9·1−9=0. Doubling the phase cancels real sign changes. In the predicted quadratic signal both coefficients have phase dqabδ up to such signs, so the answer is qab. The inverse exists because 160 and 9 are coprime. Control of the relative preparation phases and knowledge of the frequencies remain necessary.

## Deriving the weak signal for b≠0

At tick one the columns are two edges apart. Their charged parts cannot contribute a cross term to a single launch bond. The second input has zero counter mean. Its cross term with the neutral part of the first input averages to zero. A neutral output involving both charged inputs first becomes possible on tick two.

For the leading term use the linear first-frame propagation operator Dⱼ−τL⊥ at axial index j, where L⊥ acts only on x,y and the counter. Write

    λⱼ=4K sin²(πj/80)+4H sin²(5πj/80),
    Dⱼ=2+τ(.2 log A−.8−λⱼ),
    νᵣ=2K[1−cos(bδqr)]+2H[1−cos(5bδqr)].

At the two measured frequencies the cross part of the bond square is obtained from v Lv−½L(v²). After moving the transverse Laplacian between the two inputs its operator is

    (D₄−τL⊥)(D₅−τL⊥)(λ₄+λ₅−λₖ+2L⊥).

Only powers two and three of L⊥ can connect the columns. Two Y hops give H² exp(i dqabδ). The third power inserts one transverse diagonal or X operation before, between or after those hops. The diagonal Y contribution summed over the three positions is 6(K+H). Moving the X operation past r=0,5,10 remaining Y steps contributes the corresponding νᵣ. The counter average of the shared mode gives 1/p. Twenty columns and the cosine product give 10/p. Applying the final filter T yields the forecast

    Zₖ ≈ exp(i dqabδ) (10/p) τγ e² H² (1−λₖ/C)/ε
           × [τ²(λ₄+λ₅−λₖ+12(K+H)+2 Σᵣ νᵣ) − 2τ(D₄+D₅)].

This is an expansion at small amplitude for fixed ε. Its maximum relative complex error over nonzero second operands at e=.1 and q=1 with the full impulse was .00333% at ε=1 and .195% at ε=1/8. Both satisfy the planned 1% tolerance. At ε=1/32 the sampled cases reached 2.86%. For (1,1) there, reducing e from .1 to .05 to .025 reduced the discrepancy from 2.83% to .757% to .193%.

## Which measurements actually worked?

* With the full impulse, all 206 nonzero-b active primary records first read correctly at tick two. For b=0 the filtered neutral components already overlap at launch, and all 32 such records read correctly at tick one. The two complete 81-case grids used q=1, e=.1, ε=1 and 1/8. Additional probes reversed the twist or set it to zero, giving negative products or zeros respectively.
* Subtracting the impulse mean preserved all 78 charged readings but left all 18 zero-second-input records silent in the new bins. The successes for zero therefore depend on a genuine measured signal. No blank was assigned zero.
* The earlier bins 3 and 13 gave 81 blanks at ε=1, then only the nine b=0 products at ε=1/8 on the complete grids. At ε=1/32 all ten sampled full-impulse pairs activated those bins at tick two. A blanket symmetry prohibition on the old bins for nine counters would be incorrect.
* All 70 nine-counter omission records and 12 interaction-off controls were silent. These counts are deterministic tests, including correlated preparations.

## Shrinking the amplitude with the lattice scale

For a deviation u=εr, the quantities S and v are proportional to ε, M is proportional to ε², bε(εs)=b₁(s), and b′ε(εs)=b′₁(s)/ε. Both parts of the force therefore scale by ε exactly at given L. The update for r depends on ε only through K,H. This gives a regular fixed-time limit of the normalized response. It supplies no fixed absolute lower bound on Z.

With e=.1ε the sampled nonzero-b minimum of |Zₖ|/ε across the two bins went from 1.12020 × 10⁻⁷ at ε=1/32 to 1.12048 × 10⁻⁷ on the full grid at 1/4096. The fixed threshold recovered all ten probes through ε=1/1024, including delayed tick-two readings for b=0. It gave ten blanks at 1/2048 and 81 blanks at 1/4096. A separate threshold ε·10⁻¹⁰ recovered all 81 on that grid and all 70 earlier active probes. All 33 omissions were silent. At the smallest scale this second threshold is about 2.44 × 10⁻¹⁴. We did not simulate instrumental noise or the cost of the global measurement.

The demonstrated computation is modular, uses a supplied coherent preparation and is read at microscopic times. It establishes that the bond force can mediate multiplication without a nonlinear local restoring term. Neither an automatic choice of counter size nor macroscopic access to this observable has been shown.

## Replication

Run `sh replay.sh` to score saved profiles and repeat the derivative check, or `sh replay.sh --fresh` to rebuild all trajectories with C++17 and Python 3. Each binary stores little-endian binary64 profiles in the order of acquire.py or scaled.py. Each record contains the launch profile, then two pairs of profile and peak deviation. The [main protocol](protocol.md) and [scaled follow-up](scaled.md) have separate checksums. The derivative check shares the geometry and counter average with the simulator. It constructs the energy independently of the force.
