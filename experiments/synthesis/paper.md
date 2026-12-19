---
title: When does a physical record become a number?
subtitle: A criterion for reusing a product, with an exact classification for reversible shear circuits
lang: en
---

# The question that changes the answer

Imagine a sealed device with two input ports and one output port. Feed in 3 and 4. It returns a device encoding 12. Now disconnect both inputs and hand the output alone to a second copy of the device, together with 5. **Can it produce 60 without anyone reading 12, replaying the original pulse counts, or building a new circuit for that answer?**

Both inputs must be allowed to vary. If 5 were a known constant, five additions would suffice. This is a stronger test than fitting a multiplication table. In the reversible shear experiment from the preceding study, the first calculation works. In its original gate set the second one is impossible for arbitrary opaque inputs encoded in the output format. A fixed change in available connections makes arbitrary nesting possible. The proof below classifies exactly which changes work within a specified model.

**Thesis.** A number can be treated as a class of physical preparations interchangeable under a specified set of future uses. A history can encode an integer, a device can report it, and a channel can transport its expectation. None by itself establishes that the output is a reusable operand. The unifying issue is preservation of distinctions needed by future operations.

This is a mathematical study of models, not a claim that the universe implements any of them. The results combine standard ideas about congruences, elementary matrices and finite rings. The classification below is derived here, with no claim of priority. Numerical tests use synthetic finite systems. They are not independent physical observations or a substitute for the proofs.

# 1. The right equivalence depends on what one can do next

Take a class of preparations or processes P, an observation o, and a set of physically allowed ways to insert a sample into a larger experiment. Call such an experiment a context K. Include doing nothing and close the set under nesting. For the moment consider deterministic observations. Define

$$
x\sim y \quad\Longleftrightarrow\quad o(K[x])=o(K[y])\quad\text{for every allowed }K.
$$

The statistical version compares complete outcome distributions at the same preparation budget. The contexts must include joint experiments if they are to justify replacing items inside joint experiments. An externally randomized side channel or a time stamp changes the interface.

**Substitution lemma.** This is the coarsest equivalence preserving observations that allows substitution into every context. For if $x\sim y$, then $K[x]\sim K[y]$ by testing every further context L and using closure under $L\circ K$. Conversely, any equivalence that is stable under substitution and preserves o must identify only pairs that pass all these tests. For operations with several inputs, replace one input at a time.

This is the idea behind the [syntactic congruence of a process monoid](https://www.cmi.ac.in/~kumar/words/lecture01a.pdf). A process may be tested with a preparation before it and a probe after it. A state already prepared has only future probes. Confusing these two experimental roles changes the answer.

A proposed coordinate q has a valid deterministic update under T exactly when $q(x)=q(y)$ implies $q(Tx)=q(Ty)$. This is the test that a partition gives a well-defined quotient. A one-time readout can be too coarse. A full microscopic description can be much finer than necessary. The equivalence above finds the minimum information that suffices for the chosen uses. A distance tolerance by itself is generally not transitive, so the exact theorem should not be applied directly to noisy threshold decisions.

## Where the earlier results fit

|Question|Example from the archived experiments|Missing requirement|
|---|---|---|
|Can I label a state by an integer?|Seven-site phase ring with seven winding values|A label must predict future observations under the allowed operations|
|Can I see the correct expectation?|Smooth quantum pump after three cycles, mean 3 and target probability 0.06847|A single output must be recoverable at the required error rate|
|Can I infer the mean from the most likely answer?|Finite-range static lattice with one-step probability 0.99739 and mean zero|Rare large errors matter to the chosen cost|
|Can I infer the mechanism from the multiplication table?|Continuous area and lattice winding agree on all 81 aligned input pairs|Discriminating controls must change the proposed mechanisms differently|
|Can I feed the result back?|A two-shear commutator computes a product of two pulse counts|An operation must accept the same kind of object it outputs|

These are different failures of inference. Only the last two sections of this note address exact reusable computation. They do not equate a probability distribution with a physical operation.

**Rechecking the phase example.** Start with one color for each measured winding. Repeatedly refine each color by the colors reached under every primitive intervention, stopping when the partition no longer changes. For the seven-site ring and repeated application of its unit twist the counts are 7, 22, 54, 108, 180, 246. The 117,649 microscopic states thus reduce to 246 predictively distinct states, not seven. The new calculation uses modular gradients constrained to close around the circle. It matches the earlier independent phase-coordinate enumeration. These numbers depend on allowing the unit twist and the winding observation; they do not count universal physical degrees of freedom.

# 2. Why a successor can specify arithmetic without implementing it

Let the possible tally histories be $e,S,S^2,\ldots$ with concatenation. If two histories are indistinguishable under all prefix and suffix contexts, then their equivalence classes form a monoid. Write $[n]$ for the class of n successive steps.

**Arithmetic on histories.** Concatenation gives $[a]+[b]=[a+b]$. The replacement rule “substitute a copy of the second history for every step of the first” gives $[a][b]=[ab]$. This is well-defined on any additive congruence of the nonnegative integers. If $a\sim a'$, adding b copies gives $ab\sim a'b$; then use the same argument for the second operand. Thus numerical multiplication always exists as an abstract operation on a tally quotient, even if the device cannot perform substitution. This separation is the central logical gap.

The forward orbit is either a ray or a finite prefix and a cycle. Indeed the first repeated class forces every later class to repeat with that period. With a reversible successor and an invariant domain allowing inverse probes, any finite repeat extends back to zero, leaving a cyclic counter. An infinite reversible counter generated in both directions gives the integers. These statements are about singly generated orbits; other unreachable states may exist.

**Calibration.** If an addition law, a zero, and a chosen unit u generate the tally, the product is fixed by zero absorption, distributivity and $u\cdot u=u$. Expanding two sums of units proves uniqueness. Choosing a different generator can change the answer on fixed underlying states. In a cyclic additive group of order q with unit r coprime to q, the product in the original coordinates is $x\star y=r^{-1}xy\pmod q$. Consequently the additive structure alone does not single out a numerical one.

**Implementation criterion.** Given a physical encoding C, ask for a *single* allowed circuit W such that, for every a,b,

$$
W(C(a),C(b))\sim C(ab).
$$

The output must be of the same type, with the same allowed future uses. The controller must not use the operand labels to select a circuit. If witnesses for zero, one, addition and multiplication exist, substitution proves correctness of all finite arithmetic expressions by structural induction, subject to available resources. Conversely, if all expressions can be implemented with such an interface, the elementary expressions supply these witnesses. This criterion says precisely what must be built. The next result decides when it can be built without a search over every circuit length.

# 3. The simplest obstruction, and an exact memory count

Work over $R=\mathbb Z/q\mathbb Z$ with $q\ge2$. Let $E_{ij}(s)=I+s e_i e_j^T$ for distinct i,j. These are invertible elementary shears. Column vectors are used. Products act rightmost first, and $[A,B]=ABA^{-1}B^{-1}$. The two controls are $X=E_{12}(1)$ and $Y=E_{23}(1)$. The common output format is $C(t)=E_{13}(t)$.

$$
C(a)C(b)=C(a+b),\qquad [X^a,Y^b]=C(ab).
$$

Here the signs correspond to the stated commutator convention. Reading the earlier experiment in chronological order also gives the positive sign. The calculation is the [elementary matrix relation in Weibel, K-book III, §1](https://sites.math.rutgers.edu/~weibel/Kbook/Kbook.III.pdf). The second identity takes operands in two different channels X and Y. If we receive C(a) and C(b) alone, both commute with every available gate. Any fixed word in them, their inverses and the original controls reduces to $K C(ra+sb)$ for a fixed K and integers r,s. If its output is always a code, K is itself a code by setting both inputs to zero. No affine function equals ab for every pair. Test just (0,0), (0,1), (1,0), (1,1).

**A distinction worth keeping.** One can still read a classical output, reconstruct unary words in the two channels, and start again. That procedure uses a decoder, count-controlled replay and a clock. The obstruction refers to the smaller interface that forbids that conversion. A reusable map, its description, a single output point and a quantum state are different resources. Here a reversible device may be called repeatedly in either direction; there is no assumption of cloning an unknown quantum state.

## How many distinctions does the same apparatus need?

With z fixed to 1 the possible process transformations are

$$
g_{a,b,c}(x,y)=(x+ay+c,y+b).
$$

There are $q^3$ such transformations, generated by X and Y, including all constant translations in x. Consider starting at (0,0) and a sensor reporting just the bit “is x zero?”

* At one instant there are two possible readings.
* With arbitrary future gates there are exactly $q^2$ distinguishable endpoint states. Different x values are separated by a suitable x translation followed by the bit test. If x agrees and y differs, apply X first.
* With arbitrary preparations before the process and probes after it there are exactly $q^3$ process classes. Distinct b or c are exposed at the origin. If only a differs, prepare y=1 and the x results differ. The preceding bit tests finish the separation.

These are exact minimal deterministic state counts for these interfaces, not thermodynamic entropy estimates. For q=7, refinement gives 2 → 4 → 8 → 22 → 47 → 49 with future probes, and 2 → 8 → 44 → 258 → 342 → 343 with probes on both sides. The device did not change. The allowed question changed. This calculation is on the original shear subgroup. For the later enlarged linear gate set we require equality of maps on all register states.

# 4. A routing theorem for reusable multiplication

### Model and claim

Let $d\ge3$ and $R=\mathbb Z/q\mathbb Z$, $q\ge2$. Provide all upper unitriangular constants, generated already by the adjacent unit shears and their inverses. Also provide a finite list of invertible linear maps $P_1,\ldots,P_s$ and their inverses. Let G be the resulting group. The data port is the reversible gate $C(a)=E_{1d}(a)$. The circuit may compose, invert and reuse gates arbitrarily many but finitely many times, with a program fixed for that hardware. It may not branch on measured inputs or open their encodings. All input and output maps act on the same d coordinates. Correctness means equality on all vectors. This can be tested on the d standard basis vectors.

**Theorem.** The following conditions are equivalent.

1. Some fixed word in G and the two opaque inputs C(a), C(b) returns C(ab) for every a,b.
2. For every prime p dividing q and every cut after coordinate k, $1\le k<d$, some available constant has a nonzero entry modulo p in rows greater than k and columns at most k.
3. For each such p, the reduced action has no nonzero proper invariant subspace over the field with p elements.
4. G contains all elementary shears $E_{ij}(t)$ for all distinct i,j and all t in R.

In graph language, draw an arrow from j to i if a constant has a nonzero entry in row i, column j modulo p. Check each prime separately. Upper shears already provide every arrow from higher to lower index. Condition 2 says influence can travel all the way back up the index list from 1 to d. It does not require that one gate work at every prime.

### Necessity and irreducibility

If some cut fails modulo p, all constants preserve the span of the first k coordinates. They and their inverses are block upper triangular. The inputs lie in the group of matrices with identity diagonal blocks and an arbitrary upper-right block. That group is abelian and normal in the block upper triangular group. In a product the two diagonal blocks are independent of a,b, and the upper-right block is affine in a,b. This follows immediately from the block multiplication rule $A B'+B D'$ for the upper-right block. Inversion preserves this property, or expand inverses of words into reversed products. Reduction of a purported multiplier modulo p gives the impossible affine product from Section 3. Thus 1 implies 2.

An invariant nonzero subspace for all upper shears must be a coordinate prefix. Choose a vector whose last nonzero coordinate k is maximal among the subspace. Subtracting that vector from its transforms by $E_{ik}(1)$ gives multiples of every earlier basis vector. Subtraction then isolates the kth vector as well. Conversely any invariant prefix gives a failed cut. This proves 2 equivalent to 3.

### Sufficiency and a circuit construction

Work first over a prime power $r=p^e$ dividing q exactly. By irreducibility, the span modulo p of the orbit of $e_1$ is the whole space. In fact, take the span of words of length at most j applied to $e_1$. If a layer stops growing it is invariant; starting in dimension one, the span is full by layer $d-1$. Hence a word W sends $e_1$ to a vector with last entry c nonzero modulo p. That entry is a unit modulo r. Upper row additions can clear every other entry in that column modulo r. Call the resulting matrix B, so $B e_1=c e_d$ over this component.

For $j<d$ let $v^T=t c^{-1}e_j^T B$. Its first entry vanishes. Thus $I+e_1v^T$ uses only upper shears. Direct conjugation gives

$$
B(I+e_1v^T)B^{-1}=I+t e_d e_j^T=E_{dj}(t).
$$

Other lower shears follow from $[E_{id}(1),E_{dj}(t)]=E_{ij}(t)$ for distinct indices. To act on just this prime-power component, lift the entries of v to be zero in every other component using the [Chinese remainder theorem](https://math.mit.edu/~setia/6310fa18.pdf#page=36). Equivalently multiply by $h=(q/r)((q/r)^{-1}\bmod r)$, equal to 1 modulo r and 0 on the other factors. Conjugating an identity on another component leaves it the identity. Combine the independently compiled components. This proves 3 implies 4.

From 4 construct two signed interchanges

$$
F=E_{2d}(1)E_{d2}(-1)E_{2d}(1),\qquad
J=E_{21}(1)E_{12}(-1)E_{21}(1).
$$

F carries $e_d$ to $e_2$ and fixes $e_1$. J carries $e_1$ to $e_2$ and fixes $e_d$. They are orthogonal signed permutations. Consequently

$$
\boxed{[F C(a)F^{-1},\ J C(b)J^{-1}]=[E_{12}(a),E_{2d}(b)]=C(ab).}
$$

The program makes four calls to input gates counting inverse calls, after fixed routing. It also works at characteristic two. This proves 4 implies 1. The program may grow when expanded as a tree of nested calls. Four calls per multiplication is not an efficiency claim for arbitrarily deep expressions.

### Quantitative obstruction and special cases

If a cut fails at p, even a randomized choice of input-independent words cannot have uniform-average exact success greater than $(2p-1)/p^2$ for uniform independent inputs modulo q. Correct output implies that its (1,d) entry agrees modulo p. The test $ab=ra+sb+t$ is $(a-s)(b-r)=t+rs$ and has either $p-1$ or $2p-1$ solutions. Mixing words cannot improve the maximum. The bound is sharp in the completely blocked field case because constant zero suffices for the larger count. It is an upper bound for general composites; it need not be tight jointly at multiple primes.

For dimension three with one extra invertible P, both cuts pass exactly when

$$
\gcd(q,P_{31},P_{32}P_{21})=1.
$$

If the direct return entry vanishes modulo p but both intermediate entries are nonzero, $P^2$ supplies a usable return. With q=6 the two extra gates $E_{31}(2)$ and $E_{31}(3)$ together work; each alone fails. The arithmetic cost of a missing connection depends on the primes in the register. This is a consequence of having chosen a modular register. It does not derive the primes from an unstructured vacuum.

**Beyond finite arithmetic.** With explicit signed interchanges, the displayed word is integral and works over the integers too. The same matrices act on the real torus, where the encoded coefficient can be read as an action on a fundamental winding. A single torus point need not distinguish the coefficient. Modular obstructions remain necessary for integral words by reduction. For fixed integral controls, Appendix A proves that passing all prime tests suffices for one uniform word. A torus automorphism with nontrivial action on first homology is not homotopic to the identity. A continuous flow on that same torus beginning at the identity cannot implement such a gate by waiting. Discrete switches, enlarged states, or a different physical realization are additional assumptions.

# 5. What really distinguishes the two architectures?

The graph test has a coordinate-free meaning. Let c be the unit operation. Take all the ways the hardware can surround c with a known change of context and its inverse. They generate the **normal closure** N of c in the available group. Its abelianization discards every commutator, retaining only independent additive contributions.

**Obstruction.** A reusable multiplier forces N to be perfect, meaning generated by its own commutators. Move constants to the end of a putative multiplier word. They cancel on the zero-zero input. After passing to the abelianization the effects of the two operands simply add. Because the product must vanish when either operand is zero, both effects vanish separately. At the unit-unit input the image of c therefore vanishes too. Its conjugates generate N, proving the claim. For the shear hardware a blocked cut would leave a nontrivial abelian image of N, so perfectness is also sufficient there.

This gives a practical explanation. In the original device a completed result could be shifted or undone, but all its subsequent contributions were independent of the other completed result. Routing lets two copies act in different directions. Their failure to commute supplies exactly the interaction term. The graph test, the invariant-subspace test, the group test and the existence of a reusable circuit describe the same boundary in this model.

**A warning about generalization.** Perfectness alone does not suffice in general groups. In the group of determinant-one two-by-two matrices modulo 5 take $c=-E_{12}(1)$. It has order ten and $c^5=-I$ is nontrivial central. Exhaustive closure in boundary.py verifies that c normally generates the full 120-element group and its derived subgroup also has order 120. Yet changing a from 0 to 5 changes any fixed word by a central factor independent of b. The requested change $c^{5b}$ depends on b. Therefore multiplication fails. This is a useful test for hidden assumptions in broader claims about emergence. Related research on [word maps with constants](https://onlinelibrary.wiley.com/doi/full/10.1002/mana.202300152) addresses a stronger question about representing all functions. Here we ask for one specified operation on a cyclic input code.

## The physical role of topology

For a torus, an integer matrix acts on winding vectors. A continuous map from the d-torus to itself lifts on the universal cover to a map f of real d-space with $f(x+n)-f(x)=A n$ for integer n. Indeed the difference is a continuous integer vector and hence independent of x; composition of deck translations makes it additive in n. Interpolating f to $x\mapsto Ax$ keeps this property throughout, so the two maps are homotopic. Conversely a homotopy preserves A. This follows from the lifting property for covers, as in [Hatcher, Chapter 1](https://pi.math.cornell.edu/~hatcher/AT/ATchapters.html).

Thus a coordinate-free experiment can track the image of a set of independent loops. The matrix of windings composes under operations. Its determinant describes oriented volume on the top-dimensional class, whereas its individual entries record how one cycle is carried into another. In the present shear code every C(a) has determinant one, including the zero code. A detector measuring only degree cannot distinguish any operands. Measuring the first coordinate of the image of the last basis loop gives a. Testing under changes of context asks for the whole induced action. This is why degree works for a circle, yet loses the entire answer in this torus example.

If physical gates are considered equal only up to their action on winding, homogeneous deformations preserving that action do not change the topological result. This statement makes no guarantee about finite sampling, signal zeros or a raw microscopic readout. If one only allows continuous time evolution of self-maps from the identity, A remains the identity. Then the proposed discrete shear controls are unavailable. Nothing here derives the controls from the source-free Maxwell field in the original [Poincaré sphere preprint](https://zenodo.org/records/24616012).

# 6. How well can a blocked machine imitate multiplication?

Here is an exact best-case success rate even when a cut is blocked only modulo p and permits extra interactions at higher digits. Use independent uniform inputs modulo q and demand the whole output transformation be correct. Let B be the set of prime powers $p^e$ exactly dividing q for which the cut test fails modulo p. Then the optimal probability over all fixed words is

$$
\boxed{P_{\max}=\prod_{p^e\in B}\frac{1+e(1-1/p)}{p^e}.}
$$

The empty product is one. This includes random choice of a word independent of the operands. It excludes measurement-dependent routing and postselection.

**Proof.** In a blocked component, expand inverses by reversing words. Every entry is a polynomial in the inputs because an inverse input shear changes only its sign. The (1,d) residual $f(x,y)=xy-W_{1d}(x,y)$ is *formally* xy plus affine terms modulo p, by the block argument in Section 4. Agreement as functions alone would be insufficient for the lifting argument.

Put $M_e=p^e+e(p-1)p^{e-1}$ for positive e and $M_0=1$. Modulo p, translate variables to reduce to $xy=h$. For nonzero h there are $p-1$ regular roots. For zero h there are $2p-2$ regular roots and one singular root. A regular root has exactly p lifts per next digit because the first-order correction is one nonzero linear equation in two variables.

At a singular residue z, either there are no lifts to two digits, or $f(z+pZ)/p^2$ has integral coefficients and is again formally the product of the two components of Z plus affine terms modulo p. To see this, expand by the binomial theorem. The linear terms of f at z are divisible by p and its value is divisible by $p^2$. The degree-two part after scaling has only the mixed coefficient one modulo p. Higher terms vanish modulo p. This argument also covers p=2. At level e the singular branch therefore contributes at most $p^2 M_{e-2}$ because the last two scalar digits are free. Induction for $e\ge2$ gives

$$
(2p-2)p^{e-1}+p^2 M_{e-2}=M_e .
$$

The base case is $M_1=2p-1$. Exact output implies a residual root, so $M_e/p^{2e}$ bounds the component success. Uniform inputs have independent prime-power projections, and each component of a fixed word only sees its local projection. Multiply the bounds.

For equality, compile the signed interchanges of Section 4 on good components and the identity on all bad ones, using the same localized upper shears and conjugations. The commutator returns the true product on good components and zero elsewhere. Exactly $M_e$ pairs satisfy $xy=0$ modulo $p^e$, by summing $\gcd(x,p^e)$ over x. This attains the bound even for full gate equality. End of proof.

**Example.** Only adding $E_{31}(2)$ blocks p=2 but permits all odd primes. At q=15 a universal multiplier exists. At q=30 the best success is 3/4; at q=60 it is 1/2; at q=120 it is 5/16. Increasing the register size changes the arithmetic constraints. This predicts a performance difference even with no noise. It is not an estimate of an unknown physical error rate.

# 7. Can the structure be discovered without reading numerical labels?

A search over permutations was given three scrambled primitive actions on a randomly relabelled set of states. It did not receive coordinates, the modulus, an ordering of the primitives or the numerical target table. It did receive a **hypothesis class**: seek a cyclic gate code with a four-call commutator circuit. It also had full transition tables and access to inverse permutations. This is substantially more information than a lone passive time series.

1. Take commutators of ordered pairs of supplied gates. Retain nonidentity candidates c that commute with both members of the pair.
2. Explore all conjugates of c by the supplied gates, recording a route to each. This search is finite on finite permutations.
3. Seek conjugates A and B such that $[A,B]=c$ and both commute with c. These three identities imply $[A^a,B^b]=c^{ab}$ by moving each A past every B. They predict the entire multiplication law from relations at the unit.
4. Only after selecting the gates, grade all labelled input pairs and compose the result with a second operation. The search never uses the grading answers.

This identifies a representation of arithmetic. The search template embodies mathematical prior knowledge and does not derive the idea of multiplication from undifferentiated data. The four-call criterion is complete for each chosen cyclic generator, as proved in Appendix B. The initial generator search is restricted. Failure to find a generator does not in general imply that none exists.

**Results.** For q from 2 through 7 and all six choices of a coordinate permutation as the additional primitive, 18 of 36 systems yielded a reusable code. Exactly the two three-cycles and the interchange of coordinates 1 and 3 worked at each q. Multiple candidate choices survived. At q=7, switching the orientation of the unit produced two different unit gates. A separate search supplied the unit but no coordinate labels and checked every ordered input triple for every successful case, including a nested expression $(ab+a)c$. All 2,349 triples passed. In the unit-free search, 850 pair checks across candidate representations also passed, including nested use. These are deterministic algebraic checks, not independent statistical samples.

## Independent challenges

|Test|Evidence|What it does not establish|
|---|---|---|
|Compiler on 12,522 three-coordinate configurations|10,698 enabled, 1,824 blocked. All 112,374 product checks and the same number of nested checks passed on enabled examples|Large-modulus control lists were sampled, not exhaustive|
|Separate variable-dimension implementation|460 configurations, dimensions 3–6, including 271 enabled and 189 blocked. Return paths attaining length d−1 were exercised|Testing does not prove necessity|
|Finite group enumeration|All 32 subgroups containing the upper controls over the two smallest fields matched independent certificates|No direct enumeration of infinite groups|
|Integral word execution|Two explicit programs, 292 and 604 primitive symbols. Each tested on 121 small signed pairs and one pair exceeding 50 decimal digits|Gate count is not storage cost or runtime on physical hardware|
|Prime-power precision test|3,448 perturbed residual polynomials across eight moduli satisfied the derived root bound, including 2,048 exhaustive coefficient choices modulo 4|Only the induction establishes the bound for arbitrary word lengths|

For the integral two-gate example, the extra returns are 2 and 3; neither alone suffices. The compiler uses $-2(2^2)+3^2=1$ to build the missing unit operation. The program text is included in integral.json. Uppercase letters denote forward operations, lowercase inverse, A and B the opaque inputs. Matrix products in that file act rightmost first. Large powers of the unknown operands are not supplied for free.

# 8. The decisive physical test

The strongest contrast is between two devices that give the same table when directly driven by pulse counts. Use X and Y shears in both, and allow an interchange between the first and last coordinates in only one. Isolate the inputs after the first stage. Send two **unknown, callable output operations** to a fixed second stage. Require the result to implement the product on fresh probe states. For a numerical display that cannot supply a callable operation, the format assumption itself fails.

A clean initial platform is a reversible modular digital emulator with independently logged gates. Separate the controller from a verifier that may set basis states and measurement offsets. Blind both operands, randomize physical state encodings, and prohibit routing on input values, runtime, logs or hidden channels. The blocked model over q=7 has a maximum success of 13/49 on uniform inputs, whereas the ideal routed model has a universal four-input-call solution. Cycling all 49 pairs once for one frozen circuit avoids an independence assumption. More than 13 exact full-map successes in the blocked condition would falsify at least one of the gate, readout or isolation assumptions. A failure in the enabled arm can also reflect faulty implementation. Use the structural probes in Appendix C to distinguish them. No hardware trial has been conducted.

**What would count as physical emergence?** The missing evidence is that a candidate physical system, under independently motivated preparation, evolution and measurement rules, provides these interfaces without the experimenter decoding and re-encoding the answer. If only the history is observable, if conjugation is unavailable, or if the unit can be read but not reused, the stronger inference fails. Finite tests also cannot establish infinite capacity. The present result is a classification of a controlled model, not of the universe.

**Bottom line.** In this family, a reversible record becomes a reusable arithmetic operand when the available operations can redirect its effect so two independent contributions interact and return to the same code. That statement is stronger than agreement on a table, weaker than a theory of the origin of integers, and precise enough to refute.
