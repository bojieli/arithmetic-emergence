# R616 | Independent audit and weaker data requirements

I found no gap in [R614](../../round614/uniqueness/report.md)'s regular group identification. **At 625 sites, even two independently permuted row histograms suffice.** The same detector need not be tracked between the two bands. At 125 sites the first histogram alone suffices. I checked the order-125 obstruction with a different projector construction and exact arithmetic modulo a prime, then tested all possible restrictions of the second band to the first-band kernel.

The assumptions are a real symmetric operator commuting with a regular group of site permutations, exact native histogram data for Kⱼ=N Pⱼ where Pⱼ is an orthogonal band projector, and the indicated site counts and ranks. The target is the abstract group. The theorem does not identify general couplings or the labeling of group elements. It requires spatially resolved data even though labels can be discarded.

## Independent projector construction

Run `sh replay.sh` here, using uv, SymPy and NumPy. [exact.py](exact.py) constructs the integer matrix action L=8M by modular coordinate updates. It generates e,L e,…,Lᵐ e from one site until the first rational linear dependence. The resulting monic polynomial p annihilates e, hence every basis vector by native transitivity. For a simple root a of p the desired column is

    N [p(L)/(L−a)] e / p′(a),

where the bracket means polynomial division before evaluation. I used residue classes of rational polynomials modulo the irreducible factor defining a. Root counts isolate the first two positive levels in (1,1.2) and (1.2,1.5) for both sizes. The corresponding irreducibles are

    f = x⁴−15x³+75x²−140x+80,      g = x²−5x+5.

The first row repeats exactly fivefold at 625. K₁/10 has no zero, and takes the value 1 only at the origin in the 125-cell row. Its neighbor value 1−a/4 has degree four. In the field of f we have √5=(−a³+11a²−35a+30)/2, by squaring and checking the sign on the isolating interval. Using its negative would also permute the primitive fifth-root choices. K₂ at 625 has 48 distinct values in ℚ(√5). All calculations in audit.txt (`audit.txt`) are exact.

## First-band reduction, including stabilizers at 625

The one-dimensional characters alone cannot give the degree-four entry. The real cyclotomic field has degree 50 or 250 and each individual character has multiplicity one in the regular representation. Nonconstant irreducibles occur in distinct conjugate pairs because a nontrivial irreducible image of odd prime-power order has a nontrivial scalar center. Degrees are powers of five. Thus rank ten forces one five-dimensional irreducible ρ and its conjugate. Projecting the site vector and normalizing gives K₁/10=Re q with q(g)=⟨v,ρ(g)v⟩ for some unit vector v. Value one means exactly that g fixes v.

At 125 this gives faithfulness. At 625 the stabilizer has order five. It cannot act nontrivially in the image. Indeed the image is nonabelian of class at most three. Choose u noncentral but central modulo its center. Some commutator with y is a nontrivial scalar of order five by taking determinants. Hence u has five eigenlines cycled by y. An element h fixing v commutes with u, since otherwise q(u) would equal a nontrivial scalar multiple of itself. The diagonal entries of h on the lines are fifth roots ζ raised to exponents bⱼ. Commuting three times with y gives identity, so third cyclic differences of b vanish in 𝔽₅. The evaluation polynomial of degree at most four for b thus has degree at most two, as taking three differences preserves a nonzero leading contribution at degrees three and four. A nonzero polynomial of degree at most two vanishes on at most two indices. Then v has support of size at most two. Its difference set has size at most three in ℤ₅, so some y-power has zero overlap with v. This contradicts the first histogram. Consequently h acts trivially. The kernel H has order five and is central because its conjugation automorphism group has order four. Passing to G/H gives the faithful 125 test.

## Independent exclusion of exponent 25

A nonabelian order-125 group has center of order five and elementary abelian quotient of order 25. Fifth powers give a linear functional into the center by class two. Zero gives the native Heisenberg presentation. In the other case pick quotient generators x,y with x⁵ nontrivial and y⁵=1. Choose central and generator conventions so that ρ(y) is diagonal with entries ζʲ and ρ(x) is a cyclic shift times η, where η⁵ is a nontrivial fifth root.

Remove the center's five real entries from K₁/10. Every remaining central coset gives a sequence tⱼ=Re(q ζʲ) satisfying

    tⱼ₊₂ = ((√5−1)/2) tⱼ₊₁ − tⱼ.

The code enumerates first and second terms in the exact quartic field. Only 25 sequences survive. They are precisely cyclic rotations of five sequences from real signed representatives d. Each sequence has a single representative entry, so the histogram fixes the inverse-paired counts (2,2,2,4,2). Thus every q is exactly d ζᵏ. Lifting x,y by central multiples normalizes q(x),q(y) to these real representatives.

Let p and R be inverse Fourier transforms along q(yᵇ) and q(xyᵇ), respectively. Then pⱼ=|vⱼ|² and Rⱼ=η vⱼ conjugate(vⱼ₊₁). In particular

    Σ |q(xyᵇ)|²=5Σ pⱼpⱼ₊₁,   Rⱼ conjugate(Rⱼ)=pⱼpⱼ₊₁,   ∏ Rⱼ=η⁵ ∏ pⱼ.

[audit.py](audit.py) reduces these identities modulo 10091, with a↦4507 and ζ↦8210. The script checks primality, f(a)=0 and ζ+ζ⁻¹=(√5−1)/2 in the residue field. This defines a reduction on all the needed expressions since the quartic field is real, ζ is quadratic over it, and the denominators are units. Conjugation is applied by inverting ζ **before** reduction. No roots of order 25 need to be reduced.

For q(y),q(y²) enumerate both representatives and the second phase, fixing the rest by conjugation. Enumerate all five representatives on the x line subject to remaining counts and the first identity, then the last four phases. Omitting real positivity permits additional trials. Of 1,500,000 trials after pruning, 30 pass the second identity. All 120 nontrivial twists fail the last identity modulo the prime. This confirms R614 independently of any Fourier rounding analysis.

## Upgrading the 625 result to independent histograms

We know G/H is the order-125 Heisenberg group. Let a,b count conjugate pairs of H-eigenvalues of types ±1 and ±2 in the rank-16 second band for some generator of H. On H the K₂ entries equal traces on that band, since its projector commutes with translations and H is central. More explicitly, all diagonal entries of the projector times a central translation agree, so the scaled entry equals their sum. Thus the two nonidentity values are

    16 − 5(a+b)/2 ± (a−b)√5/2.

Searching a,b≥0 with a+b≤8 against the exact second histogram gives only totals 0,1,5,6. Zero is impossible since 16 occurs once. The following argument handles the three other totals without knowing which sites are in H.

**For totals 1 and 6, a one-dimensional character χ detects H**, average K₂ over the commutator subgroup to retain only characters. This works because the commutator subgroup is normal and only linear irreducibles have a fixed vector under it. Select a nontrivial frequency on H by a five-term Fourier transform. For total 1 this isolates χ. For total 6 there must be a nonlinear pair, because a purely linear band on a nonabelian group would give 16 on the whole commutator subgroup. A nonlinear pair costs ten dimensions, leaving exactly one nontrivial linear pair on H, which the same transform isolates. Each individual character has weight one by regularity. The result χ(g) belongs to ℚ(ζ) for every g since K₂ takes values in ℚ(√5). Thus χ cannot have order ≥25, as a primitive 25th root has degree 20. The restriction to H is therefore an isomorphism onto the order-five image and ker χ splits off H. This gives the native direct product.

**For total 5** there are two possibilities. If five linear pairs detect H, the remaining six dimensions also have to be linear, already impossible. Otherwise a single nonlinear pair detects H and three linear pairs descend to G/H. (For total 1 only the unique nontrivial linear pair mattered.) On every coset over the commutator subgroup of G/H the descending characters contribute 6. There are five such cosets. The nonlinear pair has just one central frequency and its conjugate, so after reordering each coset's entries read 6+Re(c ζʲ) for some complex c. Enumerating the first two entries from the 48 values and applying the same recurrence to the deviations from 6 gives only two possible multisets. In units (u+v√5)/8 their pairs (u,v) are

    (18,−14)  (38,−18)  (38,10)  (38,18)  (108,4)
    (28,−20)  (28,−20)  (28,20)  (28,20)  (128,0).

Every such coset consumes either (108,4) or (128,0), but only three such entries exist in the whole histogram. This rules out total 5. The exact search even allows repetitions without checking multiplicities until this last step.

The second histogram is doing real work. A nonsplit lift taking x of order 25 can retain the first projector by pulling it back from the quotient, as in R614. The independent histogram test uses only the two bands and regularity. Neither strict positivity of edge weights nor classification tables for order-625 groups enter. No finite noise budget has been established by this argument.
