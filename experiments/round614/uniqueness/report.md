# R614 — What identifies the finite group?

**The R600 measurement rules out all Abelian groups but does not identify the native group.** The non-Abelian group of order 125 and exponent 25 can reproduce the complete spectrum and every lightest-pair response strength. No relabeling of the native graph gives that regular action. More information can settle the question. Under the regular scalar hypothesis, one unordered row of the lightest projector identifies the isomorphism class on 125 sites. On 625 sites one unordered row of *pairs* of entries of the first two projectors suffices.

The hypotheses here are exact data, one real scalar per site, a real symmetric homogeneous convolution on a finite group acting regularly, and native band ranks. The interaction when used is the original pointwise law with calibrated kinetic terms. We allow arbitrary signed couplings and spectral projectors. A Hermitian operator preserving all real fields is real symmetric. A genuinely complex scalar with an independent imaginary part requires separate rank and response assumptions.

## Explicit imitation of low-band mixing

Represent the native group by (x,y,z) modulo five with product adding xy′ to the central coordinate. For the other group add also the carry ⌊(x+x′)/5⌋ in z, using representatives 0,…,4. This is associative by the carry identity. The X generator has X⁵=Z and the Y generator has order five. The commutator is unchanged. Extend both groups by an independent W cycle for 625.

On a central frequency c represented in −2,…,2 define U by multiplication by exp(2πi c x/25). This is real orthogonal on real fields since opposite frequencies have conjugate phases. It fixes constants. Let R=UMUᵀ. Left translation on functions by the carry group intertwines with native translation via U up to a phase depending on c and the translating x component. Indeed the phase discontinuity across x=5 cancels the carry. Since M preserves c, R commutes with all carry-group left translations. This gives a signed PSD isospectral comparator with the full neutral action unchanged.

For |c+d|≤2 the map U preserves multiplication of a c wave with a d wave. The lightest band has charges ±1, so every product of two lightest waves is intertwined exactly. All T₁₁ⱼ of [R600](../../round600/abelian/report.md) coincide, including its irrational T₁₁₂. Even the complete bilinear force map on these inputs coincides after orthogonal matching. This works on 125 and 625 sites. With charges 1 and 2 the sum wraps, leaving an extra phase exp(2πix/5). For this particular comparator the next mixed strength distinguishes the laws.

| Both cell sizes | Native | Carry comparator |
|---|---:|---:|
| T₁₁₂ | 51.540159 | 51.540159 |
| T₁₂₂ | 30.468466 | 18.765769 |

The numerical maximum error over all T₁₁ⱼ was 4.2×10⁻¹³. These checks do not prove that T₁₂₂ rejects every possible carry-group convolution.

## Full matrices and labeled low bands

A regular group of order 125 or 625 preserving the full matrix is a subgroup of the respective graph automorphism group. On the degree-four 125 graph any element of order five fixing a vertex fixes every neighbor, hence every vertex by connectivity. Thus a vertex stabilizer has order prime to five. For 625 the stabilizer has order 16 by [R442](../../round442/review/report.md). In both cases the native left action is a Sylow 5-subgroup. All regular groups of that order are conjugate to it. In fact the native signed planar symmetries and interchange give eight distinct stabilizer elements on 125, and R442 gives the full 16 on 625. Uniqueness up to conjugacy suffices here.

Write Kⱼ=N Pⱼ for the normalized projector matrix. On 125 the off-diagonal K₁ entries above 6 are exactly the four neighbors, at 7.41612 versus at most 4.21332 elsewhere. The integer interval check counts the entries above threshold. The eigenvalue equation and symmetry force the four neighbors to equal 10(1−2λ₁). On 625 identical entries of value 10 in K₁ identify W fibers and the same threshold recovers the quotient graph. Across two fibers K₂ is a constant plus 2cos(2πΔw/5), since the second band adds precisely the two W first harmonics. Maxima align corresponding w labels across fibers, and the largest off-diagonal within each fiber recovers its W cycle. Thus these labeled projector matrices already recover the entire graph.

## One unordered row on 125 sites

The remainder uses substantially less labeling. Assume only the multiset of all values at one source o of K₁(o,g), with ranks and normalization specified. It can in principle be measured by a linear spectral preparation and an array of individually calibrated detectors. The channels may be permuted freely.

**Representation restriction.** The neighbor value 10(1−2λ₁) has degree four over the rationals by the radical argument of R600. If the rank-ten eigenspace consisted of one-dimensional characters, each row entry would lie in the real cyclotomic field of 125th roots, of degree 50. Four does not divide 50. The same reasoning uses degree 250 for 625th roots. Hence a nonlinear irreducible representation occurs. Irreducible complex dimensions of a 5-group are powers of five. A nontrivial irreducible cannot be self-conjugate since a nontrivial central scalar in its image has odd order. Real rank ten therefore means one five-dimensional irreducible and its conjugate.

Projecting the site vector and normalizing its two conjugate components gives a unit vector v and irreducible ρ with

    K₁(o,g)/10 = Re q(g),       q(g)=⟨v,ρ(g)v⟩.

The native normalized value one occurs only at identity, so any matching representation on 125 is faithful. A non-Abelian group of order 125 has center of order five, elementary Abelian quotient of order 25, and nontrivial central commutator. Fifth powers define a linear map from the quotient into the center by the class-two power formula. If this map vanishes a pair of generators gives the native presentation. Otherwise choose generators x,y with x⁵ nontrivial, y⁵=1 and [x,y] generating the center. This gives the carry group up to choices of generators. Thus only this last case needs excluding.

**Central cosets.** Write ζ=exp(2πi/5). Rechoose the central generator to act by ζ. Each noncentral coset contributes the five values Re(q ζʲ). After removing the known five center samples, [hist.py](hist.py) checks all pairs of possible real entries for j=0,1, which determine the complex number. Requiring the other three entries to occur leaves only 25 choices up to the rounding bounds. They are of the form d ζᵏ with the following signed representatives and counts. Conjugate cosets count once together.

| d rounded | number of inverse pairs |
|---:|---:|
| .74161200 | 2 |
| .42133153 | 2 |
| −.48121479 | 2 |
| .14063069 | 4 |
| .03700989 | 2 |

**Order-25 test.** Choose the generator y so that in an eigenbasis ρ(y)eⱼ=ζʲ eⱼ and ρ(x)eⱼ=ηeⱼ₊₁. The central commutator cycles all five y eigenvalues, and rephasing the eigenlines makes η constant. Here η⁵ is a nontrivial fifth root. Changing lifts of x and y by central factors lets both q(x) and q(y) have phase index k=0 in the table. Such a change of y just reindexes the eigenlines. The inverse discrete Fourier transforms of q(yᵇ) and q(xyᵇ) must give

    pⱼ=|vⱼ|²,        Rⱼ=η vⱼ conjugate(vⱼ₊₁).
    |Rⱼ|²=pⱼpⱼ₊₁,       ∏ Rⱼ=η⁵ ∏ pⱼ.

The first line of data needs two representatives and the phase of q(y²), with the rest set by conjugacy. The five xyᵇ cosets are distinct even up to inversion and separate from y and y². The table bounds their counts. Before checking phases, Parseval gives Σ_b |q(xyᵇ)|²=5Σ pⱼpⱼ₊₁. After this pruning, 787,500 assignments were tested. Only 30 survive the magnitude identities. Every one excludes all four nontrivial values of η⁵ by the product identity, with the smallest separation exceeding 8,775 times its rounding bound. This excludes any exponent-25 realization of the row.

**Arithmetic of the certificate.** The script imports the outward intervals for native K₁ from R600 and uses scale S=10⁸. Every rounded real entry differs by at most 1/S. Pair inversion has denominator sin(2π/5)>.95. The code allows 10/S when matching the other three samples. It verifies each possible pair agrees within 2/S per rounded coordinate with one tabulated phase choice. Thus the complex coefficient differs by less than 10/S. Distinct bins differ by over 100/S. Real and imaginary Fourier summands using the tabulated values are rounded to 1/S, giving total complex transform error below 25/S. With magnitudes at most one this places Parseval error below 2500/S and the individual squared-magnitude tests below 150/S. Products use integer arithmetic and the error bound ∏(rⱼ+25)−∏rⱼ where rⱼ upper-bounds each computed scaled modulus. The last test also includes cosine rounding. Printed separation ratios use floating point only after the strict integer comparisons. These margins certify exact matching against the known native histogram. They are not a practical noise tolerance estimate.

## Extending the unordered test to 625 sites

Require the unordered list of **paired** entries (K₁(o,g),K₂(o,g)). The first column alone repeats the 125 multiset fivefold. The representation argument gives the same five-dimensional ρ, and now the stabilizer of v has order five because Re q=1 exactly five times. No q vanishes, since every native real part has absolute value greater than .01 as checked by the interval script.

This stabilizer is the kernel. To see it, work in the irreducible image, a non-Abelian 5-group of order at most 625 and nilpotency class at most three. Choose a noncentral element u central modulo the center. Its commutator with some y is a nontrivial scalar. The determinant forces this scalar to be a fifth root, so u has five distinct eigenlines cyclically permuted by y. Any h fixing v commutes with u, since otherwise conjugating u by h multiplies q(u) by a nontrivial scalar, impossible. Thus h is diagonal on these lines and has order dividing five. Its entries are ζ raised to a function of the cyclic line index. Commuting three times with y gives the identity by class at most three, so the third cyclic difference of that function vanishes. Over the field of five it is a polynomial of degree at most two, by successive finite differences. Unless h acts trivially, v is supported on at most two lines, the roots of that polynomial. Some cyclic shift then has disjoint support, contradicting q(yᵏ)≠0. This proves the claim.

The kernel H of order five is central, since a 5-group acts trivially by conjugation on a cyclic group of order five. On G/H the normalized first row gives exactly the preceding 125-site test, hence G/H is the native Heisenberg group. K₁ alone cannot see an extension. A non-split extension realizing the quotient is obtained by lifting x to order 25, keeping y,z of order five, and adding xy′ modulo five to z. Its kernel over the native quotient is generated by x⁵. The first projector can be pulled back from the quotient. Even the entire spectrum can be retained by the same carry construction, this time adding the carry into the W coordinate and using U with W frequency in place of c. The first band has W frequency zero and is fixed by U.

On H the paired second row has values 14+2cos(2πj/5) in some order. Their mean 14 is the dimension of H-fixed vectors in the second band, by averaging the normalized projector on H and transitivity. Thus its other two dimensions form a conjugate pair of one-dimensional characters χ,χ̄ nontrivial on H. For any g, the K₂ entries on gH differ only through 2Re(χ(g)ζʲ). All native K₂ entries lie in ℚ(√5) by the rational resolvent at λ₂. If χ has order at least 25 choose g with χ(g)=exp(2πi/25). Differences between the resulting five cosines cannot all be in ℚ(√5). The automorphism raising the 25th root to its sixth power fixes ζ and cyclically shifts the list. If all differences were fixed, the list would change by a constant, necessarily zero by its sum, impossible. Thus χ has order five. Its kernel splits off H as a direct factor and maps isomorphically onto G/H, giving precisely the native H₅×ℤ₅.

## Boundaries and replay

This identifies the group **within the regular action hypothesis**. It does not reconstruct arbitrary couplings from the histogram. A label-blind detector that sees only a sum over sites does not have this information. The low-order tensor counterexample and the row theorem concern different observables.

Run sh replay.sh. [test.py](test.py) verifies both carry comparators and computes the projector and mixing checks. [hist.py](hist.py) gives the bounded finite search. results.txt (`results.txt`) records both. The scripts use R600 for common native graph and radical code.
