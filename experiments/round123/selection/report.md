# Which counter harmonics survive at low energy?

**A counter harmonic can stay slow yet lose its ability to carry a coherent signal across a single short link.** These are two different divisibility tests. In a 25-state model with dominant stride five, every counter harmonic can stay slow. Only the five multiples of five retain coherent short steps in both twisted directions.

## Two conditions from the same lattice

There are m counter values. A positive unit step in Y adds qx to the counter at coordinate x. X steps leave it unchanged. A harmonic r responds to a counter increment z by the phase exp(2πirz/m). Long edges are exact powers of these unit moves, with stride s. Short links have strength proportional to ε². Long links retain order-one strength. A macroscopic tick lasts .2ε.

Going round a square of two stride directions adds qs² to the counter. Going round a rectangle with one stride and one short step adds qs. The two phase conditions are

    m divides r q s²      a bounded-frequency branch exists,
    m divides r q s       a single short translation preserves the slow cell.

The first statement uses an infinite homogeneous lattice or compatible periodic cells, the positive spatial Laplacian and the tuned [alternating carrier](../../round117/species/report.md) for odd s. The second concerns the projection onto states constant along stride links. Neither tests the stability of nonlinear packets.

If only the first condition holds, a single short X or Y step takes the state into an orthogonal subspace. Projecting the transverse short Laplacian back gives exactly four times the identity. The compressed operator has no coherent transverse short-hop term in that harmonic. Waves can still propagate over long distances through the dominant stride links.

## What this means for arithmetic

The numbers of slow and coherently transported harmonic labels, including zero, are gcd(m,qs²) and gcd(m,qs). The coherent harmonic phases can distinguish a product ab modulo at most

    gcd(s, m/gcd(m,q)).

With q=1 and stride five, changing from m=5 to m=25 increases the number of slow labels from five to 25. The coherent phases in both models distinguish products modulo five. This explains why the [earlier multiplication experiment](../../round121/lift/report.md) could use a five-state subspace. The divisibility condition alone cannot guarantee a nonzero detector amplitude.

At m=9 and stride five only the neutral label survives for q=1. At m=9 and stride three all nine survive and three can carry coherent short translations. Adding a second stride can eliminate slow branches. A second link stronger than order ε² imposes its own compatibility constraints, including mixed rectangles.

## Which information is lost?

In the 25-state model the five twists q = 1, 6, 11, 16, 21 give identical projected short-step dynamics, even with the [affine bond interaction](../../round119/affine/report.md). The full unprojected dynamics differ in labeled counter coordinates. A direct calculation on two generic preparations and a coherent control checked this distinction. Projected accelerations from the additional potential agreed with the reduced calculation to 5.09 × 10⁻²¹ absolute. Unprojected differences reached 2.96 × 10⁻⁶.

The full low-frequency eigenvalue can distinguish these twists at higher order if the observer can identify the specific harmonic r=1. For q=1 versus 6 the difference of the lowest rescaled spatial eigenvalues at zero cell momentum fell from .00216 at ε=1 to 3.37 × 10⁻¹⁶ at ε=1/128. The leading power is ε⁶. Without calibrated counter labels all unit twists are isomorphic under counter relabeling. Their unlabeled spectra agree.

## What finite boxes change

A wave must also come back with the same phase around a periodic cycle. With m=25, q=r=1 and s=5, a 50×50 transverse torus supports 25 independent stride-constant components. On a 50×40 torus it supports only five. On a 40×50 torus all 25 remain, even though the unit-step twist changes at the X seam. Changing X to 42 removes all of them because the stride no longer preserves the X residue modulo five.

We checked 44,226 parameter assignments with 4,410 distinct magnetic cells. The divisibility tests and the projected operator agreed in every case. A separate traversal of 59,132 finite tori confirmed the boundary-corrected count in every case. Of these, 3,500 had a seam that changed whether a slow component existed. The algebra constrains which information can remain accessible at a given scale. It gives no preference for three spatial dimensions or for a particular counter modulus.

[Proofs, limits and replay](methods.md) · [Primary plan](protocol.md) · [Fourth-order follow-up](fourth.md)
