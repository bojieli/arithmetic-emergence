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


# Appendix A · One integral multiplier works at every precision

The finite-register classification has a stronger consequence for a **fixed** set of integral controls. If every prime passes the routing test, there is a single finite circuit over the integers. Reducing this very circuit modulo any register size gives the desired modular multiplier. The proof uses only elementary operations and Bézout coefficients. It avoids an inference from separate finite solutions to a uniform solution.

## Statement

Let $d\ge3$, let $e_j$ be the standard column vectors and put $E_{ij}(t)=I+t e_i e_j^T$ for $i\ne j$. Let $G\le GL_d(\mathbb Z)$ be generated by all adjacent upper shears $E_{i,i+1}(1)$ and a finite list of fixed unimodular matrices. Gates and their inverses may be reused. With $C(a)=E_{1d}(a)$ as the data format, the following conditions are equivalent.

1. An input-independent word in the constants and two reversible inputs $C(a),C(b)$ returns $C(ab)$ for all signed integers $a,b$.
2. At each cut $k=1,\ldots,d-1$, the gcd of all entries in rows $>k$ and columns $\le k$ of the constant generators is 1. An all-zero set has gcd 0.
3. The gcd of the return coefficients $W_{d1}$ over all words of length at most $d-1$ in the generators is 1.
4. $G$ contains every elementary shear $E_{ij}(t)$ over the integers.

In dimension three with just one extra gate P the criterion is $\gcd(P_{31},P_{32}P_{21})=1$. Indeed, the two cuts test $\gcd(P_{21},P_{31})$ and $\gcd(P_{31},P_{32})$. Also $(P^2)_{31}=(P_{11}+P_{33})P_{31}+P_{32}P_{21}$, so just P and its square suffice as return witnesses.

## Proof

**1 implies 2.** If a cut gcd differs from 1 there is a prime p dividing every entry in that cut, including when all entries are zero. Modulo p every constant and its inverse is block upper triangular. The diagonal blocks of the inputs and their inverses are identities and their upper-right blocks are linear in a or b. In a word the diagonal blocks remain input-independent, and the upper-right block is affine in a and b by block multiplication. Inverses of words can always be expanded. Its $(1,d)$ entry cannot equal $ab$ even on the four binary input pairs, because its mixed finite difference vanishes while that of $ab$ is 1.

**2 implies 3.** Fix any prime p. Over its residue field the only nonzero subspaces invariant under the adjacent upper shears are coordinate prefixes, including the full space. To see this, take the largest index j at which some vector in the subspace is nonzero. Subtracting this vector from its transform by $E_{j-1,j}(1)$ yields a nonzero multiple of $e_{j-1}$ when $j>1$. Repeating downward and subtracting the resulting earlier components isolates $e_j$ itself. Condition 2 precludes any proper nonzero invariant prefix. Starting with the span of $e_1$, the span of columns $We_1$ for words of length at most n must strictly increase at each new layer until full, because a stalled layer is invariant. Thus some word of length at most $d-1$ has $W_{d1}\ne0$ modulo p. There are finitely many candidate words, independent of p. No prime divides their entire list of coefficients.

**3 implies 4.** Write $[A,B]=ABA^{-1}B^{-1}$. All upper shears are available by powers and $[E_{ij}(s),E_{jk}(t)]=E_{ik}(st)$ for distinct indices. Fix any W in the list. Write $v=We_1$, $c=v_d$, and let $f=c e_1^T-v_1e_d^T$ be a row. Since $fv=0$, the first entry of $fW$ vanishes. Hence $I+e_1 fW$ is a product of upper first-row shears. Conjugation gives

$$
T=W(I+e_1 fW)W^{-1}=I+vf\in G,\qquad T^{-1}=I-vf.
$$

For $1<i<d$, $U=E_{id}(1)$ satisfies $Uv=v+ce_i$ and $fU^{-1}=f$. Therefore

$$
[U,T]=(I+(v+ce_i)f)(I-vf)=I+ce_i f
=E_{i1}(c^2)E_{id}(-cv_1).
$$

Right multiplication by the available upper shear $E_{id}(cv_1)$ isolates $E_{i1}(c^2)$. **No division by c was used.**

Let J reverse the coordinate order and set $\tau(A)=JA^T J$. This reverses products, takes upper shears to upper shears and preserves the entry $(d,1)$. Apply the preceding construction inside the subgroup $\tau(G)$ to $\tau(W)$, then reverse the resulting word by $\tau$ again. This proves $E_{d,d+1-i}(c^2)\in G$. The proof does not require access to a transpose gate or J.

The finite family of $c^2$ has gcd 1. Compute integers $n_W$ with $\sum_W n_W W_{d1}^2=1$. Since powers add coefficients within each shear subgroup, these coefficients give $E_{i1}(1)$ and $E_{di}(1)$ for every interior i. Their commutator gives $E_{d1}(1)$. For $1<j<i<d$ use $[E_{id}(1),E_{dj}(1)]$. All integer coefficients follow by powers.

**4 implies 1.** Take signed interchanges $F=E_{2d}(1)E_{d2}(-1)E_{2d}(1)$ and $K=E_{21}(1)E_{12}(-1)E_{21}(1)$. Then

$$
[F C(a) F^{-1}, K C(b) K^{-1}]
=[E_{12}(a),E_{2d}(b)]=C(ab).
$$

This proves equivalence. The constants were built offline independently of a and b. For an explicit example, $P=E_{21}(1)E_{32}(1)$ has $P_{31}=0$, but $(P^2)_{31}=1$. The return path through the middle coordinate alone suffices.

## Scope and extension

Every step works over a nonzero commutative ring with identity if **all upper shears with arbitrary ring coefficients** are supplied. Replace gcd 1 by generation of the unit ideal. A proper ideal lies in a maximal ideal, whose residue field supports the same cut and span arguments. If the return coefficients generate the unit ideal, their squares also do, since a maximal ideal containing all squares would contain all coefficients. An arbitrary scalar multiple of $c^2$ can be extracted by replacing f by that same scalar multiple of f in the commutator calculation. This supplies all needed lower coefficients. Over a general ring, powers of a unit shear alone need only reach the prime subring, so the availability assumption matters.

The argument bounds the length of candidate return words, not the cost of building the full routing elements. Bézout coefficients can be large. The unbounded result concerns exact integer transformations and reliable repeated access to them. A finite device still reports residues at finite precision. If the extra gates themselves vary with the modulus, the theorem supplies no reason to expect a single common integral circuit. No claim of novelty or hardware performance is made.


# Appendix B · Internal mathematical review and two extensions

**Scope.** This is an internal check of the reversible gate model, not external peer review. I checked the prefix-subspace argument, the prime-power construction and CRT recombination, the signs of the two interchanges, the affine obstruction, and the test logic in fast.py, blind.py and dimension.py. The routing equivalences are valid under the stated gate assumptions. The programs compute exact actions of words; evaluating matrix inverses algebraically is a simulation of gate access. No physical cost model for inversion, storage or synthesis follows.

**Two qualifications.** In a general tally monoid, require multiplication to absorb zero as well as distribute and satisfy $u^2=u$. On the two-element max monoid, the constant-one product distributes and obeys the latter identity but fails absorption. Also, a fixed known multiplier 5 needs only five copies of the opaque input. The obstruction concerns one fixed program accepting *both* varying operands. The example 3,4,5 illustrates a single run of that proposed universal program.

## Exact minimum cost and an intrinsic search test

Let $C(n)=c^n$ be a nontrivial cyclic code, finite or infinite, in any group. A query is one use of either input, forward or inverse, counted after expanding the expression as a group word. Constant gates form a subgroup H. Equality of operations is exact. No adaptivity, branching, work registers beyond the specified group action, or extra powers supplied at unit cost are assumed.

**Claim.** Every product word needs at least four queries. A four-query word exists exactly when the H-conjugacy orbit of c contains A,B with

$$
[A,B]=c,\qquad Ac=cA,\qquad Bc=cB.
$$

**Proof.** With the second input set to zero, one occurrence of the first would yield $Kc^{\pm a}L$, which varies between a=0 and a=1 despite a required constant answer. No occurrences fail when the second input is one. Exchange roles, giving at least two of each.

At equality, move all constants to the right, conjugating each variable factor by its preceding constants. The final constant is identity by the zero-zero test. Setting one input to zero shows the other two factors are mutual inverses, separately for either input. A nonalternating word cancels identically. By symmetry of the desired multiplication the alternating case can be written $[A^a,B^b]$ with A,B conjugates of c or its inverse. The three tests at (1,1), (2,1), (1,2) give $[A,B]=c$, $AcA^{-1}c=c^2$ and $cBcB^{-1}=c^2$. Hence A,B commute with c. Invert each inverse-conjugate to obtain ordinary conjugates. If exactly one inversion was used, interchange the two factors as well. This restores the commutator sign because c commutes with both factors. Conversely these relations imply $[A^a,B^b]=c^{ab}$ by repeatedly moving A past B, including inverse powers. Conjugating each operand by the chosen constant realizes this commutator with four queries. This also works in characteristic two. End of proof.

Consequently the conjugacy search is complete at the four-query budget **for each tested code generator**. The initial selection of generators in blind.py only examines commutators of ordered pairs from the gate list. It cannot establish uniqueness or rule out other codes. For the specified upper-shear hardware, the routing theorem makes four queries optimal whenever a product is possible at all.

As an independent finite check, I compared the conjugacy criterion with direct enumeration of signed conjugate pairs satisfying the full commutator power table. I used the permutations of the seven nonzero binary triples generated by X,Y alone (order 8), then added the interchange of coordinates 1 and 3 (order 168), and checked the symmetric group on four letters (order 24). Among nonidentity c the numbers passing were respectively 0, 21 and 0. All 21 in the middle group had order two. The two tests agreed for every c. The proof supplies the general statement.

## Exact attainable accuracy for a family of composite registers

Suppose each prime-power component $r=p^e$ of q is either enabled by the routing theorem or has a cut whose entire lower-left block vanishes **modulo r** for every constant. The second condition is stronger than an obstruction modulo p alone. For independent uniform inputs and exact full-gate success, the best possible fixed-word accuracy is

$$
\prod_{r\text{ blocked}}\frac{1+e(1-1/p)}{p^e}.
$$

Indeed an affine fit to ab on that component requires $(a-s)(b-t)=h$ after translation. For a fixed first factor x, the equation $xy=h$ has at most $\gcd(x,r)$ solutions, attained at h=0. Summing by valuation gives $r+e(p-1)p^{e-1}$ pairs. Uniform CRT projections are independent, giving the product upper bound. To attain it, choose the routing interchanges on good components and identity on all blocked ones. CRT-localized elementary shears from the construction suffice. The resulting commutator returns the exact product on every good component and zero elsewhere. For squarefree q these hypotheses always hold. For partial prime-power obstructions, reducing to the first blocked precision gives an upper bound, without an attainability claim.

I enumerated residue products for p in 2,3,5 and exponents 1 through 4. The maximum frequency in each of the 12 tables was attained at residue zero and agreed with the formula.


# Appendix C · Certifying a reusable multiplier with a one-bit detector

Can an experiment establish correctness for **every future input** without testing an entire multiplication table? For a promised circuit architecture, three gate identities suffice. The certificate separates resources used during verification from resources allowed inside the calculation.

## Three identities replace the table

Let C be a calibrated reversible gate of order q, with labels encoded by $C^a$. Let F and J be fixed reversible routers. Put $A=FCF^{-1}$ and $B=JCJ^{-1}$. Assume the device actually implements $W(a,b)=[A^a,B^b]$ with the paper's commutator convention. Then

$$
\bigl(\forall a,b,\ W(a,b)=C^{ab}\bigr)
\quad\Longleftrightarrow\quad
[A,B]=C,\quad [A,C]=I,\quad [B,C]=I.
$$

**Proof.** The input (1,1) gives the first equality. With that equality, $[A^2,B]=(ACA^{-1})C$ and $[A,B^2]=C(BCB^{-1})$. The inputs (2,1) and (1,2) therefore force commutation with C. This also works at q=2 where 2 is read modulo q. Conversely, if $AB=CBA$ and C commutes with A and B, passing a copies of A across b copies of B accumulates exactly ab factors of C. Nonnegative representatives suffice because the orders divide q. The output is the same gate on every register vector, so its inverse and all subsequent uses also agree. The proof works in any group.

This tests a proposed pair of routers using only the calibrated unit. It does not require reading a hidden exponent or consulting an answer table. It does require that both ports really receive powers of C and that the hardware uses the fixed word on every invocation. A device allowed to branch on hidden inputs or change behavior after calibration can pass these tests and fail elsewhere.

## A one-bit equality test

Assume deterministic linear gates on $R^d$ with $R=\mathbb Z/q\mathbb Z$. For each identity form its residual gate D by composing the left side with the inverse right side. A correct residual is I. The verifier can prepare known vectors x, apply D, and ask whether

$$
h^T D x - h^T x = 0,
\qquad h=(1,h_2,\ldots,h_d)^T .
$$

The first-coordinate sensor can implement this test using known upper shears to add the other coordinates into the first, then subtracting a calibrated offset on the **measurement side**. This offset is an explicit verifier resource. It is never supplied to the multiplier. A raw zero detector with only homogeneous postprocessing cannot distinguish a vector from its multiple by an invertible scalar. The offset removes this ambiguity.

**Deterministic protocol.** For each residual, prepare all d basis vectors and test the d rows $e_1^T$ and $e_1^T+e_j^T$ for $2\le j\le d$. These rows span the dual module over every modulus. The $3d^2$ binary comparisons suffice for all q. For d=3 this gives 27 tests, independent of label count. The cost counts comparisons, not the gate calls, calibration precision or time needed to implement each.

**Randomized protocol.** Choose x uniformly and independently draw $h_2,\ldots,h_d$ uniformly. Write p for the smallest prime divisor of q. If $D\ne I$, the nonzero additive map $D-I$ has image of size at least p. Hence $v=(D-I)x$ is nonzero with probability at least $1-1/p$. Given nonzero v, either only its first component is nonzero and detection is certain, or the random sum over the other coordinates is uniform on an additive subgroup of size at least p. Its chance of exactly canceling the first component is at most $1/p$. Therefore detection per trial is at least

$$
\alpha=(1-1/p)^2\ge 1/4 .
$$

The bound is sharp for unrestricted linear residuals, for instance $D=I+(q/p)e_2 e_1^T$. If every residual receives m independent probes and all must pass, a false certificate has probability at most $(1-\alpha)^m$ for a fixed incorrect candidate. At m=49 the worst-case bound is below one in a million. No union factor over the three identities is needed for this false-acceptance event because any one false identity must pass every probe. Searching many routers using the same probes invalidates the fixed-candidate argument. Freeze the selection and use fresh probes.

## What changes with detector noise?

If each comparison has an independent symmetric bit-flip probability $\eta<1/2$, genuine residuals produce a mismatch rate $\eta$, while at least one false residual has rate at least $\eta+(1-2\eta)\alpha$. Set the tolerance halfway between these rates. For m fresh trials per residual, Hoeffding's inequality bounds false acceptance by $\exp[-m(1-2\eta)^2\alpha^2/2]$ and false rejection by three times that amount. This assumes a known flip rate and faultless gates, initialization and offsets. For independently measured rates one must propagate calibration uncertainty. Context-dependent gate errors violate the premise of a fixed residual. A useful stress test is to reserve nested products and random intervening preparations for challenge trials after certification.

The logical gain is that a handful of structural relations certify all expressions under explicit promises. Even a perfect score from an unconstrained display cannot provide that guarantee.


# Appendix D · An invariant obstruction and independent finite closure audit

**Result.** In the shear model, the exact routing condition is equivalent to a statement that does not mention coordinates. The normal closure of the unit gate must be a perfect group. This yields a general impossibility test even outside the matrix model. An independent enumeration classifies every choice of extra linear gates in dimension three over the fields of two and three elements, with no exceptions to the stated routing theorem.

## The obstruction without coordinates

Let G be the group of available constant gates. Suppose a unit gate c belongs to G, and the zero code is identity. Let N be the subgroup generated by all conjugates $gcg^{-1}$ with $g\in G$. Its abelianization is the quotient $N/[N,N]$ by the subgroup generated by commutators. A group is perfect if this quotient is trivial.

**Lemma.** If a fixed group word with constants, composition and inversion implements even the four products on input gates 1 and c (identity for zero and c for one), then N is perfect.

**Proof.** Expand inversions and move each constant to the right using $gx=(gxg^{-1})g$. The residual constant must be identity by testing both inputs at zero. Each remaining letter is an input gate or its inverse conjugated by a fixed group element. For the four possible inputs every such letter belongs to N. In the abelianization the whole product factors into a function of the first input times a function of the second. Each factor equals identity at its own zero. The tests (1,0) and (0,1) force each factor at its own one to be identity too. The test (1,1) then forces the image of c to be trivial. Since conjugation by any element of G preserves N and its commutator subgroup, it follows that every generator of N lies in $[N,N]$. Thus $N=[N,N]$.

**Converse in the paper's model.** Suppose N is perfect. If a prime and a cut fail the routing test, reduction modulo that prime takes every conjugate of the unit gate into the block matrices with identity diagonal blocks and only the upper-right block variable. Those matrices form an abelian group under block addition. The image of c there is nonidentity. This contradicts perfectness since every homomorphism from a perfect group to an abelian group is trivial. So every prime and cut passes. The main construction now gives the multiplier. This last step uses the full matrix hypotheses. No converse for arbitrary groups is assumed.

**Meaning.** If a nontrivial additive trace of the unit survives in an abelian quotient of its normal closure, it records separate net contributions of each input. It cannot encode their interaction. The normal closure includes all the ways hardware can redirect an input by changing its surrounding context. This accounts for the distinction between an isolated central output and a reusable arithmetic gate.

**Call lower bound.** Four opaque calls in the main construction are optimal in the expanded word model. Zero occurrences of one operand cannot work when the other is one. With a single occurrence, fixing the other operand to zero leaves $gX^{\pm1}h$ for constants g and h, which is injective in X and cannot be constant at zero. Each input needs at least two calls. This counts actual forward or inverse appearances after expansion, with no adaptive branching or separate gate-description memory.

## Independent exhaustive audit

The code in this folder imports no other study code. Let U be the upper unitriangular group. Every candidate hardware group containing U is a union of U double cosets. The exact product table of these cosets uses

$$
(UgU)(UhU)=\bigcup_{u\in U}U(guh)U.
$$

Starting from U, adjoin each possible single double coset and close under this table. Repeat for each newly obtained subgroup until none remain. Finite product-closed subsets containing identity are groups because every element has finite order. Every intermediate subgroup occurs by successively adjoining generating elements. Thus gate lists of arbitrary length are covered in these two ambient groups.

For each subgroup, the code obtains one of two independent certificates **before** computing the predicted answer from the cuts.

* A positive certificate consists of two conjugators g,h from the enumerated subgroup. The code evaluates the commutator of the conjugated inputs for every pair of field elements and checks equality of all nine output matrix entries against the target. Conjugators are found by search without the routing compiler.
* A negative certificate verifies that the conjugates of c commute pairwise. Their generated group N is then nontrivial abelian, so the lemma rules out words of every length. If a subgroup has neither certificate, the script fails rather than declaring it disabled. Pairwise commutation is only a sufficient negative test in general.

|Field size|Invertible matrices|Double cosets|Subgroups containing U|Enabled subgroups|Enabled single extra matrices|Enabled ordered pairs of extra matrices|
|---:|---:|---:|---:|---:|---:|---:|
|2|168|6|4|1|128 / 168|27,136 / 28,224|
|3|11,232|48|28|2|9,720 / 11,232|124,711,488 / 126,157,824|

The three enabled groups have respective orders 168, 5,616 and 11,232. In all 32 subgroup cases the certificate outcome agreed with both the cut test and direct membership of all unit elementary shears. The pair counts weight double-coset pairs by their cardinalities. These counts are exact combinatorial consequences of the subgroup search, not independent experimental trials.

Run python3 closure.py with a standard Python 3.10+ installation. It writes closure.json with the representatives, subgroup memberships, conjugacy orbit sizes, certificates and totals. Matrices are flattened by rows using residues from zero, and coset IDs are zero-based. Two consecutive runs produced the same SHA-256 digest. This finite check has no direct coverage of larger dimensions or rings with zero divisors. The lemma itself has no finite-size restriction.


# Appendix E · Reproduction, limits and source guide

Open synthesis/index.html locally to read the paper and vary the return gate. The manuscript without the interactive element is manuscript.md. The main derivation and separate appendices are also supplied as Markdown. The supplement preserves the internal reviewers' original qualifications. The general prime-power proof in Section 6 supersedes the partial coverage in Appendix B.

Run the following from the extracted synthesis directory with Python 3.10 or later. No third-party Python packages are needed. Node.js is optional for the interactive logic checks. Pandoc with MathML support rebuilds the HTML. Add the --pdf option to build.py to regenerate the PDF using XeLaTeX.

    python3 reproduce.py
    node demo.cjs
    python3 build.py

The testing script rewrites generated JSON outputs. The archived log records file-hash comparisons on a repeat run. Randomized fixtures use fixed seeds. Exact arithmetic tests assert identities; a hash change across platforms is a reason to inspect the changed fixtures. The SHA256SUMS file lists archived contents before reproduction. Six small earlier outputs are supplied outside synthesis so the stated historical comparisons can be checked directly. These are context, not fresh physical experiments.

|File|Question and validation|
|---------------------|--------------------------------------------------------------|
|quotient.py|How many predictive and reusable classes survive all contexts? Partition refinement for the ring and one-bit shear sensor.|
|fast.py|Dimension three. All invertible matrices for q=2,3. For each other q, 96 randomly sampled invertible matrices plus six permutations. Checks all operand pairs through q=6 and 30 sampled pairs thereafter per enabled configuration. For each pair a third input is sampled. Counts include repeated configurations if sampled.|
|test.py|Slower alternative to fast.py, with direct commutator comparison on every candidate pair. Its archived validation.json agrees byte-for-byte with fast.json. Optional, excluded from routine reruns.|
|dimension.py|Different implementation using first-column orbit spans, reduction by prime and lifting by prime power. Checks three nested products for each enabled configuration.|
|blind.py|Unlabelled permutation search with no designated unit. Nested checks reuse the result without decoding. The target is supplied to the grader only.|
|integral.py|Builds two literal words over integer matrices. Checks equality with unbounded Python arithmetic.|
|boundary.py|Verifies the perfect-normal-closure counterexample by finite group enumeration.|
|precision.py|Validates the prime-power lifting bound against perturbed product polynomials.|
|independent/closure.py|Exhausts all overgroups of the upper shears in the two small fields via double cosets.|
|probes.py|Checks the sharp one-bit detection example at q=2 through 15 by exhaustive enumeration of the only two relevant coordinates.|
|evidence.py|Cross-checks the earlier numerical comparisons, blind search and sample totals against the supplied output files.|
|demo.cjs|Checks all 76,696 demo input pairs and reuse actions with a simulated DOM, including the uniform accuracy display. No physical electronics or real browser rendering is tested.|

**Scope.** The derivations and code received internal parallel checks. They have not been externally peer reviewed. The controls are purposefully structured. Searches operate on exact finite tables. There is no claim that finding a code is unique, that a natural physical system supplies the gates unaided, that noisy devices have uniformly bounded errors for deep expressions, or that any formula establishes an origin of mathematics or spacetime.
