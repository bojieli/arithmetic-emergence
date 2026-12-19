# Does arithmetic force the inverse-square refinement law?

**Answer.** A faithful twofold refinement of period 12 forces period 48, once a coarse edge is required to become two parallel fine edges. For a fivefold refinement, periods 12, 60 and 300 all preserve the arithmetic of paths. Over **every** integer refinement, coherence plus any one of three additional assumptions forces the exact law. They are preservation of the first central harmonic, monotone period with resolution, or existence of a common normalized-period limit. The distinction between one refinement, a nested sequence and the full divisibility diagram matters.

## The question as an embedding problem

Use graph states $(x,y,w,z)$ with integer base coordinates and a central residue modulo $p\ge2$. In chronological order the group product adds base coordinates and sends the final coordinate to $z+z'+xy'$. The unit generators X,Y,W are the three base increments at zero, and $Z=XYX^{-1}Y^{-1}$ adds a central unit. Fix a positive integer refinement factor r. Require X,Y,W to be replaced by r consecutive corresponding fine steps at spacing $h/r$. This is a marked group embedding test. It need not preserve shortest paths, wave kernels or the energy of an interpolated field.

### One-step classification

A generator-preserving block substitution into period q has only one possible value on the center, since the fine rectangle has area $r^2$. The proposed homomorphism is

$$
F_r(x,y,w,z)=(rx,ry,rw,r^2z\bmod q).
$$

Substitution in the product shows that the cocycle scales by precisely $r^2$. Well-definedness requires and suffices that $q\mid pr^2$. The base coordinates map injectively. The central image has order $q/\gcd(q,r^2)$, so faithfulness is equivalent to

$$
q/\gcd(q,r^2)=p
\quad\Longleftrightarrow\quad
q=pr^2/t,\quad t\mid r^2,\quad \gcd(t,p)=1.
$$

Here t counts the full fine-center turns made by the image of p successive coarse unit commutators. One-to-one **on the p sampled residues** does not imply a single turn. The largest admissible q corresponds to t = 1. Demanding that the entire lifted coarse period traverse the fine period just once is an additional choice.

The first fine character $z\mapsto\exp(2πiz/q)$ pulled back to the coarse center is its t-th character. Agreement with the marked positive first character requires $t\equiv1\pmod p$, which can still alias. This compares phase on center elements, not the whole spatial waveform.

|p|r|All faithful q|Also preserving first character|
|---:|---:|---|---|
|12|2|48|48|
|12|3|108|108|
|12|5|12, 60, 300|12, 300|
|12|10|48, 240, 1,200|48, 1,200|
|12|13|12, 156, 2,028|12, 156, 2,028|

If all primes dividing r already divide p, t must be one. Conversely a prime dividing r but absent from p can be used as t, so the classification is sharp. For fixed p = 12, an indefinitely repeated fivefold sequence with p unchanged even preserves the first character since $25\equiv1\pmod{12}$. It cannot preserve the intended first-harmonic identification along every possible integer subdivision.

**What is preserved?** The commutator multiplies horizontal labels, so a coarse rectangle a by b becomes a fine rectangle ra by rb with central value $r^2ab$. The central additive group embeds. The induced map on residues does not in general preserve an independently imposed ordinary ring product. For instance at 12 to 48 it sends the unit to 4, while $4^2=16$ modulo 48. Requiring a unital ring homomorphism between residue rings would require q to divide p, hence q = p under faithfulness. That condition would test a different notion of refinement.

## A global rigidity theorem

Let P(n) be the period at spacing $h_0/n$, with $P(1)=p$. Assume a single period for each positive integer n and faithful block embeddings for all $n\to nr$. Composition agrees automatically by multiplication of scales. Put

$$
T(n)=pn^2/P(n).
$$

Each T is a positive integer and $T(n)\mid T(nr)$ since their ratio is the one-step t. Pick any prime ℓ dividing p. Along $M=ℓ^j$, the one-step classification forces $P(M)=pM^2$. It also forces $P(nM)=P(n)M^2$ for every n, since p divides P(n). Thus $T(nM)=T(n)$.

Any **one** of the following conditions forces $T(n)=1$ for every n.

1. **All block embeddings preserve the positive first character.** The step from M to Mn has t equal to T(n), hence $T(n)\equiv1\pmod{pM^2}$ for arbitrarily large M. A fixed positive integer with this property equals one. Even allowing either sign at every step gives the same conclusion.
2. **P is nondecreasing in ordinary numerical order.** If $T(n)\ge2$, take the least multiple b of n at or above M. Then $T(b)\ge2$ and $P(b)\le p(M+n)^2/2<pM^2=P(M)$ for sufficiently large M, a contradiction. Mere monotonicity under divisibility already holds and is insufficient.
3. **The limit of $P(n)/n^2$ exists along all positive integers.** Along M the ratio is p, and along nM it is $p/T(n)$. Equality gives the claim. No nonzero target value needs to be specified.

For clarity, at p = 12 choose the alias $P(5)=12$. The path through 5 to 10 must give 48 by faithful doubling. The path through 2 first gives 48, and preserving the first harmonic on the subsequent fivefold refinement forces 1,200, since none of the other divisors of 25 is 1 modulo 48. This small square of refinements detects the conflict.

**Coherence alone fails.** Let $P(n)=12(2^{v_2(n)}3^{v_3(n)})^2$, retaining only the factors of n supported on primes two and three. Every refinement is faithful. All composed words agree with direct refinement. Yet $P(5^j)=12$ while $P(2^j)=12\cdot4^j$. There is no common continuum scale. The area per cycle is $P(n)(h_0/n)^2=ph_0^2/T(n)$. Neither the initial value p nor the physical unit $h_0$ follows from the algebra.

## Controls that change the relations

**Additional central twist.** If a W step adds cx into z at the coarse scale and dx at the fine scale, compatibility additionally requires $q\mid r^2(c-d)$ by comparing the XW rectangle. Under faithfulness this is exactly $c\equiv d\pmod p$. Choosing a different integer representative of the twist at fine resolution can leave every coarse word unchanged.

**Reflection control.** Keep the same X,Y,W labels and the same unit XY residue. Change X to reflect z, Y to subtract x parity and W to leave z alone. The state has normal form $Y^y W^w Z^{(-1)^x z} X^x$. More explicitly, X acts on the abelian subgroup generated by Y, W, Z via $Y\mapsto ZY$, $W\mapsto W$, $Z\mapsto Z^{-1}$, an involution. Thus the residue subgroup is normal and is noncentral for $p>2$. For a rectangle of sides a,b starting at the origin the residue increment is $b(a\bmod2)$ as calculated by reversing the X reflections. For even r the block commutator vanishes, so no faithful refinement exists. For odd r, the candidate coordinate formula uses rz instead of $r^2z$, and is compatible with X because r reflections equal one, and with Y because rx and x have equal parity. Faithfulness is exactly $q/\gcd(q,r)=p$. Thus the maximal odd-scale law is linear, and a tower including doubling is impossible. This tests the role of centrality and the precise product relation.

## Computational verification

Run python3 run.py. For both the central model and the reflection control, the script walks actual generator words, computes the unit block rectangle and follows its orbit. It checks all 59,072 choices with $2\le p\le14$, $2\le r\le9$, $1\le q\le pr^2$ in the two families. The search range covers all possible faithful targets by the order bound. It also checks 7,578 marked edge substitutions and 14,904 central twist comparisons. The direct versus composed test uses 420 seeded word trials across both the quadratic tower and the coherent counterfamily. There are 3,981 feasible single-step cases for periods 2 through 16 and factors 2 through 50, including 919 nontrivial aliases preserving the first harmonic that fail the larger refinement square. These are exact integer consistency tests. The proofs extend beyond those ranges. No laboratory measurement, metric convergence or dynamical selection principle is assumed.
