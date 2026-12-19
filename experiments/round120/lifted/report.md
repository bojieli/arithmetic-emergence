# Twenty-five counters support both a product signal and low-energy charged states

**The two-tick experiment recovered every product modulo five, but the inputs have zero projection onto the joint fifth-link kernel.** A common rule and a common finite geometry suffice for both observations. They do not demonstrate multiplication by the low-energy charged modes.

## Why change the counter period?

Let a short Y step shift z by qx modulo p. Traversing a square made of fifth steps changes z by 25q up to orientation. At p=9 and q=1 this phase prevents a nonconstant counter mode from being invariant on every fifth link. At p=25 the shift vanishes. Periodic boundary conditions still matter. A fifth-link Y cycle of length Y/5 shifts z by Yqx, which need not vanish for Y=40. We chose Y=50 and an X period divisible by 50 for p=25. The smaller p=5 and p=9 controls retain Y=40.

We used the [affine bond update and detector](../../round119/affine/report.md) with K=.20890894205034952 ε², H=1+.20890894205034952−K, γ=.001 and h=.2. Each run starts with zero previous deviation and two writes at amplitude e=.1ε. The axial period is 80. With θ=2πw/80 the first write is e 1_{z=0} cos(4θ) at y=8 and x=a modulo 25 or modulo five. The second is e cos(5θ+2πbz/25) at y=18 and every x. Both operands range from zero through four. Neither write uses both labels. The carrier remains inside its affine neighborhoods throughout, with peak deviation below .227 over 378 records.

The computation uses the exact p-column translation period of deviations. For odd p the carrier itself changes sign under this shift, but the affine slope is unchanged. The receiver sums the periodic repeats representing 20 selected x columns. Thus the inferred physical X periods are 500 for the sparse 25-counter impulse and 100 for its repeated version. This keeps the same signal normalization across launches, with different physical apertures. The kernel calculation uses X=50, a common cell that tiles both.

## How the product appears

For b≠0 the quadratic cross terms at frequencies 1 and 9 have leading phase

    2π·10qab/25 = 2π·2qab/5

up to real signs. The two steps are each of length five. Replacing x by x+5 adds an integer number of cycles, so the repeated preparation is coherent. Let Z₁ and Z₉ denote twice the Fourier coefficients of the summed counter average. After the R119 axial differences and their response correction, compute

    Φ = 2(9 arg Z₁ − arg Z₉),
    answer = 32⁻¹ round(5Φ/(2π)) modulo five.

The factor two removes sign ambiguity. The combination removes a common axial origin. The first tick through two on which both magnitudes exceed the threshold determines the answer. For b=0 the full impulse and the second wave share a neutral component. That case can be detected a tick earlier.

* At ε=1/8 both p=25 preparations returned 25/25 products. The repeated preparation returned 25/25 at ε=1/128. In each grid five zero-second-operand cases were read on tick one, and twenty charged cases on tick two. The smallest charged harmonic divided by ε was 4.38 × 10⁻⁸ across these grids. The R119 quadratic prediction missed the measured complex coefficients by at most 7.24 × 10⁻⁶ relative. A four-pair twist reversal negated the products. Setting q=0 gave zero in all four probes.
* At p=5 the detector used separation two with the same full impulse and returned 25/25 at ε=1. At ε=1/8 and 1/128 all 25 pairs went silent at each scale. Replacing two fifth links by short links supplies a factor K² in the charged quadratic signal. Even after division by ε it therefore weakens as ε⁴ to leading order. The minimum charged magnitude divided by ε fell from 7.04 × 10⁻⁹ to 1.61 × 10⁻¹² at the first reduction.
* At p=9 with separation ten the detector used 160⁻¹ modulo nine. All 25 tested pairs gave the correct products **modulo nine** at each of ε=1, 1/8 and 1/128. These are a subset of the nine-counter multiplication grid.
* Across all three geometries, 111 omission records and 18 interaction-off controls remained blank. The fixed threshold 10⁻¹⁰ and scaled threshold ε·10⁻¹⁰ agreed on every case here. The [earlier precision study](../../round119/affine/report.md) shows why this need not persist for smaller ε.

The vanishing fifth commutator also means that the surviving fifth twist can be removed by a position-dependent change of counter coordinates. The writes then transform as well. The [gauge control](../gauge/protocol.md) addresses this separate issue. Reading a phase in these coordinates does not establish an invariant curvature mechanism.

## What the low-energy subspace contains

At p=25, q=1, write x=α+5m, y=β+5n with residues α,β from zero through four. In a counter Fourier sector r the entire transverse fifth-link kernel is

    u(x,y,z) = c(α,β) exp[2πi r(z−5αn)/25].

An X fifth step preserves α. A Y fifth step replaces n by n+1 and adds 5x to z, leaving the phase fixed. Both cyclic boundaries close. Conversely each residue pair is connected by the transverse fifth generators, so one coefficient per pair suffices. There are 25 transverse degrees of freedom per r. Including axial invariance adds five independent axial residues, hence 125 kernel coordinates per counter frequency before taking real combinations.

Projecting the transverse short Laplacian onto this space gives distinct operators.

* For r not divisible by five, a short X hop carries a phase averaging to zero over n. The short Y phase averages to zero over m. Only the diagonal degree four remains. This persists for edge weights depending on the neutral residues, since the weights are constant over the two averaging indices. The diagonal then becomes the local weighted degree. In particular, the charged sectors r=1 through 4 used for the second writes have no leading transverse hopping between residues in this projected problem at zero slow momentum.
* For r=5j the short graph is the five-by-five magnetic graph with Y phase exp(2πi jα/5). Its minimum transverse eigenvalue is about 1.033552 for j=1 and 1.381966 for j=2. The neutral sector has a constant zero eigenvector. These eigenvalues are for the unit short operator. Physical contributions acquire the factor K. They permit low-frequency states as K shrinks.

The direct projection in kernel.py enumerated a 50 by 50 transverse cell in all 25 counter sectors. Fifth-step invariance held within 1.08 × 10⁻¹⁵. The largest matrix-entry discrepancy from the formulas was 4.14 × 10⁻¹⁴ in the constant-weight test and 4.18 × 10⁻¹⁴ with a varying test weight. The latter is one numerical example of the analytic averaging rule.

## Do the launched waves use that subspace?

Transverse projection preserves 2% of the squared norm of the sparse impulse and 10% for the repeated impulse or the second plane. The y row alone gives a factor 1/10 and selecting one column in each group of five contributes another 1/5 for the sparse version. The axial fifth step then requires period five. For axial index k the kernel overlap contains

    (1/16) Σ_{n=0}^{15} exp(2πi kn/16).

This vanishes exactly for k=4 and 5. The corresponding unit fifth axial eigenvalues are 2 and approximately 2.76537. They remain bounded away from zero at every ε. This explains why a successful signal can coexist with a disconnected low-energy description. Neither launch starts in that description. The nonlinear evolution may subsequently generate slow components, but a separate experiment would need to demonstrate information transfer to them.

A prospective low-energy experiment could use the r=5j modes, y residues separated by two, and an axial wavelength increasing as ε decreases. It would need a physical observation time long enough for short-link transport. Success of the present microscopic detector does not predict success of that experiment.

## Replication

Run `sh replay.sh` for saved observations or `sh replay.sh --fresh` to rebuild the C++17 solver and regenerate the profiles. Python 3 uses the standard library. The binary format matches R119. In the results, full=1 selects x=a modulo p and full=2 selects x=a modulo five. The [protocol](protocol.md), solver, kernel calculation and results are checksummed. These are deterministic calculations with a common simulator.
