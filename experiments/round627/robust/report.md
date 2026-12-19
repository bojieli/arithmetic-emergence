# R627 — Finite-error group identification from projector rows

**Regular scalar models of the wrong group cannot fit the native low-band rows within the following deterministic tolerances.** Divide each row Kⱼ=N Pⱼ(o,·) by the rank of its full band, so its diagonal entry is one. Compare by the largest absolute discrepancy after sorting. The second row may have a different permutation than the first.

| Cell size | First row K₁/10 | Second row K₂/16 | Group forced |
|---|---:|---:|---|
| 125 | .002 | unused | H₅ |
| 625 | .002 | .000625 | H₅ × ℤ₅ |
| 625 with common pairing | .002 | .0025 | H₅ × ℤ₅ |

The joint version requires one matching permutation meeting both bounds. These are distances between exact candidate and native predictions. **If both are allowed the same error around data, use half the displayed tolerance** by the triangle inequality. More generally, add the measured residual to the error budget. These thresholds assume exact ranks, distinct identified bands, real symmetric transport under a regular group of site permutations and a single scalar per site. They are not relative errors on entries close to zero. No independent-noise model or full-matrix access is needed.

The proof strengthens [R614](../../round614/uniqueness/report.md) and [R616](../../round616/audit/report.md). First reduce candidate representations by a tolerant character test, then exclude the wrong order-125 group by five-term Fourier tests. The second row checks whether the extra factor splits off. All numerical exclusion steps use integer comparisons and outward enclosures. The last section gives numerical examples bounding how large a tolerance might be possible.

## Rank-ten alternatives

In a regular representation of a group of order 125 or 625, rank ten either comprises five conjugate pairs of linear characters, or one five-dimensional irreducible representation and its conjugate. This follows as in R614 since irreducible degrees are powers of five, and no nontrivial irreducible of odd order is self-conjugate. The constant is the separate vacuum band.

Suppose first there are five character pairs. In their joint image every element of order five gives the mean of five cosines of fifth-root phases. Testing that element and its square against the first histogram within .002 leaves only the identity or five equal cosines with all phases nontrivial and identical up to signs. In particular every one of the five chosen characters is faithful on the joint image. Otherwise its kernel would contain an order-five element. Thus the image is cyclic. Its size is at least 125 because at most N/125 samples can be one. Choose an element of order 25 and orient the five characters by conjugation to give identical values on its fifth power. Each value at the element is then a 25th root with exponent j+5k, j fixed nonzero modulo five. Across its coset modulo the subgroup of order five these exponents advance together by multiples of five. Checking the four j values and all multisets of five k values against the allowed row entries gives maximum pointwise mismatch at least .01003433 somewhere in that coset. Thus this alternative fails.

The remaining normalized entry is Re q(g), where q(g)=⟨v,ρ(g)v⟩ with unit v. At 125 the identity is the only value near one, so ρ is faithful. At 625 five values lie within .002 of one, while all others are below .75. These five elements form a subgroup H. The displacement ‖ρ(h)v−v‖ is at most √.004, so products have real overlap at least .992 and stay in the same set.

### Why the five nearly perfect copies are a kernel

If the representation at 625 has nontrivial kernel it equals H. Otherwise choose u noncentral but central modulo the center in the faithful non-Abelian image. Some commutator with u is a nontrivial scalar fifth root by the determinant. Thus u has five distinct eigenlines, with the group acting by cyclic shifts on them. Its diagonal subgroup has order 125. Let h generate H. The orthogonal projection of v onto the h-fixed space has squared norm at least 1−.0016, by averaging the five real overlaps.

* If h is diagonal, its entries are fifth roots with exponents described by a polynomial of degree at most two on the five lines. Commuting three times with a shift gives the identity by nilpotency class at most three, so the third cyclic difference vanishes. Hence at most two lines are fixed. At least two of the five shifts take these lines off themselves. At each of the 250 corresponding elements the absolute overlap is at most 2√.0016+.0016=.0816 by splitting v into its fixed component and the remainder. Only 180 target samples have absolute value below .10.
* If h permutes the lines, choose their phases and numbering so h is the ordinary cyclic shift, possible because h⁵=I. Its fixed line is the flat vector. Each diagonal element has entries proportional to fifth roots of a quadratic polynomial. To check this for arbitrary order, take cyclic ratios of the entries. The ratios have constant successive ratio, a fifth root by periodicity. Their product is one, so their initial value is also a fifth root. Summing their linear exponents gives the quadratic. Thus the absolute overlap of a flat vector with any group translate is 0, 1/√5 or 1 by summing a linear or quadratic phase. For a quadratic, squaring the sum and shifting the index leaves only the zero shift. Replacing the flat vector by v changes the complex overlap by at most 2√.0016+.0032=.0832. But a native .741612 sample requires real part in [.7396,.7437]. Its five scalar translates must all match the histogram. The five-sample check below puts the modulus within .00212 of .741612, impossible.

Thus H is the kernel and is central by conjugation into the automorphism group of order four. The row on the quotient is within .002 of the native 125 row since sorting repeats every value five times. This includes the previous five-sample test even before passing to the quotient, as explained next.

## Central orbits and order-25 exclusion

The image has a scalar subgroup of order five. Put ζ=exp(2πi/5). Each orbit gives real values tⱼ=Re(qζʲ). Orbits containing a sample near one in the kernel case are the exact scalar orbits. In the preceding faithful, cyclic-shift case h fixes the flat vector and need not fix v. To cover that case directly, [first.py](first.py) also checks the complete histogram with the three central bins included. The necessary recurrence starting at a,b is

    a, b, c b−a, −c(a+b), c a−b,        c=(√5−1)/2.

The nearest native entries to the first two values predict each later entry within (2+c)·.002 plus rounding. Testing the list with .00525 slack gives only rotations of the following six central patterns d cos(2πj/5).

| d | Number of cosets per 125, counting inverse pairs except center |
|---:|---:|
| 1 | center alone |
| .74161200 | 2 |
| .42133153 | 2 |
| −.48121479 | 2 |
| .14063069 | 4 |
| .03700989 | 2 |

Each pattern uses a distinct three-bin set and each representative occurs once per coset. The proof uses the exact bin centers to rounding error at most 3×10⁻⁸. The real projections of the difference between q and the matched d ζᵏ are each at most .00200004. One of the five unoriented projections is within 18 degrees of the difference, bounding its complex modulus by .002104. This gives the claimed orbit test and the inverse-pair counts.

For order 125 the only other non-Abelian group has an element x of order 25 and a noncentral y of order five. As derived in R614 take y diagonal with entries ζʲ and x the cyclic shift times η, where η⁵≠1 is a fifth root. Adjust central lifts so q(x),q(y) are near signed representatives with phase index zero. Inverse Fourier transforming q(yᵇ) and q(xyᵇ) along b gives

    pⱼ=|vⱼ|²,   Rⱼ=η vⱼ conjugate(vⱼ₊₁),
    |Rⱼ|²=pⱼ pⱼ₊₁,   ∏ Rⱼ=η⁵ ∏ pⱼ.

Enumerate the two representatives for y,y² and phase for y², then the five representatives on xyᵇ with the remaining counts and four free phases. Each computed inverse transform using the rounded representatives is within T=.00212 in absolute value, including integer rounding. Parseval allows pruning since Σ_b |q(xyᵇ)|²=5Σ pⱼpⱼ₊₁. A tolerance 24T covers both sides by expanding the products, using the unit sum of p. Intersect the modulus range for Rⱼ with the square roots of lower and upper products from pⱼ±T, clipped at zero.

Of 5,718,750 trials after pruning, 30 pass these magnitude checks. For all 30, every computed modulus is at least .012 and the product has positive real part exceeding 100 times its absolute imaginary part. The true argument of the product differs from zero by at most

    .01 + 5 arcsin(.00212/.012) < .90 < 2π/5.

This contradicts the nontrivial fifth-root phase. Therefore the order-125 group must be the native one. The obstruction is stable under the full entrywise tolerances, without testing small residuals modulo a prime.

## The independently sorted second row on 625 sites

Here work in **unnormalized K₂ units**, so the allowed error is .01. The central H action on the 16-dimensional band gives two values on nonidentity elements

    16 − 5(a+b)/2 ± (a−b)√5/2

where a,b count the two types of nontrivial conjugate frequency pairs. This follows from transitivity and the trace of the projector times a central translation. As in R616, the histogram allows only totals a+b=0,1,5,6. Zero would repeat 16 at least five times. The entire band cannot be linear since that repeats 16 on the commutator subgroup. Thus it consists of one nonlinear pair of dimension ten and three linear pairs.

For **total five**, the nonlinear pair detects H and the linear pairs descend to H₅. On each of the five H cosets over its commutator, the values are 6+Re(qζʲ) in some cyclic order. Enumerating the recurrence about 6 among the native bins below 14 gives a minimum maximum residual .0623059, larger than (2+c)·.01. Thus each coset consumes a target above 14. Only three are available.

For **totals one and six**, a unique linear pair χ,χ̄ detects H. If it has order five, its kernel maps isomorphically to G/H and splits the group as a direct product. Otherwise choose g with χ(g)=exp(2πi/25), which exists since χ has order at least 25. On gH this pair contributes the list

    Lⱼ=2cos[2π(1/25+j/5)].

For total one, the remaining contribution on gH is constant. Match the first value to any target, then predict each of the other four from the known differences. Some predicted value misses every bin by at least .0841277. Even .04 per entry is impossible.

For total six the two H-trivial character pairs contribute a constant m on gH drawn from six sums of two doubled fifth-root cosines. The remaining nonlinear pair is not constant on H. To separate it, use G′, the derived subgroup. Since χ detects H, G′ intersects H trivially and maps isomorphically onto the order-five commutator of H₅. It is normal of order five and hence central. The nonlinear pair cannot be trivial on G′, as that would make it linear. On the five elements of each g hʲ G′ the values are therefore a sinusoid around the mean m+Lⱼ. For each possible m the worst of these five recurrence tests has residual at least .03294, larger than (2+c)·.01. The test also works with numerator 2 in place of 1 in L, with margin .02697. This excludes nonsplitting.

If the rows are paired, the H entries are already identified by the first row. Their second mean is within .04 of 14 even with normalized error .0025. The exact mean must be the integer 14, so only total one occurs and the .0841277 gap suffices.

### Certificate details

The scripts use [R600](../../round600/abelian/certify.py) outward intervals for the native 125 rows. The full second row is the smaller row plus twice a W cosine. Computations use scale 10⁸. Each 25th-root cosine used by [second.py](second.py) is enclosed within one scale unit using the polynomial 16x⁵−20x³+5x and the known fifth-root cosine. Ordered disjoint brackets with opposite endpoint signs account for all five roots of each nontrivial equation. The recurrence comparisons pad by 500 units, enough for input, mean and multiplier rounding since magnitudes are at most 16 and the largest multiplier error is two units. Integer products in the Fourier tests stay below signed 64-bit capacity. The larger products use Python integers.

## How close can other groups come?

The lower bounds need not be sharp. [nearby.py](nearby.py) optimized a unit vector for the order-125 carry representation by successively increasing norms of the sorted residual over 300 starts. The saved vector (`winner.npz`) attains first-row error **.053337**. For 625, the nonsplit carry into W of R614 preserves the entire first projector. Its best unmodified second histogram among the tested linear carry directions differed by .053381. Allowing the charge-two multiplicity vector to rotate while retaining the charged W character gives a second-row discrepancy **.031019** with exactly matching first row. Both are admissible isospectral convolutions: in each case a unitary rotation on a five-dimensional multiplicity space and its conjugate changes the chosen band vector while leaving the spectrum and regular action intact. The 625 construction uses the quotient charge-two space, disjoint from the charge-one lightest band. These are explicit upper bounds obtained numerically. They do not establish optimality.

Run sh replay.sh for the certificate and [fit checks](fit.py). Results (`results.txt`) include the vectors and residuals. Run the same Python environment on nearby.py to redo the longer multistart search. Inputs must already be accurate band projectors. Preparation, time-window leakage and measurement error should be included in the error budget before applying these tests.
