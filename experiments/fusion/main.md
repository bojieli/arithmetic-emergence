---
title: What survives the next arithmetic operation?
subtitle: Physical records, reusable transformations and the cost of computing with phases
lang: en
---

# The experiment that separates three meanings of a number

Give a device two unknown phases. Require a phase back. Disconnect the original source. Can a second device use the answer exactly as it would have used an original operand?

There are three distinct experimental promises. The first is that a state changes in a reproducible way when we apply a known instruction. The second is that two unknown inputs yield a correct answer. The third is that the output retains the resources needed to repeat the operation. Only the third supports unrestricted composition at fixed input size. The distinctions can be tested without deciding what a number ultimately *is*.

**The central result connects winding to a measurable cost.** Wind each of N independently prepared equatorial qubits around its circle. Track the accepted output's transverse Bloch vector, counting rejections as zero. If it never vanishes and winds in response to k different inputs, its minimum length cannot exceed $2^{1-k}$ for $k\ge1$. Equality is attainable. For two inputs, even a nonlinear phase convention with nonzero winding cannot improve the optimal worst-case addition fidelity of $3/4$. Only a constant rotation times an integer power attains that optimum. The winding chapter proves this without a preferred angular parametrization. The finite-grid chapter supplies an experimental rejection rule.

Take $q$ equally spaced phases and the pure qubit records
$$
|\psi_a\rangle=(|0\rangle+\omega^a|1\rangle)/\sqrt{2},
\qquad \omega=\exp(2\pi i/q),\quad a\in\mathbb Z/q.
$$
Multiplying the second amplitude by $\omega$ implements successor forever in the ideal model. Even the ability to implement every **known** shift perfectly leaves open what happens with **two unknown** operands. Throughout, inputs are independently prepared, phase conventions are shared, and devices have fixed ancillas and no access to label settings. We allow arbitrary joint quantum channels. Heralding means that the device may flag failure before being scored.

| Odd q | Copies per input for one exact sum | Copies per input for one exact product | Copies per input for a heralded exact product |
|---:|---:|---:|---:|
|3|3|3|1|
|5|5|11|2|
|7|9|25|3|
|9|11|45|4|
|11|14|72|5|

The first two columns require deterministic operation for every input pair. The last allows arbitrarily low positive success. All three deliver **one** output qubit. For even $q\ge4$ both deterministic costs are infinite at zero error. For either parity and $q\ge3$, no finite fixed block size lets the adder return a fresh block of the same size deterministically and exactly. At $q=2$ the orthogonal code makes all these tasks elementary.

**What sets the scale?** Neighboring input states have overlap $\cos(\pi/q)$. Adding a fixed label preserves this local geometry. Multiplying by a label near $q/2$ sends neighbors almost to opposite points on the phase circle. Exact output makes this local expansion expensive. The estimates below quantify a further difference between allowing small errors and allowing occasional flagged failure.

* For odd q, one exact sum takes about $1.28214q$ copies per operand. A Fourier positivity test gives the constant.
* One exact product takes $(2/\pi^2+o(1))q^2\log q$ copies per operand. This is also the leading worst-case cost of **any** fixed-arity label function at odd q, allowing a different channel for each function.
* A heralded exact product first becomes possible at $\lfloor q/2\rfloor$ copies per operand. At that budget a guarantee of success on every input can be exponentially small. Fixed positive guaranteed success requires order $q^2$ copies. So does deterministic multiplication at any fixed worst-case fidelity strictly between one half and one.

Logarithms are natural except where base two is indicated. These statements are model-specific derivations. We make no priority claim. Evidence consists of proofs, exact finite calculations, and numerical checks. No physical measurements have been made.

# The interface criterion

In the preceding reversible circuit study a label was a **callable operation**. On a torus, a shear changes the winding vector by $C(a)=I+a e_1 e_3^T$. Composition adds the labels. With suitable fixed coordinate changes a commutator implements multiplication and returns the very same type of shear. With only upper triangular controls the output shear is central, so words in two opaque operands carry only affine dependence on their labels. The topology identifies the invariant, while the controls decide which functions of it can be computed. A discrete change of winding action is itself a physical assumption.

A state that programs such an operation would have to do more than exhibit a phase. Work modulo q on orthogonal basis vectors. One call to the permutation $|x,y,z\rangle\mapsto|x+az,y,z\rangle$ on $|0,0,1\rangle$ reveals a perfectly distinguishable label. Conversely an orthogonal program can select that permutation if arbitrary fixed controlled operations are allowed. The selector costs extra control beyond an upper triangular circuit.

**Quantitative bridge.** For any family of target channels with one common perfectly distinguishing probe, program states $\rho_a$ and prior $\pi_a$, the smallest prior average of the half diamond distances between implemented and target channels equals the minimum label discrimination error. Indeed the probe and its measurement decode the program with error at most the channel distance, by trace-distance contractivity. Conversely measure the program optimally and apply the guessed channel. Convexity and half diamond distance at most one bound the error by the wrong-guess probability. The program may be consumed. This argument also handles entangled probes. See [Nielsen and Chuang](https://arxiv.org/abs/quant-ph/9703032) for the broader exact programming obstruction.

For r identical phase copies and a uniform prior the optimal success is
$$
P_{\rm guess}=\frac{1}{q}\left(\sum_{j=0}^{q-1}\sqrt{p_j}\right)^2,
\qquad p_j=2^{-r}\sum_{k\equiv j\bmod q}\binom rk.
$$
Group the orthogonal Hamming weight components by residue to get amplitudes $\sqrt{p_j}\omega^{aj}$. Average the measurement over cyclic shifts. Its seed on occupied residues has diagonal $1/q$ by completeness and entries of modulus at most $1/q$ by positivity. Making every entry $1/q$ attains the bound. See also [Eldar and Forney](https://arxiv.org/abs/quant-ph/0005132).

For **states**, even exact deterministic addition alone forces all distinct code states to have orthogonal supports, with any collisions exactly the cosets of a subgroup. This holds for arbitrary finite-dimensional mixed records. The proof in the Fourier section also bounds approximate closure. Thus the existence of a reusable adder makes an exact shear program possible with a suitable selector. In the reverse direction a perfectly distinguishable shear program supplies the information for every finite lookup operation. Neither direction makes the required selector emerge from the dynamics.

A useful diagnostic is to remove addition. Encode the nonzero elements of a finite field as basis states of its multiplicative group and zero as the uniform mixture over that group. For field size above two this is injective. Measuring and multiplying the group elements preserves the code exactly, because an independent uniform factor gives a uniform product. Zero overlaps every nonzero record. A reusable multiplication rule alone can therefore preserve an algebra while leaving its labels partly hidden.

# One-output complexity for arbitrary functions

Let $f:(\mathbb Z/q)^t\to\mathbb Z/q$ be fixed. A channel receives r copies of each letter and must produce one pure target $|\psi_{f(x)}\rangle$. Write G and H for the input and target Gram matrices. An isometric dilation must send each input vector to its target times an environment vector. Equivalently $G=H\circ E$ for a positive semidefinite matrix E with unit diagonal, where the product is entrywise. The converse follows by identifying two vector families with the same Gram matrix and extending their span isometry. This is the [pure-state transformation criterion of Chefles, Jozsa and Winter](https://arxiv.org/abs/quant-ph/0307227).

**Odd q.** Every target overlap has modulus at least $\ell=\sin(\pi/(2q))>0$. Thus E is uniquely fixed by division. Put $h=\cos(\pi/q)$ and $v=h^r$. The sum of absolute off-diagonal entries in any row is at most
$$
\ell^{-1}\left[\left(\frac{1+v}{1-v}\right)^t-1\right].
$$
Indeed a coordinate of cyclic distance j contributes at most $v^j$, since $\cos(jx)\le\cos(x)^j$ up to the first right angle by the cosine addition formula. Sum the geometric series in both directions. A bound of one suffices for positive semidefiniteness by diagonal dominance. For instance $v\le\ell/(8t)$ suffices since $t\log((1+v)/(1-v))\le 3tv\le 3\ell/8\le\log(1+\ell)$.

Conversely if two adjacent inputs map to maximally separated outputs, their two-by-two minor requires $v\le\ell$. Multiplication has this property along $(0,k),(1,k)$ with $k=(q-1)/2$. Hence the exact minimum for multiplication lies between
$$
\left\lceil\frac{\log(1/\ell)}{-\log h}\right\rceil
\quad\text{and}\quad
\left\lceil\frac{\log(16/\ell)}{-\log h}\right\rceil .
$$
Using $-\log h\sim\pi^2/(2q^2)$ gives the stated leading term. For every fixed positive arity the hardest function has that same leading cost, since the unary map $a\mapsto ka$ already attains the lower bound.

**Even q.** At $q\ge4$ the complete criterion for existence at *some* finite r is that every input pair mapped to opposite phases must already differ by $q/2$ in at least one coordinate. This is necessary from the Gram equation. It suffices because we can set E to zero wherever H vanishes and divide elsewhere. Every off-diagonal entry then tends to zero as r increases, and diagonal dominance eventually holds. Both addition and multiplication violate the criterion. This parity effect disappears at fixed nonzero error tolerance for sufficiently large q.

# Exactness, error and abstention

Fix the multiplier $k=\lfloor q/2\rfloor$. Reveal it to the processor for free and average over the other input a. This easier slice bounds the worst-case performance of the unknown-pair task.

**A finite-copy bound.** Write $d=k$ for the cyclic distance of the frequency shift. With accepted probability p and success-weighted conditional fidelity F on this slice,
$$
p(2F-1)\le 2\sum_j\sqrt{p_jp_{j+k}}
\le 4\sqrt{2}\exp[-d^2/(4r)] .
$$
For the first inequality average the output coherence against $\omega^{-ka}$. Only entry pairs of the grouped input amplitudes differing by k survive. Each output matrix element from a unit matrix entry is bounded by one by the Kraus Cauchy–Schwarz inequality. For the second inequality, at least one endpoint of each pair has circular distance at least $d/2$ from $r/2$. Split the sum according to which endpoint is far and apply Cauchy–Schwarz to each part. The far mass is at most $2\exp[-d^2/(2r)]$ by the binomial tail bound on the unfolded count. The bound may be capped at one. It controls the hard slice and therefore a uniform guarantee, not the full-grid mean.

**Matching scale.** To identify a label without ever reporting a wrong answer, filter the occupied amplitudes down to the common value $\sqrt{\min_j p_j}$. On success the vectors are Fourier-orthogonal and each label succeeds with probability $q\min_j p_j$. At $r\ge C q^2$ Fourier inversion gives
$$
q\min_j p_j\ge 1-2\sum_{j\ge1}e^{-C\pi^2j^2/2}
$$
by $\cos x\le e^{-x^2/2}$ on the first quadrant. The right side approaches one with C. Decode both inputs independently, multiply, and prepare the answer when both succeed. On failure either flag rejection or output a maximally mixed qubit. This proves the matching quadratic scale for every fixed guaranteed probability in $(0,1)$ or deterministic worst-case fidelity in $(1/2,1)$. The conclusion holds for both parities. The filter uses a conclusive measurement and may discard both inputs.

At q=11 the six budgets of 1, 5, 10, 14, 72 and any finite equal input/output size have different meanings. One copy supports a known shift. Five permit a nonzero exact product branch. Ten permit unambiguous identification with possible rejection, since all residues first appear. Fourteen permit a deterministic exact sum. Seventy-two permit a deterministic exact product. None supply a deterministic adder that regenerates the full input block. The gap between five and ten matters experimentally because the earliest exact branch cannot consist of first learning both labels.

# The first possible exact product branch

For $0\le r<q$ each success Kraus operator has two output amplitudes A and B which are functions of $(a,b)$ with Fourier support in $S^2$, $S=\{0,\ldots,r\}$. Every such pair of functions is realizable up to common scaling, since all Hamming weights in S occur with positive amplitude. Divide coefficients by those input amplitudes and scale the resulting two-row matrix to a contraction. Complete the instrument by a failure operation.

Exactness requires $B(a,b)=\omega^{ab}A(a,b)$ everywhere, including where that Kraus operator gives zero. The constraint holds separately for every Kraus operator by purity. With positive-exponent expansion coefficients,
$$
B_{uv}=q^{-1}\sum_{i,j\in S}\omega^{-(u-i)(v-j)}A_{ij}.
$$
Multiplication by $\omega^{-ij}$ on input and $\omega^{uv}$ on output leaves the tensor Fourier transform with exchanged axes. The one-axis space of vectors supported in S whose transform is also supported in S has dimension $(2r+2-q)_+$, by evaluating degree-r polynomials at the $q-r-1$ excluded roots. The two-axis condition is the tensor product of the two one-axis constraints. Indeed imposing it in each axis restricts the respective factor independently, as seen by extending a basis of each kernel. The exact branch dimension is therefore
$$
\bigl(\max(0,2r+2-q)\bigr)^2 .
$$
Thus no nonzero branch exists below $\lfloor q/2\rfloor$. At threshold put $P(X)=\prod_{j=r+1}^{q-1}(X-\omega^j)=\sum_i u_i X^i$, padding to degree r with zeros. Take $A_{ij}=\omega^{ij}u_i u_j$. Then $B_{ij}=\omega^{-ij}P(\omega^i)P(\omega^j)/q$ has the required support. The coverage argument below addresses the stronger question of nonzero probability at every pair. The construction need not optimize the acceptance probability.

For unequal copy counts $s,t<q$ the dimension becomes $(s+t+2-q)_+^2$, since the transform exchanges the two axes. A nonzero average can be misleading here. With $s=q-1,t=0$ one can accept only $a=0$ and output the zero phase. For full coverage both counts must reach $\lfloor q/2\rfloor$ independently. Fixing the other operand to that value shifts the corresponding Fourier support by that amount, disjoint from itself whenever the available count is smaller.
