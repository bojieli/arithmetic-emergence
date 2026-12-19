# The price of adding phases held in states

**Question.** If each operand is a single qubit carrying an unknown angle, can an apparatus return one qubit carrying the sum, in the same format? With independent operands, the best exact operation succeeds with probability $2^{1-N}$. If it must return an answer every time, the best worst-case fidelity is $1/2+2^{-N}$. Both follow from a single sharp tradeoff.

## Input contract and operational theorem

Take $N\ge1$ and $q\ge3$. Write $z_j=e^{2\pi i a_j/q}$ for independently chosen labels $a_j\in\mathbb Z/q\mathbb Z$, let $Z=\prod_j z_j$, and set $|u(z)\rangle=(|0\rangle+z|1\rangle)/\sqrt2$. The input is one copy of each $|u(z_j)\rangle$ and the target is $|u(Z)\rangle$. The output judgment uses **squared** fidelity to that pure target, equivalently the probability of passing its projector. Global phases are immaterial. The formulas also hold for independently uniform continuous angles.

The apparatus may perform any collective quantum operation, with fixed ancillas, classical feedback, randomness and a success flag. It has no additional access to the labels, preparation gates or correlated copies. Known corrections conditioned on internal outcomes are included before scoring. The success branch is a completely positive trace-nonincreasing map $\mathcal E$ to one output qubit. The standard input ensemble for averages is uniform on the full Cartesian product. Worst-case claims refer to all tuples and need no prior.

Let $\rho_z$ be the product input density matrix, $\sigma_z=\mathcal E(\rho_z)$, $p_z=\mathrm{tr}\,\sigma_z$, and $F_z=\langle u(Z)|\sigma_z|u(Z)\rangle/p_z$ when $p_z>0$. Define $p=\mathbb E p_z$ and $F_{\mathrm{cond}}=\mathbb E(p_z F_z)/p$ for $p>0$, with rejected terms scored zero. This is the accepted-shot fidelity. An unweighted average of per-label conditional fidelities is a different statistic.

**Theorem.** For every $0<p\le1$ the optimal accepted-shot fidelity is

$$
F_{\mathrm{cond}}^{*}(p)=\frac{1+\min\{1,2^{1-N}/p\}}{2}.
$$

The optimum is attained with equal success probability and equal conditional fidelity on every label tuple. Thus it also gives the best guaranteed fidelity with a per-tuple success floor p.

**Proof.** Put $D=2^N$. For bit strings x,y the input matrix entry is $D^{-1}\prod_j z_j^{x_j-y_j}$. The target projector gives $p_z(2F_z-1)=2\operatorname{Re}(\overline Z\,\langle1|\sigma_z|0\rangle)$. Uniform averaging leaves only the string pair $x=1^N$, $y=0^N$, because every exponent $x_j-y_j-1$ belongs to $\{-2,-1,0\}$ and only zero vanishes modulo $q\ge3$. Therefore

$$
p(2F_{\mathrm{cond}}-1)
=\frac{2}{D}\operatorname{Re}\langle1|\mathcal E(|1^N\rangle\langle0^N|)|0\rangle
\le \frac{2}{D}.
$$

Indeed, for Kraus operators $K_r$ the matrix element is the inner product of the two amplitude vectors $(\langle 0|K_r|0^N\rangle)_r$ and $(\langle 1|K_r|1^N\rangle)_r$. Each has norm at most one since $\sum_r K_r^\dagger K_r\le I$. Apply Cauchy–Schwarz and $F_{\mathrm{cond}}\le1$. Any guaranteed conditional fidelity is bounded by the accepted-shot average. The upper bound is nonincreasing in p.

**Attainment.** Apply controlled-NOTs with the first qubit controlling every other one. Measure the last $N-1$ in the computational basis. Accept the all-zero string. Exactly the two input strings $0^N,1^N$ contribute. The retained qubit is proportional to $|0\rangle+Z|1\rangle$, with success probability $p_*=2/D$. For $p<p_*$ randomly thin successes. For $p>p_*$ accept a fraction $(p-p_*)/(1-p_*)$ of the other outcomes, replacing those outputs by the maximally mixed qubit. These operations attain the bound uniformly. For N=1 the identity already suffices. With deterministic output the result is $F^*=1/2+1/D$. This proof concerns addition of encoded phases, not a linear sum of arbitrary state vectors. For related state-programmed phase gates see [Vidal, Masanes and Cirac](https://arxiv.org/abs/quant-ph/0102037).

## Why the exact branch cannot favor easier labels

If every accepted output is exactly the target, each Kraus vector on every allowed input lies in the target ray, including the possibility of a zero vector. Remove the common input normalization and call its two components $A_r(z),B_r(z)$. These are polynomials with exponents in $\{0,1\}^N$. Exactness requires $B_r(z)=Z A_r(z)$ pointwise. The two sides have exponents in $\{0,1\}^N$ and $\{1,2\}^N$. Characters with powers 0, 1, 2 are distinct on the grid for $q\ge3$. The only common exponent is $(1,\ldots,1)$. Thus $A_r$ is constant, $B_r$ is that constant times Z, and

$$
K_r=c_r\bigl(|0\rangle\langle0^N|+|1\rangle\langle1^N|\bigr).
$$

Every exact success map is a scalar multiple of the same projection followed by decoding. Its probability is independent of the tuple. This also explains the boundary at q=2, where the two available states are orthogonal. Measuring each in the X basis and preparing the parity state then succeeds deterministically. Repeated identical operands or a correlated ensemble may identify more Fourier terms. The theorem does not apply to those altered input promises.

## Consequence for reusing an output

Two-input exact fusion has success 1/2 and produces another valid operand. A binary tree with one copy per leaf and no retries must win every one of its $N-1$ fusions. Its $2^{1-N}$ success is already optimal among all collective instruments. The deterministic optimal binary rule above sends equatorial coherence of visibilities $v,w$ to visibility $vw/2$. Applying it in any tree to noiseless inputs yields visibility $2^{1-N}$, also optimal for deterministic output. The encoded type survives; the reliability cost accumulates. Buffering successful subtrees and preparing fresh leaves on failure changes the resource contract.

## Proposed experiment and finite-sample error budget

Use q=4 and N=2,3,4,5 in each of two arms, exact heralding and deterministic replacement. Generate fresh independent labels per shot with a trusted preparer. A device isolated from those settings performs the controlled-NOT fanout. Store the flag before revealing the target to a separate verifier. Equatorial projection can be implemented by an inverse target phase rotation followed by an X measurement. At q=4 these are signed X or Y tests. Randomize trial order, equalize preparation duration, and withhold all target-dependent signals until delivery of the output. Record missed preparations, losses and timeouts separately. Define an absent output as rejection in the heralded arm and a failed verification in the deterministic arm. No postselection on the verifier outcome is allowed.

| N | Ideal exact acceptance | Ideal deterministic fidelity | Ideal signed score, both arms |
|---:|---:|---:|---:|
| 2 | 1/2 | 3/4 | 1/2 |
| 3 | 1/4 | 5/8 | 1/4 |
| 4 | 1/8 | 9/16 | 1/8 |
| 5 | 1/16 | 17/32 | 1/16 |

**Primary statistic.** Score each attempt +1 for accepted and correct, −1 for accepted and incorrect, and 0 for rejected. Its expectation is exactly $p(2F_{\mathrm{cond}}-1)$. The single statistic avoids dividing by a small random acceptance rate. Report the flag fraction and accepted fidelity separately to distinguish the two implementations. At M=65,536 independent shots per arm and N, the one-sided Hoeffding margin $\sqrt{2\log(8/0.05)/M}$ is about 0.01245. With eight predeclared tests the chance of any spurious upper-bound violation is at most 5% under the ideal assumptions. A deficit alone does not falsify an upper bound. If independent calibration bounds the absolute score bias by b, add b to that margin. For example an input trace-distance error at most δ per joint preparation and verifier effect error at most ε in operator norm contribute at most $2δ+2ε$ in total. If those bounds are estimated statistically, allocate separate confidence error to calibration. A statistically significant excess calls first for checks of information leakage, correlated inputs, extra copies and selection bias.

**Imperfections and controls.** For independent dephasing with equatorial visibilities $v_j$ and unchanged populations, the ideal fanout still accepts with probability $p_*$. The exact arm now has conditional fidelity $(1+\prod_jv_j)/2$ and the deterministic arm $(1+p_*\prod_jv_j)/2$. These follow by multiplying the corner coherences. An independently randomized hidden phase on one input should reduce the signed mean to zero. A q=2 measure-and-prepare arm tests the orthogonal boundary. Neither control is included in the eight primary tests. No hardware trials have been performed.
