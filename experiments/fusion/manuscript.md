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
P_{\mathrm{guess}}=\frac{1}{q}\left(\sum_{j=0}^{q-1}\sqrt{p_j}\right)^2,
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
Thus no nonzero branch exists below $\lfloor q/2\rfloor$. At threshold put $P(X)=\prod_{j=r+1}^{q-1}(X-\omega^j)=\sum_i u_i X^i$, padding to degree r with zeros. Take $A_{ij}=\omega^{ij}u_i u_j$. Then $B_{ij}=\omega^{-ij}P(\omega^i)P(\omega^j)/q$ has the required support. The coverage argument below addresses the stronger question of nonzero probability at every pair. We optimize the acceptance probability for odd q below.

For unequal copy counts $s,t<q$ the dimension becomes $(s+t+2-q)_+^2$, since the transform exchanges the two axes. A nonzero average can be misleading here. With $s=q-1,t=0$ one can accept only $a=0$ and output the zero phase. For full coverage both counts must reach $\lfloor q/2\rfloor$ independently. Fixing the other operand to that value shifts the corresponding Fourier support by that amount, disjoint from itself whenever the available count is smaller.


# Exact coverage of every multiplication label at the first nonzero copy count

**Proposition.** Let $q\ge2$, $r=\lfloor q/2\rfloor$, and $m=q-1-r$. For the witness in chirp.py there is a single heralded operation using r copies of **each** input that, for **every** pair of labels, has strictly positive probability of returning the equatorial qubit for their product modulo q. This holds for even, odd, prime and composite q. The proof is algebraic. Positivity alone offers no practical lower bound independent of q.

## Construction and threshold

Use $\omega=\exp(2\pi i/q)$ and for real t adopt $\omega^t=\exp(2\pi i t/q)$. Write

$$
P(x)=\prod_{s=1}^{m}(x-\omega^{-s})=\sum_{i=0}^{m}p_i x^i,
\qquad g_k=P(\omega^k).
$$

Pad p by zeros to length q. Both p and g vanish outside $S=\{0,\ldots,r\}$, and $g_r\ne0$. Define the two output amplitudes on inputs a,b by

$$
A(a,b)=\sum_{i,j}p_i p_j\omega^{ij+ai+bj}
=\sum_i p_i g_{b+i}\omega^{ai},\qquad
B(a,b)=\omega^{ab} A(a,b).
$$

In the Fourier convention $B(a,b)=\sum_{u,v}\widehat B_{uv}\omega^{au+bv}$, summing first over a gives $\widehat B_{uv}=q^{-1}\omega^{-uv}g_u g_v$. Hence both output functions have the allowed rectangular frequency support. In the normalized symmetric basis of r identical equatorial qubits the weight of frequency i is $v_i=\sqrt{\binom ri/2^r}$. Take the two rows of the success operator to be $\widehat A_{ij}/(v_i v_j)$ and $\widehat B_{ij}/(v_i v_j)$ on $S^2$, divided by their joint Frobenius norm L. This is a contraction, with success probability $2|A(a,b)|^2/L^2$.

To see the need for this many copies, take any success Kraus operator producing a pure exact target, including zero amplitude on rejected labels. Its two amplitudes satisfy the same relation between A and B. For a putative smaller r, let $H_{ij}=\omega^{-ij}\widehat A_{ij}$. The identity for the general B becomes

$$
q\,\omega^{uv}\widehat B_{uv}=\sum_{i,j} H_{ij}\omega^{iv+ju}.
$$

Thus the polynomial on the right has degree at most r in each variable and vanishes whenever $v\notin S$, for every u. If $r<\lfloor q/2\rfloor$, there are $q-r-1>r$ such roots. Interpolation first in $\omega^v$, then in $\omega^u$, forces $H=0$. This argument only uses distinct complex roots, so compositeness does not change the threshold. To attain the threshold on every label we still need to show that A never vanishes.

## Nonvanishing by a three-term recurrence

Set $\delta=r-m\in\{0,1\}$, $h=(q-1)/2$, $s_t=\sin(\pi t/q)$ and $c_t=\cos(\pi t/q)$. For each fixed b write $A_j=A(j,b)$ and $d_i=p_i g_{b+i}$. The identity

$$
(1-\omega x)P(\omega x)=(1-\omega^{m+1}x)P(x)
$$

follows by cancellation of common factors. Comparing coefficients, then evaluating at $x=\omega^{b+i-1}$, yields

$$
(1-\omega^i)(1-\omega^{b+i})d_i
=(\omega^{m+1}-\omega^i)(1-\omega^{m+b+i})d_{i-1}.
$$

This includes the endpoint identities $i=0,m+1$ with zero padding. No division by potentially vanishing factors was used. Multiply by $\omega^{(j-1)i}$ and sum. Using $2m+1=q-\delta$ gives

$$
(1-\omega^{m+j}) A_{j-1}
+\omega^b(1-\omega^{m+1+j}) A_{j+1}
=\big[1+\omega^b-\omega^j(1+\omega^{b-\delta})\big]A_j.
$$

**Reduction to half the grid.** Conjugating the coefficients of P gives $\overline{p_i}=\omega^{(m+1)(m-i)}p_i$ by transforming its roots. Also $\overline{g_k}=(-1)^m\omega^{m(m+1)/2-mk}g_k$ by conjugating its individual factors. Therefore $\overline{d_i}=\lambda_b\omega^{\delta i}d_i$ with $|\lambda_b|=1$ independent of i. It follows that $|A(j,b)|=|A(\delta-j,b)|$. Symmetry of A exchanges the labels. Modulo q these reflections let us restrict both labels to $0,\ldots,r$.

**Downward propagation.** For $0\le b\le r$ set $R_j=\omega^{-j(h-b)/2}A_j$. Substitution and $1-\omega^t=-2i\omega^{t/2}s_t$ give

$$
s_{m+j}R_{j-1}=D_jR_j+s_{m+1+j}R_{j+1},
\qquad
D_j=i\left(c_b\omega^{-(j-\delta/2)/2}-c_{b-\delta}\omega^{(j-\delta/2)/2}\right).
$$

For $1\le j\le r$ the first sine coefficient is positive, the second is nonnegative, and

$$
\operatorname{Re} D_j=(c_b+c_{b-\delta})s_{j-\delta/2}>0.
$$

The last inequality includes the even boundary $b=r$, where $c_b=0$ but $c_{b-1}>0$. By symmetry $A(r,b)=A(b,r)=p_0g_r\ne0$ because $g_{r+i}=0$ for $1\le i\le m$. At $j=r$ the second sine coefficient vanishes. Thus $R_{r-1}/R_r$ has positive real part. Descending inductively,

$$
\frac{R_{j-1}}{R_j}
=\frac{D_j+s_{m+1+j}/(R_j/R_{j+1})}{s_{m+j}},
$$

which has positive real part because inversion preserves the open right half-plane. No ratio can be zero. This proves nonvanishing on the restricted grid and hence everywhere. In particular the fixed witness works without randomizing over disjoint subsets of labels.

A conservative explicit bound for $0\le a,b\le r$ follows from the same argument,

$$
|A(a,b)|\ge |g_r|\prod_{j=a+1}^{r}
\frac{(c_b+c_{b-\delta})s_{j-\delta/2}}{s_{m+j}} >0.
$$

Use reflection for other labels. This bound may be far below the true minimum.

## Independent checks

Direct integer polynomial arithmetic verified all 11,479 unordered pairs across $2\le q\le40$. The test formed P over $\mathbb Z[t]/(t^q-1)$ with $\omega$ replaced by t, formed A by cyclic convolution, and divided the result by the cyclotomic polynomial $\Phi_q(t)$. Every remainder was nonzero. A separate complex-arithmetic check tested 2,480 downward recurrence steps for $2\le q\le30$. The largest absolute residual divided by $1+|R_{j-1}|+|R_j|+|R_{j+1}|$ was below $3.1\times10^{-10}$. These checks are secondary to the exact argument.

The following optional verifier reproduces the exact nonzero test using only Python integers.

~~~python
from functools import lru_cache

def divide(x, p):
    x = x[:]
    quotient = [0] * (len(x)-len(p)+1)
    for j in range(len(quotient)-1, -1, -1):
        v = x[j+len(p)-1]
        quotient[j] = v
        for i, c in enumerate(p):
            x[i+j] -= v*c
    return quotient, x[:len(p)-1]

@lru_cache(None)
def phi(q):
    x = [-1]+[0]*(q-1)+[1]
    for d in range(1, q):
        if q % d == 0:
            x, rem = divide(x, phi(d))
            assert not any(rem)
    return x

count = 0
for q in range(2, 41):
    p = [[1]+[0]*(q-1)]
    for k in range(1, (q-1)//2 + 1):
        t = [[0]*q for _ in range(len(p)+1)]
        for j, v in enumerate(p):
            for i, c in enumerate(v):
                t[j][(i-k)%q] -= c
                t[j+1][i] += c
        p = t
    pairs = []
    for i, u in enumerate(p):
        for j, v in enumerate(p):
            t = [0]*q
            for r, x in enumerate(u):
                if x:
                    for s, y in enumerate(v):
                        t[(r+s+i*j)%q] += x*y
            pairs.append((i,j,t))
    for a in range(q):
        for b in range(a,q):
            w = [0]*q
            for i,j,t in pairs:
                k = (a*i+b*j)%q
                w = [x+y for x,y in zip(w,t[-k:]+t[:-k])]
            assert any(divide(w, phi(q))[1]), (q,a,b)
            count += 1
assert count == 11479
~~~


# Which inputs pay for an early exact answer?

Take odd $q=2r+1$ at the first possible heralded copy count r. Let K denote the unscaled two-row matrix from the coverage proof, before division by its Frobenius norm. Write $L=\|K\|_{\mathrm{op}}^2$. The optimum success probability at **each** input, simultaneously, is
$$
P_{ab}=\frac{2|A(a,b)|^2}{L},\qquad
P_{\min}=\frac{2q}{L}.
$$
This is computable from a two-by-two matrix $KK^\dagger$. The accepted outcomes are pure and exact. The success profile is rigid up to an overall factor. The dimension formula gives a one-dimensional space of success operators on the occupied subspace. Their squared scalar coefficients can sum to at most $1/L$ by contraction, attained by the single operator $K/\sqrt L$. Arbitrary additional ancillas and classical feedback leave that bound intact.

**Locating the minimum.** In the preceding recurrence $\delta=0$ and $D_j=2c_b s_j$ is real and positive for $0\le b\le r$. Hence for fixed a, $R_a/R_r$ is a polynomial in $c_b$ with nonnegative coefficients, obtained by descending from the top. Its minimum occurs at $b=r$. The modulus of $R_r$ is independent of b, and $A(a,r)=p_0g_r$ is constant. Here the symbols $p_i$ denote the coefficients of P in the coverage proof. We have $|p_0|=1$ and $|g_r|=\prod_{i=1}^r2\sin(\pi i/q)=\sqrt q$ by pairing conjugate roots in the derivative of $X^q-1$ at one. Reflection gives the same lower bound everywhere. The entire slice with multiplier r realizes the minimum.

**How fast the probability falls.** Define
$$
G=\int_0^{\pi/4}\log(\cot u)\,du,\qquad
T=\sum_{i=0}^r\frac{2^r |p_i|^2}{\binom ri},\qquad M=\sum_{i=0}^r |p_i|^2.
$$
The coefficient relation for P and the product expression for g give
$$
\frac{|g_i|}{|g_{i-1}|}=\frac{|p_i|}{|p_{i-1}|}
=\frac{\cos(\pi(i-1/2)/q)}{\sin(\pi i/q)},\qquad |g_0|=\sqrt q .
$$
Consequently the two rows have identical entrywise moduli and squared norms $T^2$. Thus $T^2\le L\le2T^2$. Parseval on the label square gives mean success $\overline P=2M^2/L$. In particular $\overline P/P_{\min}=M^2/q$ exactly.

For $x=i/q$ put $J(x)=\int_0^x\log(\cot(\pi t))\,dt$ and write $H$ for binary entropy in natural units. The ratio product yields $\log |p_i|=qJ(x)+O(\log q)$ uniformly. Indeed sum the decreasing log cosine at midpoints and the increasing log sine at right endpoints. Outside the first cell the upper and lower sums differ, after rescaling, by at most each function's endpoint variation $O(\log q)$. The first log sine cell has bounded rescaled discrepancy by comparison with $\log t$. The other endpoint is at least $1/(2q)$ from the cosine zero. The binomial entropy estimate likewise gives $\log\binom ri=(q/2)H(2x)+O(\log q)$, since changing the total from r to $q/2$ at fixed i changes the entropy exponent by $O(\log q)$ even at the endpoint, by integrating $\log(n/(n-i))$.

Thus $\log M=2qG/\pi+O(\log q)$ by the maximum of J at $1/4$. For T the exponent per q is
$$
\tfrac12\log 2+2J(x)-\tfrac12 H(2x).
$$
It too is maximized at $1/4$. Its derivative has the sign of $2x-\sin^2(\pi x)$, positive before $1/4$ by strict convexity of the squared sine there, negative afterwards by reflection. A nearest lattice point loses only bounded log mass and each sum has at most q terms. Hence
$$
\log P_{\min}=-4Gq/\pi+O(\log q),\qquad
\log\overline P=O(\log q).
$$
The first exponent is approximately $-1.16624q$. The average is at worst polynomially small. This explains why random trials can be a poor measure of reusability.

|q|Copies each|Best guaranteed probability|Uniform mean|
|---:|---:|---:|---:|
|5|2|0.042624|0.181802|
|11|5|0.00008142|0.069031|
|17|8|$1.1481\times 10^{-7}$|0.043076|
|23|11|$1.4198\times 10^{-10}$|0.031322|

These are numerical evaluations from bounds.py. The exponent and the position of the minimum follow from the proof. For even q the threshold space has dimension four, so this optimality argument does not apply.

**A direct falsification attempt.** At q=11 preassign two blinded arms, one uniform over pairs and the other uniform over a with $b=5$. Use the same processor and five copies each in both arms. At 100,000 independent trials per arm the optimal exact model predicts about 6,903 and 8.14 accepted shots respectively. The success flag must precede target disclosure. Use an exact binomial upper tail for the hard arm against the displayed formula evaluated without rounding. Audit accepted outputs by target projection and record every loss. A device allowed any error can fake extra successes, so an excess alone cannot disprove the exact theorem in a finite experiment. The signed-score bound earlier remains valid with errors. The next section gives a tighter noise-tolerant benchmark on this slice.


# A sharp control experiment with a fixed multiplier

On the hard slice $b=r$ at $q=2r+1$, reveal the multiplier in advance. Even with this advantage the best signed score is
$$
p(2F-1)\le 2^{1-r}.
$$
This follows by the same coherence averaging used in the finite-copy bound. The only two occupied frequencies with directed difference r modulo q are 0 and r. Both have probability $2^{-r}$. Projection onto those endpoints followed by mapping them to the computational basis attains the bound exactly. Randomly thinning successes or retaining a random fraction of failures as maximally mixed answers gives the full optimal conditional fidelity $(1+\min(1,2^{1-r}/p))/2$ at any chosen acceptance probability. The projection can also be implemented by the fanout circuit described in the phase-addition experiment.

This gives two operationally different controls for q=11. With the multiplier known the exact acceptance can be $1/16$. Requiring one device to be exact over the full grid lowers the allowable hard-slice rate to about $0.00008142$. The lower figure uses exactness on **other** inputs. The larger signed-score limit remains valid under arbitrary processing errors at the specified input resource. A device that beats the first small probability by occasionally returning wrong answers need not violate quantum mechanics. A signed score exceeding $1/16$ after accounting for sampling uncertainty and calibration requires checking the experimental assumptions.

For 100,000 independent hard-arm trials, use a one-sided 1% Hoeffding threshold $1/16+\sqrt{2\log(100)/100000}$, approximately 0.07210, plus a separately justified systematic margin. The score is +1 for an accepted projection pass, -1 for an accepted failure and zero for rejection. This test assumes trusted preparation and verification. Under independent trials it also tolerates drift in the processor if each trial obeys the same bound. It is intentionally conservative.


# A sharp link between winding and computation

The preceding cost estimates assume a particular phase convention. Can a clever nonlinear reparametrization of a phase circle hide the cost of addition? For a single equatorial qubit per operand the answer is **no**. The optimum over all continuous encodings with nonzero winding even determines which phase conventions can attain it.

## From topology to a measurable bound

Give a fixed quantum instrument N independent equatorial qubits, one per variable $z_j$ on the unit circle. Let $\sigma(z)$ denote its unnormalized accepted qubit and put
$$
f(z)=2\langle1|\sigma(z)|0\rangle.
$$
Its modulus is acceptance probability times transverse Bloch radius. It can be estimated from two Pauli measurements by counting rejections as zero. Suppose f never vanishes. Wind one input while holding the others fixed. Denote the output winding by $n_j$. This integer is independent of the other phases by continuity. Write k for the number of nonzero windings.

**Theorem.** Each $n_j$ belongs to $\{-1,0,1\}$. For $k\ge1$,
$$
\min_z |f(z)|\le 2^{1-k}.
$$
The bound is attained for every such winding vector. If equality holds and every variable has nonzero winding, the entire transverse response is forced to be
$$
f(z)=e^{i\gamma}2^{1-N}\prod_{j=1}^N z_j^{n_j}.
$$

**Proof.** By linearity in each input density matrix, f is Laurent with exponents $-1,0,1$ in each variable. Fix all but one. The loop $a z+b+c\bar z$ traces an ellipse or a degenerate segment. Nonzero winding requires the origin in the interior of the ellipse. Its orientation is given by the sign of $|a|^2-|c|^2$, the real determinant of the linear part. Reverse a variable if needed to obtain positive winding. Put $\mu=\min |f|>0$. The filled ellipse contains the disk of radius $\mu$ centered at zero, since its boundary stays at least that far away. Its smaller semiaxis is $|a|-|c|$, so $|a|\ge\mu$. Equality forces $c=0$ and then $b=0$, since a circle of radius $\mu$ containing the disk must have the same center.

Shrink the center b continuously to zero. The ellipse stays around the origin by convexity of the centered filled ellipse. Now shrink c to zero, which preserves $|a|>|c|$. All these deformations are simultaneous and continuous in the remaining variables. Thus the coefficient a is nowhere zero and inherits every remaining winding, by setting the extracted variable to one in the homotopy. Its minimum modulus is at least $\mu$. Repeat for all k active coordinates, holding the others fixed.

The final coefficient is $2^{1-k}$ times the output matrix element obtained by applying the accepted channel to a single matrix unit of the active inputs, with inactive inputs fixed. The two strings differ in every active bit in the directions specified by the signs. The Kraus Cauchy–Schwarz bound gives modulus at most one for that element. This proves the inequality. If all inputs are active and the bound is attained, the final coefficient has modulus exactly $\mu$. Reverse the extraction steps. At each step the coefficient has modulus $\mu$ everywhere, forcing the other two terms to vanish by the equality case of the ellipse argument. This proves rigidity. To attain the bound discard inactive inputs, apply X to negative directions, project onto the span of the all-zero and all-one strings and decode. Replacing failures by the maximally mixed state gives the same transverse response deterministically.

## Which encodings are optimal?

Let $g:S^1\to S^1$ be any continuous phase encoding of nonzero degree d. The inputs are $z_j=g(e^{i\theta_j})$. The target equatorial phase is $w=g(e^{i\sum_j\theta_j})$. No monotonicity, invertibility, calibrated angular speed or Fourier sparsity of g is assumed. Use the per-tuple signed score
$$
s=p(2F-1)=\operatorname{Re}(\overline w f).
$$
Then
$$
\min_{\theta_1,\ldots,\theta_N}s\le 2^{1-N}.
$$

If the minimum is positive, f never vanishes since g is onto. Its phase on the parameter torus is homotopic to the target by straight-line interpolation, since their real inner product is positive. Winding the jth parameter gives $dn_j=d$, hence every $n_j=1$. Apply the theorem. If equality holds, rigidity forces equality of the directions at every point. For $N\ge2$ this gives
$$
g(xy)=g(x)g(y)/g(1)
$$
by setting the other arguments to one and comparing to the all-one tuple. The normalized function is a continuous character of the circle. Indeed its real argument lifted from the real line with value zero at the origin is additive, because the defect is a continuous integer multiple of $2\pi$ vanishing at zero. Continuity gives linearity and periodicity forces integer slope. Thus the optimal encodings are precisely $g(z)=g(1)z^d$, with the constant phase corrected at output. Any other continuous encoding of nonzero degree gives strictly worse worst-case score for each channel. The compact set of finite-dimensional trace-nonincreasing completely positive maps also ensures the maximum is attained.

In particular a deterministic two-input adder must incur worst-case trace distance at least **one quarter** even with an unknown nonlinear phase parametrization. The target projector alone gives distance at least $1-F$, and the uniform phase code attains the bound. A nonuniform parametrization cannot improve it. The weaker grid estimate below covers more general qubit paths that need not stay on the equator.

## Where integer multiplication lives

One-variable transformations of the circle have integer degrees. Composing two transformations multiplies their degrees. Multiplying their phase values pointwise adds degrees, directly from adding lifted angles. Those two operations implement the ring laws on homotopy classes, provided the transformations and the pointwise combiner are physically available.

A continuous nonvanishing two-variable phase response cannot sweep through different multiplication factors as the second phase varies. The winding in the first coordinate is constant along the second circle. Equivalently, any continuous map $S^1\times S^1\to S^1$ that is zero in the additive circle convention whenever either operand is zero must have both windings zero. Such a multiplication cannot also have a unit, since a unit slice has winding one. This obstruction needs no quantum assumptions. A device could change winding by passing through zero visibility, by using disconnected control settings or by supplying a transformation as a separate resource.

This locates the three roles in the proposed correspondence. An integer is measured by a winding. Composition acts on that integer by multiplication. The ability to hold and reuse the transformation is a physical resource with observable consequences. The carrier circle alone does not supply it.


# How much can near-optimal performance reveal?

An exact equality is rarely observable. There is a quantitative inverse statement for the unknown phase encoding, including the case in which it folds back on itself. This concerns a uniform performance guarantee across the full torus. An average score alone does not provide that guarantee.

Let $N\ge2$, $A=2^{1-N}$, and suppose the worst signed score for the preceding encoding g is at least $\mu=A-\eta>0$. Let d be its nonzero degree. Then there is a constant phase $\alpha$ such that
$$
\sup_t \operatorname{dist}_{S^1}\bigl(g(e^{it}),e^{i(\alpha+dt)}\bigr)
\le \arccos(1-4^N\eta/A)
$$
whenever $4^N\eta/A<2$. Distance here is the shorter angular separation in radians. This bound is conservative and most useful at small N. It concerns the observable phase law. Different instruments can have identical transverse responses.

**Stability of coefficient extraction.** The ellipse argument applies because the signed score is positive, and $|f|\ge\mu$ throughout. On every extraction step the leading coefficient a obeys $|c|\le |a|-\mu$. The disk of radius $\mu$ at the origin lies inside the filled ellipse centered at b, which itself lies inside the disk of radius $|a|+|c|$ centered at b. Hence $|b|\le |a|+|c|-\mu\le 2(|a|-\mu)$. Restoring one variable adds an error of at most $3(|a|-\mu)$ to the leading monomial.

Write C for the final complex coefficient. It satisfies $\mu\le|C|\le A$. Reverse the extractions. If the partially restored function differs from the corresponding C monomial by at most E, then $|a|-\mu\le\eta+E$ and the new error is at most $4E+3\eta$. Starting at zero yields
$$
\sup_z\left|f(z)-C\prod_j z_j\right|\le(4^N-1)\eta.
$$
For the phase comparison use the slightly sharper version with $|C|-\mu$ replacing $\eta$ in this recursion. With $\gamma=\arg C$, the signed score then implies
$$
\operatorname{Re}\left(\overline w e^{i\gamma}\prod_j z_j\right)
\ge 1-4^N\frac{|C|-\mu}{|C|}
\ge 1-4^N\eta/A .
$$

**From a near addition law to a near character.** Write $g(e^{it})=e^{i(dt+u(t))}$ with u continuous and periodic. The displayed estimate implies that $\gamma+\sum_j u(t_j)-u(\sum_j t_j)$ stays within the stated angle of a single multiple of $2\pi$, by connectedness and an angle strictly below $\pi$. Average over all variables except the first. Translation invariance of the uniform measure makes the average of the last term the mean of u. We conclude that $u(t_1)$ lies within that angle of a constant, as claimed.

**Example and stress test.** For two inputs a certified worst-case deterministic fidelity at least 0.7499 means $\eta=0.0002$. The unknown phase must be within 0.114 radians of some rotated integer power at every point. Conversely take $g(e^{it})=e^{i(dt+\kappa\sin t)}$ with $0\le\kappa\le\pi/2$. The best constant angular offset has worst error $\kappa$, because the deviations fill the arc from $-\kappa$ to $\kappa$. Thus every two-input processor loses at least $(1-\cos\kappa)/64$ in worst-case fidelity relative to $3/4$. The ordinary phase combiner loses at most $9\kappa^2/8$, since its target phase error is at most $3\kappa$ and $1-\cos x\le x^2/2$. The two bounds prove that the optimal loss for this distortion is of quadratic order at small amplitude, although the constants differ.

The finite-grid experiment following this section certifies winding under known preparation angles. Certifying a worst-case score for an unknown g additionally needs a bound on its variation between samples. Continuity without a known modulus permits a narrow undetected phase excursion.

The combiner's loss can be evaluated exactly. The extrema of $\sin x+\sin y-\sin(x+y)$ require $\cos x=\cos y=\cos(x+y)$. If $y=-x$ the expression is zero. If $y=x$ the nontrivial solution is $\cos x=-1/2$. The image is thus the full interval $[-3\sqrt3/2,3\sqrt3/2]$. For $0\le\kappa\le 2\pi/(3\sqrt3)$ the worst combiner loss is $(1-\cos(3\sqrt3\kappa/2))/4$. A $384\times384$ grid in distortion.py includes the extrema and checks the predicted bounds over nine amplitudes. This check evaluates one available processor. The lower bound on all processors comes from the inverse theorem.


# A finite experiment for a continuous winding

The winding bound can be challenged without reconstructing a microscopic Hamiltonian. Use one calibrated equatorial qubit per input and a fixed processor. On an $m\times m$ grid estimate the unnormalized transverse response f by measuring X and Y on separate trials. Count every rejection as zero. Use independent shots, fixed settings within each bin, and randomize their order. No angle-dependent communication with the processor is permitted beyond the input qubits.

For n independent trials **per observable per grid point**, with simultaneous confidence at least $1-\delta$, every complex estimate has absolute error at most
$$
e=2\sqrt{\log(4m^2/\delta)/n}.
$$
Indeed each recorded real variable lies in $[-1,1]$. Apply the two-sided Hoeffding bound at error $e/\sqrt2$ and a union bound over $2m^2$ coordinates. Add a separate systematic error budget if calibration is imperfect.

Changing one input by angle t changes f by at most $2|\sin(t/2)|\le |t|$. This follows by contractivity of the Hermitian trace norm including the failure flag, since the transverse difference is bounded by the trace norm of the output difference. Thus
$$
L=\min_{\mathrm{grid}}|\widehat f|-e-2\pi/m
$$
is a simultaneous lower bound on visibility everywhere. When $L>0$, compute the winding along one row and one column by summing principal phase increments, closing the loops and dividing by $2\pi$. These integer values are certified. At every point of an edge the true response is within $e+2\pi/m$ of **each measured endpoint**. This distance is strictly smaller than the modulus of either measured endpoint. Hence both endpoints have positive real inner product with that true response. Every convex combination of them does too. Straight-line interpolation between the measured polygon and the true loop therefore avoids zero throughout. This proves equality of winding numbers. For N inputs replace $2\pi/m$ in L by $N\pi/m$ and replace $m^2$ in e by $m^N$ for $N\ge2$. If the lower bound is not positive, return inconclusive.

**Decision rule.** For two nonzero certified windings reject the one-copy instrument model when $L>1/2$. For either winding outside the three allowed values, reject as soon as certified. These tests use a single simultaneous confidence event. The smoothness bound is part of the null hypothesis. A rejection could indicate an unaccounted mode, a calibration problem or a side channel. Establishing a physical mechanism would require further controls.

**Synthetic controls.** At $m=32$, $n=50{,}000$ and $\delta=0.01$, the statistical allowance is 0.03216 rounded up, before systematic error. The full design requires 102.4 million individual trials. Feeding exact expected values into the analysis with that allowance gives the following sensitivity check. These are synthetic means, not sampled laboratory results.

|Response|Certified windings|Lower bound L|Decision|
|---|---|---:|---|
|$xy/2$|$(1,1)$|0.2715|Compatible|
|$x\overline y/2$|$(1,-1)$|0.2715|Compatible|
|$x$|$(1,0)$|0.7715|Compatible|
|$(x-e^{i\pi/32})/2$|Inconclusive|negative|Zero between samples|
|$0.9xy$|$(1,1)$|0.6715|Reject|

The last row is a deliberately incompatible response generated by formula. It checks the analysis, without purporting to implement a forbidden channel. The hidden zero case is a safeguard against inferring winding from a polygon alone.


# Robust Fourier obstruction to deterministic addition

## Model and conclusion

Let $a$ range over $G=\mathbb{Z}/q\mathbb{Z}$. Each $ρ_a$ is an arbitrary density matrix on one finite register. Put $d=\operatorname{rank} S$, where $S=q^{-1}\sum_aρ_a$. One fixed completely positive trace-preserving channel $F$ takes two independently prepared registers and returns one register. Allow discarded environments and fixed ancillas. Trace distance is $D(A,B)=\|A-B\|_1/2$. Write $ε$ for the **mean** distance between $F(ρ_a\otimes ρ_b)$ and $ρ_{a+b}$ over independent uniform a,b. The results also hold with any larger upper bound on that mean, within each stated range.

**Exact case.** A deterministic adder exists exactly when the states are constant on cosets of a subgroup and have mutually orthogonal supports between distinct cosets. In particular, an injective exact code requires $d\ge q$. Mixed states and arbitrary entangling processing do not circumvent this. If the condition holds, measure each coset, add the two coset labels, and prepare the indicated state. This converse assumes the channel can implement that classical control.

**Approximate case.** For $0\le ε<0.08$ define $h=(1-\sqrt{1-8ε})/2$. There is a divisor $m$ of q such that

$$
d\ge 1+(m-1)(1-h)^2,\qquad
P_{\mathrm{guess}}(a\bmod m)\ge B_m:=
\frac{1+(m-1)(1-h)^2}{m}.
$$

The guess uses one copy with uniform input, no partner supplied as side information. Under a worst-pair error bound ε, a randomized decoder succeeds for **each** input with probability at least $B_m-ε$. The theorem does not state that m=q for all approximately injective families. Labels may differ by arbitrarily small amounts. A sufficient condition for m=q is a first Fourier mode with trace norm greater than h. More generally the large modes must generate the dual group.

## Proof

Set $χ_k(a)=e^{2πika/q}$, $σ_k=q^{-1}\sum_a\overline{χ_k(a)}ρ_a$, $r_k=\|σ_k\|_1$. Then $r_0=1$, $r_{-k}=r_k$ and all $r_k\le1$. Averaging the fusion residual against $\overline{χ_k(a+b)}$ yields

$$
\|F(σ_k\otimes σ_k)-σ_k\|_1\le2ε,\qquad
r_k(1-r_k)\le2ε.
$$

The second inequality uses multiplicativity of the trace norm on tensor products and contractivity even for non-Hermitian inputs. To verify the latter, the adjoint of F maps a unitary U to an operator of norm at most one by the unital completely positive Schwarz inequality. Equivalently its Kraus isometry compresses $U\otimes I$. Duality against unitaries proves the claim.

Thus each mode is either small ($r_k\le h$) or large ($r_k\ge1-h$). Let H consist of large modes. To see closure, choose a unitary $U_k$ satisfying $\operatorname{tr}(U_k σ_k)=r_k$ using the polar decomposition. In the normalized direct sum of Hilbert–Schmidt spaces with uniform average over a, the vectors $v_a=\sqrt{ρ_a}$ and $(W_k v)_a=\overline{χ_k(a)}U_k v_a$ have squared distance $2(1-r_k)$. Hence $\|W_kW_l v-v\|\le2\sqrt{2h}$ for large k,l. Taking the real part of the overlap shows $r_{k+l}\ge1-4h>h$ for $h<1/5$. Thus H is a subgroup. The sufficient threshold 0.08 is conservative.

Write $m=|H|$ and $τ_j$ for the mean state with $a\equiv j\pmod m$. The surviving frequencies of this quotient are exactly H. The pretty-good measurement on the quotient uses effects $S^{-1/2}τ_j S^{-1/2}/m$ on the support of S. By Fourier Parseval its success is

$$
P_{\mathrm{PGM}}=\frac1m\sum_{k\in H}
\|S^{-1/4}σ_kS^{-1/4}\|_2^2
\ge \frac1m\sum_{k\in H}r_k^2\ge B_m.
$$

Here $\|\cdot\|_2$ is Hilbert–Schmidt norm. The first inequality follows by Schatten Hölder with outer factors $S^{1/4}$ of 4-norm one. For any measurement, $τ_j\le I$ implies success at most $d/m$. This proves the dimension claim. For pointwise decoding, sample b uniformly, prepare $ρ_b$ locally, fuse, apply this measurement, then subtract b modulo m. The ideal shifted state gives average success $P_{\mathrm{PGM}}$ for every a. Worst-pair fusion error reduces it by at most ε. Consequently labels in different classes have trace distance at least $\max(0,2(B_m-ε)-1)$ in that setting.

At zero error every small mode vanishes. Fourier inversion identifies states within each coset, and perfect measurement forces orthogonal supports between cosets. This proves necessity. The argument is a direct derivation. For background on discrimination and the measurement see [Barnett and Croke](https://arxiv.org/abs/0810.1970) and [Montanaro](https://arxiv.org/abs/1908.08312).

## How much information can survive inside the quotient?

For each integer $n\ge2$, a further bound on the mean within-class error is

$$
\mathbb E_a D(ρ_a,τ_{a\bmod m})
\le 2(n-1)ε+\tfrac12\min\{(q-m)h^n, d h^{n-2}\}.
$$

To prove this, take n independent uniform labels, fuse left to right and average the output conditioned on total label a. Call the result $ω_a$. By contractivity and telescoping, $\mathbb E_a D(ω_a,ρ_a)\le(n-1)ε$, since at each stage the ideal partial sum and next input are independent uniform labels. Every Fourier coefficient of the resulting family is the n-input channel applied to $σ_k^{\otimes n}$, hence has trace norm at most $r_k^n$. Removing its coset average removes exactly the large modes and leaves a distance at most $\tfrac12\sum_{k\notin H}r_k^n$. Applying the Parseval argument to all q labels gives $\sum_k r_k^2\le d$. This yields both displayed bounds by a triangle inequality and convexity. The exponent zero is interpreted as factor one. With worst-pair ε the same estimate holds for every a, by induction for each fixed input tuple. The bound can be loose and should be capped at one.

For example take q=257 and $ε=0.01$. A nontrivial large mode forces $m=257$ by primality and requires $d\ge247$. In a qubit all but the constant mode must be small. Taking n=3 gives mean distance to the global average at most $0.04+128h^3<0.042$. A family of distinct but nearly identical states remains possible.

## A sharp two-label test

Use $ρ_a=(I+xX+(-1)^a rZ)/2$, with $0\le r\le1$, $x^2+r^2\le1$. Apply CNOT with the first register controlling, discard that control, and retain the target. The target has Bloch vector $(x,0,(-1)^{a+b}r^2)$, so every pair has error $r(1-r)/2$. Since $r_1=r$, the Fourier inequality is sharp for every r, including pure nonorthogonal states on the circle $x^2+r^2=1$ and mixed noncommuting pairs inside it. At r=1/2 this includes the loss of the spectral gap at ε=1/8. This witness does not establish sharpness of the dimension estimate or the subgroup threshold.

Run `python3 robust.py` to recompute robust.json. The code explicitly permutes tensor-product matrices and traces the control for 30 binary instances. It separately computes 120 diagonal cyclic codes with modular addition and tunable common noise, checks the quotient, Fourier bounds and measurement success, and includes degenerate one-class codes. These are finite-dimensional checks, not a substitute for the proof.

This theorem assumes normalized deterministic output from a single fixed channel. Postselection, label-dependent programs, correlated input preparation, and external access to histories change its premises. The ability to carry a phase or copy a known shift rule alone imposes no such two-input requirement.


# A topological obstruction that survives errors

A continuously wound phase need not be a reusable operand. There is a quantitative way to say this without assuming uniformly spaced phases, a constant rotation rate, or any particular Hamiltonian.

Let $\theta\mapsto\rho_\theta$ be a continuous qubit family on the circle. Suppose the projection of its Bloch vector onto the equatorial plane never vanishes, has radius at least v and winds a nonzero number of times. One deterministic channel must approximate $\rho_{\theta+\phi}$ from independent $\rho_\theta,\rho_\phi$ for every pair. Let $\varepsilon$ denote its worst trace-distance error. Then for $\varepsilon<0.08$,
$$
v\le 8\varepsilon+h,\qquad h=(1-\sqrt{1-8\varepsilon})/2 .
$$
In particular **every pure equatorial winding**, however uneven, requires error at least 0.08. This is a lower bound, with no claim of sharpness. For the uniform standard phase the sharp value is $1/4$ from the two-input fidelity bound and its equatorial attaining channel.

**Proof by refinement.** Restrict the very same channel and state family to each prime-order grid with prime $q\ge5$. The robust Fourier theorem forces the large-mode subgroup to have size one, since otherwise the required dimension exceeds two. In the n-input smoothing proof use $n=3$ and subtract the constant term $r_0^2=1$ from $\sum r_k^2\le d$. This gives a pointwise distance at most $4\varepsilon+h/2$ to the grid mean. Any two states on the grid are therefore within $8\varepsilon+h$ of one another. Arbitrarily fine prime grids and continuity extend that diameter bound to the whole family. A nonzero winding visits opposite directions, since omitting any direction allows a continuous single-valued angle and hence winding zero. These projections are at least $2v$ apart in Bloch coordinates, implying trace distance at least v. This proves the claim.

More generally every continuous finite-dimensional **exact** circle adder has a constant state family. Take primes larger than the support dimension and use exact closure on each grid. Every grid collapses to its zero label. By continuity so does the circle. The same reasoning applies coordinatewise on a torus. A torus of input labels, a winding of observed states and a reusable family of winding-changing gates are three different physical specifications.

**What this says about the proposed light model.** A field could carry a winding observable, and its time evolution could realize a known transformation. Establishing intrinsic arithmetic would still require specifying independent preparations, a physical interaction that composes them, a way to supply a fresh output, and observations that distinguish rival mechanisms. The quantum-channel assumptions here describe one possible interface. They do not follow from the [electromagnetic geometry preprint](https://zenodo.org/records/24616012). None of these calculations derives spacetime from light or establishes a connection to absolute shtukas.


# Multiplication with an absorbing zero admits overlapping codes

We require one fixed deterministic quantum channel F to send two independent inputs $ρ_x\otimes ρ_y$ to $ρ_{xy}$ exactly, with the same input and output alphabet and no postselection. Equality refers to density matrices. A random classical output with the prescribed law is a valid mixed output. Such a channel need not reveal the label in an individual run. All positive constructions below are classical stochastic kernels implemented by measuring in one basis and preparing the output distribution.

## Smallest counterexample

Take $ρ_1=|0\rangle\langle0|$, $ρ_0=I/2$. Measure both bits and output XOR. Two fixed zeros yield a fixed zero. Whenever one bit is independently fair, their parity is fair. This is AND on the encoded labels, even though the trace distance of the two code states is only 1/2. Their optimal equal-prior single-copy discrimination probability is 3/4. Multiplication alone therefore cannot force orthogonality in the mixed case.

## Exact classification of the two-state obstruction

Write R for the unit and Z for the absorber. If they differ, such an F exists **if and only if**

$$
Z=(1-α)R+αT,\qquad RT=0,\qquad 1/2\le α\le1
$$

for a density matrix T. In particular, distinct pure labels must be orthogonal, and all distinct admissible binary pairs commute.

**Necessity.** Let P project onto the support of R and $Q=I-P$. Put $α=\operatorname{tr}(QZ)$. Fuse n independent registers by any fixed binary tree. All R give R. Replacing exactly one R by Z at a uniformly random position gives Z. For any state A write $L_n(A)$ for the input mixture with one such replacement by A, extending linearly to arbitrary operators. We show that

$$
\lim_{n\to\infty}D(L_n(Z),R^{\otimes n})=α.
$$

The lower bound follows by measuring whether any register lies outside P. For the upper bound put $B=Z-QZQ- (1-α)R$. The part $L_n(QZQ)-αR^{\otimes n}$ has half trace norm α. To bound the rest split B into $B_1=PZP-(1-α)R$, $B_2=QZP$, and $B_2^\dagger$. Both $B_i$ have trace zero and $B_iP=B_i$. For any such X, set $S=R^{\otimes n}$. Using the inverse on its support,

$$
\|L_n(X)\|_1\le\|L_n(X)S^{-1/2}\|_2\|S^{1/2}\|_2
=\sqrt{\operatorname{tr}(XR^{-1}X^\dagger)/n}.
$$

Indeed the $n(n-1)$ cross terms vanish by the zero trace and right support condition. Trace norm is invariant under adjoint, so the off-diagonal term and its adjoint both vanish in the limit.

Contractivity through the tree now gives $D(Z,R)\le α$. The Q measurement gives the opposite inequality. Equality means Q captures the entire positive part of $Z-R$ and none of its negative part, by the positive/negative spectral decomposition. Hence $QZP=0$ and $PZP\le R$. If α=0 the states are equal. If α=1 they are orthogonal. Otherwise write $Z=(1-α)A+αT$ with A supported on P and T on Q. Since $A\le R/(1-α)$ and $F(R,R)=R$, both $F(A,R)$ and $F(R,A)$ are supported on P. The absorber identities force $F(T,R)=F(R,T)=T$ by comparing Q blocks, then $F(A,R)=F(R,A)=A$. The same one-defect argument for A in place of Z now implies $D(A,R)=0$. It uses only the one-defect identities. Finally $F(Z,Z)=Z$ implies

$$
F(T,T)=\frac{1-α}{α}R+\frac{2α-1}{α}T.
$$

Positivity forces $α\ge1/2$. Conversely measure P versus Q and prepare R on PP, T on the two mixed outcomes, and the displayed mixture on QQ. This proves the classification.

## Finite fields

In a field of size q greater than 2, assign one orthonormal basis state to each nonzero element. Let zero be the uniform mixture of those q-1 states. Measuring, multiplying the outcomes in the nonzero group, then preparing the resulting basis state works because multiplication by any nonzero element permutes that group. Thus q labels fit in q-1 dimensions, with distinct mixed zero overlapping every nonzero input. The zero/unit distance is $1-1/(q-1)$. At q=2 the uniform construction collapses both labels. Use the XOR counterexample instead. These constructions cannot supply an exact adder on the same overlapping states, as the additive group forces orthogonal supports for distinct labels.

## All integer moduli, including zero divisors

For $q=p^e$, reserve one basis flag T and one basis state per nonzero residue. All formulas in this section use probability vectors. Define η by placing weight $w_t=2^t/(2^e-1)$ uniformly on each valuation layer $t=0,\ldots,e-1$. Set $Z=ρ_0=(η+T)/2$, and encode every nonzero x by its basis vector. Define the kernel on nonzero basis pairs by $F(x,y)=ρ_{xy\bmod q}$, extending by bilinearity. Define the other columns by

$$
F(T,x)=F(x,T)=2Z-F(η,x),\qquad F(T,T)=F(η,η).
$$

For a unit x, $F(η,x)=η$ by invariance. For a nonzero nonunit of valuation s, multiplication maps each surviving layer t uniformly onto layer t+s because reduction of a uniform unit modulo a smaller power of p is uniform. The surviving distribution has density $2^{-s}\le1/2$ relative to η on those layers. The lost mass β, from $t+s\ge e$, produces βZ. Thus $F(η,x)\le η/2+Z\le 2Z$ coordinatewise. All columns are probabilities. The definitions give $F(Z,x)=Z$ for every nonzero x and $F(Z,T)=Z$ by averaging the first identity for $F(x,T)$ over η and using the second. This also gives $F(Z,Z)=Z$.

For any $q\ge2$, use the Chinese remainder decomposition, tensor the prime-power codes and apply the channels componentwise. The code is injective and zero overlaps every other codeword. Associativity holds on the encoded labels. The construction does not assert that two unknown copies can be extracted from one, or that a single output reveals an exact classical answer.

## Computational check and scope

Run `python3 absorber.py`. Using exact rational probabilities, it verifies positivity and normalization of every kernel column and the full output distribution for all 9,669 ordered pairs across 15 prime-power alphabets. It separately checks 62,353 Chinese remainder identities for moduli 12, 72, 80 and 225. The general result rests on the proof. The circuits encode a known multiplication rule, so they test logical necessity rather than spontaneous emergence.


# Exact tradeoff for redundant continuous phase addition

The impossibility of perfect closure leaves a practical question. How good can a device be if it consumes r copies of each of two independent phases to deliver one sum? The following solution holds for continuous uniform phases and also for every equally spaced alphabet with $q\ge r+2$. It gives the optimal uniform guarantee as well as the uniform-input optimum. All copies on one side share the same phase. This differs from adding $2r$ independent phases.

In the symmetric Hamming basis, input components have squared masses
$$
m_{ij}=4^{-r}\binom ri\binom rj,\qquad 0\le i,j\le r .
$$
Split this square into paths of fixed $d=i-j$, ordered by increasing i. Write $A_d,B_d$ for the sums of masses on the two alternating vertex sets, ordered with $A_d\ge B_d$. Then
$$
P_{\mathrm{exact}}=1-2^{-r},\qquad
F_{\mathrm{det}}=\tfrac12+\sum_d\sqrt{A_dB_d}.
$$
In particular at q=11 with five copies each, an exact sum can succeed with probability 0.96875 on **every** pair. The best exact product at this same resource succeeds on its hardest pair with probability about 0.00008142. The input geometry and alphabet are identical.

## Why a path appears

Let U and V be the two output rows of the accepted dilation, with vector entries in its environment. Average the signed score against the target sum phase. Only neighboring vertices $(i,j)$ and $(i+1,j+1)$ survive. At $q\ge r+2$ there is no wraparound at this displacement. Each edge contributes at most twice the geometric mean of the masses allocated to its endpoints, by Cauchy–Schwarz on the corresponding environment vectors. At a vertex of mass m the two allocations are $m\|U_{ij}\|^2$ to the next edge and $m\|V_{ij}\|^2$ to the previous one. Their sum is at most m. Missing edges give no score.

Let $a_d,b_d$ be accepted masses on the two respective parities, including any allocations to missing edges. Another Cauchy–Schwarz bound across edges gives
$$
p=\sum_d(a_d+b_d),\qquad
p(2F-1)\le 2\sum_d\sqrt{a_db_d},\qquad
0\le a_d\le A_d,\quad 0\le b_d\le B_d.
$$
For deterministic operation all masses are used. For exact acceptance every path must have equal accepted masses on its two sides, by the arithmetic-geometric mean inequality. The maximal exact rate is therefore at most $2\sum_d B_d$.

## Attainment by a proportional splitting rule

The positive masses along each path are log-concave, from the successive binomial ratios. There is a probability distribution on the edges whose vertex marginals on either parity are the original masses normalized separately on that parity. To see this write $E_k=m_{2k}, O_k=m_{2k+1}$ along the path starting at vertex zero. The ratios $O_k/E_k$ decrease and $O_{k-1}/E_k$ increase wherever defined. With zero extension at the ends this implies the normalized cumulative inequalities
$$
F_O(k-1)\le F_E(k)\le F_O(k).
$$
Indeed a decreasing likelihood ratio crosses one at most once from above after normalization, so its cumulative difference is nonnegative. The increasing ratio gives the reverse comparison, including any end mass supported only on the shifted side. Sample both indices with the same uniform quantile. An even index k pairs only with odd index k or $k-1$, precisely the adjacent edges.

For each edge of probability t allocate $ta_d$ from its A vertex and $tb_d$ from its B vertex. This respects every capacity. Use a distinct Kraus operator per edge, mapping the earlier basis vector to zero-bit output and the later one to one-bit output, each amplitude scaled by the square root of allocated mass divided by original mass. The sum of the Kraus effects is diagonal and at most identity. Every contribution has the desired relative phase, so the bound is attained with identical score and acceptance on every tuple. A singleton can be accepted into a fixed basis state if needed. This proves both optima.

For the **full tradeoff**, accept equal masses up to $p_*=2\sum_d B_d$. Above that rate put $b_d=B_d$ and $a_d=\min(A_d,tB_d)$ on nonsingletons, increasing $t\ge1$ to reach the desired p. Fill isolated vertices only after these paths are full. To verify optimality, at fixed accepted path mass x the best contribution is x up to $2B_d$ and $2\sqrt{B_d(x-B_d)}$ afterwards until capacity. This is concave. Equal marginal gain $1/\sqrt t$ gives exactly the displayed allocation, with zero marginal gain for isolated vertices. Rejected probability can always be completed by a failure flag.

## Exponential accuracy with a sharp leading term

Write $M_d=A_d+B_d$, $\Delta_d=A_d-B_d$. Vandermonde convolution gives $4^r M_d=\binom{2r}{r+d}$. The alternating coefficient identity from the redundant addition proof gives $4^r\Delta_d=\binom r{(r+d)/2}$ when $r+d$ is even and zero otherwise. Thus $\sum_d\Delta_d=2^{-r}$, proving the exact acceptance formula. The deterministic loss is
$$
1-F_{\mathrm{det}}=\sum_d\frac{\Delta_d^2}{2M_d(1+\sqrt{1-(\Delta_d/M_d)^2})}.
$$
The sum of $\Delta_d^2/M_d$ is $1/\binom{2r}r$. Indeed for $r+d=2k$, cancel factorials and sum the convolution of $\binom{2k}k$ and $\binom{2(r-k)}{r-k}$, whose generating function is $(1-4x)^{-1}$.

On the two singleton diagonals $\Delta_d/M_d=1$. On all interior diagonals the ratio is at most $1/(2r-1)$, since the successive nonzero ratio values change by the factor $(2k+1)/(2r-2k-1)$ and are symmetric. Expanding the preceding expression on the interior and accounting for the singleton correction exactly gives
$$
1-F_{\mathrm{det}}=\frac{1}{4\binom{2r}r}+\frac{1}{2\cdot4^r}
+O\left(\frac{1}{r^2\binom{2r}r}\right)
\sim\frac{\sqrt{\pi r}}{4^{r+1}} .
$$
This sharpens what one would infer by independently trying r two-qubit projections and outputting a random state if they all fail. Such repetition is optimal for exact heralded success. It loses $2^{-r-1}$ in deterministic fidelity. Joint processing uses the remaining coherence more effectively.

|Copies each|Exact acceptance|Optimal deterministic fidelity|Independent retry fidelity|
|---:|---:|---:|---:|
|1|0.5|0.75|0.75|
|2|0.75|0.926777|0.875|
|3|0.875|0.979640|0.9375|
|5|0.96875|0.998519|0.984375|
|10|0.999023|0.99999817|0.999512|

The replication script chain.py checks exact integer edge allocations, independent greedy matching and both binomial identities for 43 copy counts through 128. A separate dynamic program maximizes the deterministic path score over 161 allocation angles per vertex for r through ten. Its worst absolute discrepancy is below $0.000004$. These are consistency checks. The continuum optimum follows from the proof.


# When redundant phase records allow exact addition

Let $q\ge 2$, $\omega=e^{2\pi i/q}$ and $|\psi_a\rangle=(|0\rangle+\omega^a|1\rangle)/\sqrt{2}$. One fixed deterministic completely positive trace-preserving channel receives $r$ independent copies **of each** input and must return one exact $|\psi_{a+b}\rangle$ for every pair modulo q. The channel may use arbitrary joint operations with a known phase reference. No label access, heralding, or reuse of discarded inputs is allowed.

**Result.** Two labels need one copy per side. Even $q\ge4$ admit no finite r. For odd q the exact minimum $r_*(q)$ is computable by the integer test below, and

$$
r_*(q)=c_*q+O(\log q),\qquad c_*=(2p_*-1)^{-1}=1.28214288767\ldots,
\qquad H_2(p_*)=1/2,\quad 1/2<p_*<1.
$$

Here $H_2$ is binary entropy in bits. The argument uses standard Gram matrix conversion, Fourier analysis and elementary binomial estimates. The asymptotic estimate below is a derivation for this model, with no claim of priority.

## Exact criterion and the parity obstruction

Let $p_i=2^{-r}\sum_{k\equiv i\pmod q}\binom rk$, taking k from 0 to r. Feasibility is equivalent to a nonnegative array on the cyclic square satisfying

$$
p_i p_j=(w_{ij}+w_{i-1,j-1})/2 .
$$

To see this, dilate a channel to an isometry. Pure outputs force every image vector to factor as that output times a normalized environment vector, absorbing phases into the latter. Thus the input Gram matrix must equal the entrywise product of the target Gram matrix and a positive semidefinite environment Gram matrix with unit diagonal. Conversely, identical Gram matrices give an isometry between the two spans, extendible after enlarging the environment. Tracing it out implements the channel. See [Chefles, Jozsa and Winter](https://arxiv.org/abs/quant-ph/0307227).

Average the environment matrix over simultaneous translations of its two pair-label indices by the same element of $(\mathbb Z/q)^2$. Both other Gram matrices depend only on label differences, so this preserves the factorization and positivity. A translation-invariant environment matrix is diagonal in the Fourier basis, with kernel $\sum w_{ij}\omega^{iu+jv}$ at label difference $(u,v)$. Its coefficients are the eigenvalues divided by $q^2$ and sum to one. The input kernel is $[(1+\omega^u)(1+\omega^v)/4]^r$. The target kernel is $(1+\omega^{u+v})/2$. Comparing Fourier coefficients gives the stated equation. Conversely the equation ensures normalization, so any nonnegative solution supplies the required environment.

At even $q\ge4$, the labels $(0,0)$ and $(1,q/2-1)$ have nonorthogonal inputs for every finite r and orthogonal targets. The Gram equation forbids this. At q=2 the input letters themselves are orthogonal, making classical XOR available.

For odd q the cyclic diagonal shift has odd order. Alternating inversion gives the unique solution

$$
w_{ij}=\sum_{k=0}^{q-1}(-1)^k p_{i-k}p_{j-k}.
$$

Feasibility persists with extra copies by discarding them. For fixed q the binomial residue distribution tends to uniformity, since all nonconstant Fourier coefficients decay geometrically. The limiting weights are strictly positive. This proves finite eventual feasibility. No finite number of copies permits perfect classical label identification for odd q, so a successful exact channel here cannot first measure and then prepare. Indeed outcomes used to prepare different pure targets must be disjoint, which would perfectly discriminate nonorthogonal inputs.

## Sharp leading-order threshold

Write $B_i=\binom ri$ on $0\le i\le r$ and zero elsewhere. Work with unnormalized masses $M_{ij}=B_iB_j$, folded by summing over equal residues. Write W for the scaled solution $4^r w$. Its recurrence is $W_{ij}+W_{i-1,j-1}=2\overline M_{ij}$, with a bar denoting folding. A key identity on the unfolded diagonal $i=j+d$ is

$$
\left|\sum_j(-1)^j B_{j+d} B_j\right|
=\left|x^d (`1+x`)^r(1-x^{-1})^r\right|
=\begin{cases}\binom{r}{(r+d)/2}& r+d\text{ even},\\0& r+d\text{ odd}.\end{cases}
$$

The last Laurent polynomial is $(x-x^{-1})^r$. In particular the sum of these absolute imbalances over all diagonals is $2^r$.

**Sufficiency.** Before folding, construct a nonnegative provisional solution U. On each diagonal write $m_j=B_{j+d}B_j$, with mode at the real midpoint $(r-d)/2$, and $h=\lfloor(r-d)/2\rfloor$. Put

$$
U_{j+d,j}=\begin{cases}
2(m_j-m_{j-1}+m_{j-2}-\cdots),&j\le h,\\
2(m_{j+1}-m_{j+2}+m_{j+3}-\cdots),&j>h .
\end{cases}
$$

The finite alternating sums are nonnegative by monotonicity away from the center. The recurrence holds except at $j=h+1$, where the defect has magnitude twice the absolute imbalance above. Folding sums the defects with total absolute mass at most $2^{r+1}$. The inverse of identity plus the cyclic shift has entries of magnitude at most $1/2$, so correcting the defective recurrence changes each folded weight by at most $2^r$.

For $r\ge q+2$, each residue pair has a lift i,j with both coordinates within $q/2$ of $(r-1)/2$. The leading mass in U there uses either $(i,j)$ or $(i+1,j+1)$, both within $(q+1)/2$ of the binomial center coordinatewise. The leading term exceeds the next by at least a fraction $1/(r+1)^2$ of itself. Indeed on the left the ratio is $ij/[(r-i+1)(r-j+1)]<1$, and on the right use the analogous forward ratio starting strictly beyond the center. Both have integer denominators at most $(r+1)^2$. The remaining alternating terms contribute nonnegatively in pairs. With $p_+=1/2+(q+1)/(2r)$ this yields

$$
\overline U_{ij}\ge \frac{2}{(r+1)^4}2^{2rH_2(p_+)}.
$$

We used $2^{rH_2(k/r)}/(r+1)\le B_k\le 2^{rH_2(k/r)}$, obtained by bounding the mode probability of a binomial with parameter k/r between $1/(r+1)$ and 1. Whenever the lower bound on U exceeds $2^r$ all corrected weights are positive.

**Necessity.** Let $d=0$ for even r and $d=1$ for odd r. The unfolded alternating mass is then at least $2^r/(r+1)$. Choose q consecutive j from $L=\lfloor(r-q+1)/2\rfloor$ through $H=L+q-1$. For odd q the alternating sum of the folded recurrence from L through H cancels all interior terms and leaves twice the same boundary weight. Thus the absolute alternating sum of folded masses on this window is $|W_{H+d,H}|$, at most $2\overline M_{H+d,H}$ if W is nonnegative.

For $r\ge q+2$, $q\ge5$, define $p_-=1/2+(q-4)/(2r)$ and $D=2^{2rH_2(p_-)}$. Each boundary mass contribution is at most D because all lifts of the two boundary coordinates are at least $(q-4)/2$ from the center. Each omitted diagonal term outside the window obeys the same bound. Each off-diagonal alias has $i-j\equiv d\pmod q$ but $i-j\ne d$, hence $|i-j|\ge q-1$. Its mass is at most D by concavity and symmetry of entropy, since at a fixed separation the sum of the two entropies is maximized at a centered pair. The boundary, omitted terms and aliases each count at most $(r+1)^2$ contributions. Consequently feasibility requires

$$
2^r/(r+1)\le 4(r+1)^2\,2^{2rH_2(p_-)} .
$$

**Combining the bounds.** The exponent difference $2rH_2(1/2+q/(2r))-r$ vanishes at $r=c_*q$. Its derivative in r there is $-H_2'(p_*)/c_*>0$. Replacing q by $q+1$ or $q-4$ shifts the exponent by a bounded amount near that ratio. Taking r to be the nearest integer to $c_*q\pm K\log_2 q$ for sufficiently large fixed K therefore dominates all polynomial factors on the corresponding sides. Both test values eventually exceed $q+2$. Monotonicity in r gives the claimed two-sided asymptotic, including smaller untested r.

## Exact checks and the resource caveat

|Odd q|3|5|7|9|11|13|15|17|19|31|63|127|255|511|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Minimum r per side|3|5|9|11|14|16|19|21|25|40|81|163|327|657|

Run python3 redundancy.py to regenerate redundancy.json. For each modulus the file stores an exact negative witness at the preceding r and the minimum scaled weight at the first feasible r. The script checks normalization, cyclic closure, direct alternating inversion for small instances, and the diagonal identity for r up to 50. Larger moduli use monotonicity and binary search. The thresholds are exact integer calculations. The asymptotic argument above is separate.

This experiment consumes r copies of each input to produce **one** output. It does not supply r fresh copies for the next gate. In fact a channel trying to keep all r copies on output is impossible for odd $q\ge3$. In a Gram factorization compare labels differing only in the first coordinate by 1. Their target overlap then equals their nonzero input overlap, forcing the corresponding environment vectors to agree. The same argument holds along the second coordinate. Connectivity forces a constant environment. But the labels $(0,0)$ and $(1,-1)$ have the same target and distinct nonparallel inputs, a contradiction. The same reasoning applies to equal-rate conversion at any positive r. A finite threshold for one exact sum and the ability to close a reusable arithmetic interface are logically different claims.


# A logarithmic correction to the exact addition threshold

For odd q, let $r_*(q)$ denote the least number of copies **per operand** permitting one exact deterministic output in the phase-addition model. Let $H$ denote binary entropy in bits, let $p_*>1/2$ solve $H(p_*)=1/2$, and set $c=(2p_*-1)^{-1}$. Then

$$
\boxed{r_*(q)=c q+\beta\log_2 q+O(1),\qquad
\beta=\frac{c}{2\log_2(p_*/(1-p_*))}.}
$$

Here $c=1.2821428876704\ldots$ and $\beta=0.21256451034745\ldots$. This strengthens the leading-order estimate in the preceding proof. The bounded remainder is not asserted to converge. The mechanism is a competition between a central binomial imbalance, of order $2^r/\sqrt r$, and a product of two boundary masses, of order $2^{2rH(p)}/r$. Their different powers of r force the logarithm.

## Two scales

Use the exact Fourier positivity criterion of the addition chapter. Write $B_i=\binom ri$ on $0\le i\le r$ and zero elsewhere, $M_{ij}=B_iB_j$, and let a bar denote summation over all lifts of a residue pair modulo q. Feasibility is equivalent to nonnegativity of the unique cyclic solution
$$
W_{ij}+W_{i-1,j-1}=2\overline M_{ij}.
$$
It suffices to investigate $5/4\le r/q\le 4/3$, since the two test points used below eventually lie in this interval and extra copies can be discarded. All implicit constants are uniform there for sufficiently large odd q. Put
$$
p=\frac12+\frac{q}{2r},\qquad
A=\frac{2^r}{\sqrt r},\qquad D=\frac{2^{2rH(p)}}{r}.
$$
We prove that feasibility requires $A\le K_1D$, and $D>K_2 A$ suffices, for fixed positive constants.

By Stirling's estimates, for $k/r$ bounded away from zero and one, $B_k$ lies between constant multiples of $2^{rH(k/r)}/\sqrt r$. In particular moving either boundary index $r/2\pm q/2$ by a bounded number of lattice units changes this scale by at most a constant factor. By symmetry and unimodality, $B_i B_j=O(D)$ whenever both indices have distance at least $q/2-O(1)$ from $r/2$. The same bound holds if $|i-j|\ge q-1$. Indeed, at fixed separation the product is maximized when the indices straddle the midpoint as symmetrically as possible, by log-concavity and symmetry. At such a maximizer both distances are at least $q/2-1$. These arguments avoid applying a uniform interior Stirling estimate at an endpoint.

For each diagonal the imbalance
$$
I_d=\sum_j(-1)^j B_{j+d}B_j
$$
has magnitude $\binom{r}{(r+d)/2}$ when $r+d$ is even and zero otherwise, by expanding $(x-x^{-1})^r$. Thus every $|I_d|=O(A)$ and choosing $d=0$ for even r or 1 for odd r gives $|I_d|$ bounded below by a positive constant times A.

## Necessity by signed cancellation

Fix that central d. Write $q=2k+1$, $L=\lfloor r/2\rfloor-k$, $J=L+q-1$. Summing the recurrence with signs $(-1)^{j-L}$ on $L\le j\le J$ cancels the interior and gives
$$
\sum_{j=L}^J(-1)^{j-L}\overline M_{j+d,j}=W_{J+d,J}.
$$
If feasible this belongs to $[0,2\overline M_{J+d,J}]$. Every lift of each boundary coordinate has distance at least $q/2-2$ from the binomial center. Each has only a bounded number of lifts in the support, so the right-hand side is $O(D)$.

Expand the left-hand side into intervals of terms $B_{j+d+nq} B_{j+mq}$ with integers n,m. Only boundedly many pairs contribute because $r/q$ is bounded. The primary interval $n=m=0$ agrees with $(-1)^L I_d$ up to two omitted tails. In either tail both coordinates are at distance at least $q/2-2$ from the center. The same is true for $n=m\ne0$ within the chosen window. For $n\ne m$ the separation is at least $q-1$. Thus every individual term in these error intervals is $O(D)$.

Crucially, each interval is alternating in sign with unimodal absolute values. The products are log-concave on an interval of support. Splitting at a mode and pairing terms on each side bounds the absolute sum by twice the maximum term, with no factor of q. There are only boundedly many intervals. Hence $|I_d|=O(D)$, proving necessity.

## Sufficiency by choosing lifts at the corners

On the unfolded diagonal $i=j+d$, put $m_j=B_{j+d}B_j$ and $h=\lfloor(r-d)/2\rfloor$. Use the nonnegative provisional solution
$$
U_{j+d,j}=\begin{cases}
2(m_j-m_{j-1}+\cdots),& j\le h,\\
2(m_{j+1}-m_{j+2}+\cdots),& j>h.
\end{cases}
$$
Its recurrence defect is confined to $j=h+1$ and has magnitude $2|I_d|$. **Only diagonals in one residue class can affect a given folded weight.** There are at most $1+\lfloor2r/q\rfloor$ such diagonals with $|d|\le r$. The inverse on an odd cyclic diagonal has entries of magnitude $1/2$. Hence $|W_{ij}-\overline U_{ij}|=O(A)$ uniformly.

We show that every folded U is bounded below by a positive constant times D. First choose lifts i,j nearest $r/2$, breaking ties arbitrarily. Write
$$
s=q/2-|i-r/2|,\qquad t=q/2-|j-r/2|.
$$
These numbers lie in $[0,q/2]$. The leading term of U uses either $(i,j)$ or $(i+1,j+1)$. All candidate indices stay uniformly in the interior of the binomial support, even after the alternative lifts below. A unit step changes masses by bounded factors in this region.

**Away from a corner.** Concavity along the chord from $p$ to $1/2$ yields
$$
rH(i/r)\ge rH(p)+\lambda s,\qquad
\lambda=2(r/q)(1-H(p)).
$$
The same holds with j,t. The infimum of $\lambda$ over the stated ratio range is positive. Therefore the leading mass is at least a constant times $D 2^{\lambda(s+t)}$. The first alternating difference retains at least a fraction $(r+1)^{-2}$ of that mass. On the left the second-to-first ratio is $ij/[(r-i+1)(r-j+1)]<1$ since $i+j\le r$. On the right it is $(r-i-1)(r-j-1)/[(i+2)(j+2)]<1$ since $i+j>r$. Both have integer denominators at most $(r+1)^2$, and all further terms contribute nonnegatively in pairs. If $s+t\ge K\log_2 r$ with $K>2/\inf\lambda$, this proves the desired lower bound.

**At a corner.** Otherwise both distances s,t are $O(\log r)$. For lifts on the same side of the center, both indices lie near the same edge. If they lie on opposite sides, translate the coordinate with the smaller of s,t by q toward the opposite edge, retaining its residue. After translation the two coordinates are on the same side. Their distances from the midpoint are $q/2+\min(s,t)$ and $q/2-\max(s,t)$. For either choice of same-side lifts, denote their signed inward displacements from that edge by $s',t'$. They satisfy $s'+t'\ge0$ and $|s'|+|t'|=O(\log r)$. By Taylor expansion and symmetry the sum of the two entropy exponents is
$$
2rH(p)-H'(p)(s'+t')+O((\log r)^2/r)\ge 2rH(p)-O(1).
$$
Since $H'(p)<0$, the linear correction cannot hurt. The leading mass is therefore bounded below by a constant times D. Both indices now lie near the lower edge or both near the upper edge. The second-to-first ratio in the appropriate alternating sum equals $((1-p)/p)^2+O(\log r/r)$, bounded uniformly below one. Thus a constant fraction of the leading mass survives. Since all lifts contribute nonnegatively, the same lower bound holds after folding. This finishes sufficiency.

## Extracting the threshold

Write $F(r,q)=2rH(p)-r$. Then
$$
\log_2(D/A)=F(r,q)-\tfrac12\log_2 r.
$$
At $r=cq$, F vanishes and its derivative in r is $b=-H'(p_*)/c>0$. Its second derivative is uniformly $O(1/q)$ in the ratio range. For $r=cq+(2b)^{-1}\log_2 q+u$ with bounded u,
$$
\log_2(D/A)=bu-\tfrac12\log_2 c+o(1).
$$
Choose a sufficiently large fixed positive and negative displacement, rounding outward to integer r. The two tests above give feasibility on the upper side and impossibility on the lower side. Monotonicity proves the announced expansion.

## Independent numerical check

The 59 entries in redundancy.json cover odd moduli from 3 to 511, with gaps beyond 101. I recomputed all 118 minima at the reported threshold and one copy below it. On each folded diagonal I propagated the recurrence backwards once starting with zero. The resulting affine map has slope -1, so its fixed point is half the output at zero. A second backward traversal from that exact integer fixed point recovered all weights. The minima matched the saved values exactly in every case. This verifies the numerical table independently of the forward traversal used by redundancy.py.

|q|Minimum r|Residual after subtracting both terms|
|---:|---:|---:|
|3|3|-1.183335|
|11|14|-0.838924|
|41|52|-1.706684|
|101|129|-1.911731|
|127|163|-1.317693|
|255|327|-1.645752|
|511|657|-0.087497|

The smallest and largest residuals were -2.201201 at q=81 and +0.010683 at q=447. Neither coefficient was fitted to these data. The observed range is not a certified bound for larger q. The coefficient of the logarithm is small, and a bounded remainder can mask it over this range. The proof, not the numerical trend, identifies the second term.

To repeat the check in the folder containing redundancy.json, save the following as a Python script or run it with standard Python 3.10+.

    import json, math
    rows = json.load(open('redundancy.json'))
    lo, hi = 0.5, 1.0
    for _ in range(52):
        p = (lo+hi)/2
        H = -p*math.log2(p)-(1-p)*math.log2(1-p)
        if H > 0.5:
            lo = p
        else:
            hi = p
    c = 1/(2*p-1)
    beta = c/(2*math.log2(p/(1-p)))
    residuals = []
    for row in rows:
        q = row['q']
        r0 = row['copies_per_side']
        residuals.append((r0-c*q-beta*math.log2(q), q))
        for r,key in [(r0,'minimum_numerator'),
                      (r0-1,'minimum_numerator_previous')]:
            P = [sum(math.comb(r,i) for i in range(j,r+1,q))
                 for j in range(q)]
            least = None
            for j in range(q):
                mass = [P[k]*P[(j+k)%q] for k in range(q)]
                w = 0
                for y in reversed(mass):
                    w = 2*y-w
                assert w%2 == 0
                start = w = w//2
                for y in reversed(mass):
                    w = 2*y-w
                    least = w if least is None else min(least,w)
                assert w == start
            assert least == row[key]
    print(len(rows), min(residuals), max(residuals))


# Exact product thresholds by outward-rounded certificates

Use $r$ copies per input of $|\psi_a\rangle=(|0\rangle+e^{2\pi i a/q}|1\rangle)/\sqrt2$ and require one exact $|\psi_{ab}\rangle$ by a deterministic channel for every input pair. The pure-state Gram criterion in the addition chapter applies. See [Chefles, Jozsa and Winter](https://arxiv.org/abs/quant-ph/0307227). Choose the real-overlap gauge $e^{-\pi i a/q}|\psi_a\rangle$ for each integer lift. For the target choose lift ab separately at each input pair. A different lift changes only a vector sign.

For odd q no output overlap vanishes. The only candidate environment Gram matrix is the real symmetric matrix

$$
W_{(a,b),(c,d)}=\frac{\cos^r(\pi(a-c)/q)\cos^r(\pi(b-d)/q)}{\cos(\pi(ab-cd)/q)} .
$$

Its diagonal is one. It supplies the required dilation exactly when positive semidefinite. Extra input copies may always be discarded, so testing two consecutive values bracketing a switch proves minimality.

|Odd q|Least r per side|First negative pivot at r-1 (1-based)|Negative pivot upper bound|Minimum pivot lower bound at r|
|---:|---:|---:|---:|---:|
|3|3|6|-0.715|0.787|
|5|11|20|-1.865|0.659|
|7|25|39|-0.175|0.588|
|9|45|59|-0.784|0.459|
|11|72|83|-0.818|0.393|

**Certificate method.** Run python3 certify.py in this directory. Entries are integer intervals in units of $2^{-192}$. The script encloses π using $16\arctan(1/5)-4\arctan(1/239)$ with alternating sums of lengths 68 and 69. This identity follows by tangent addition and checking the quadrant. Reduce cosine arguments by symmetry to $[0,\pi/2)$. Evaluate the Taylor series using rational arithmetic at both endpoints, bounding its tail between the partial sums through powers 72 and 74. Monotonicity on the enclosing interval and outward rounding give certified cosine bounds.

For each lexicographically ordered pair index k, require a strictly positive lower bound on the leading pivot before taking the Schur complement. For i,j after k the update is $A_{ij}\leftarrow A_{ij}-(A_{ki}/A_{kk})A_{kj}$, rounding both operations outwards. A strictly negative upper pivot bound following positive pivots certifies indefiniteness by congruence. All positive lower bounds certify positive definiteness. Each pivot interval is archived in certify.json. The program refuses to decide an interval containing zero. No such case occurs here. The integer thresholds above are verified by these sign checks, independently of a floating-point eigensolver.

**Parity.** For even $q\ge4$, $(0,q/2)$ and $(1,q/2)$ have nonorthogonal inputs for every finite r but orthogonal targets, excluding exact conversion. At q=2 one copy per side suffices by measuring in the X basis.

**Reusability.** For odd $q\ge3$, returning r copies at the same redundancy is impossible. The restriction b=1 forces all environment vectors on that row to coincide because the input and output vector overlaps there agree and are nonzero. Compare that row against (1,0). Its target is zero, so the ratio $\cos^r(\pi(a-1)/q)\cos^r(\pi/q)/\cos^r(\pi a/q)$ must be independent of a. At a=0 and 1 it is respectively $\cos^{2r}(\pi/q)$ and 1, impossible. Thus exact single-output transformation and preservation of the original input redundancy are distinct tasks.


# The asymptotic cost of an exact phase product

**A refinement for odd moduli.** In the same one-output model as the certificate chapter let $r_\times(q)$ be the least per-side copy count. The following argument gives a second-order term, with natural logarithms,

$$
r_\times(q)=\frac{2q^2}{\pi^2}\left[\log q+\log(2\lambda/\pi)\right]+O(q),
\qquad 2.78047778<\lambda<2.78047780.
$$

The additive constant inside brackets is approximately 0.57104007. The finite error estimates below are intentionally conservative. Small-q exact thresholds come from independent sign tests. This derivation is an internal mathematical result for the specified model, with no priority claim.

## Why local couplings matter

Write $c=\cos(\pi/q)$, $m=\sin(\pi/(2q))$, $u=c^r$, $s=u/m$. The two-label principal minor comparing $(0,(q-1)/2)$ with $(1,(q-1)/2)$ requires $s\le1$. This gives the leading lower bound. The more demanding test is collective positivity of the full environment matrix W.

Index W by $x=a-q/2$, $y=b-q/2$, using integer labels from 0 through q-1. Its diagonal is one. Adjacent horizontal labels have entry $-u/\sin(\pi y/q)$, and vertical labels interchange x,y. Retain all nearest neighbors including periodic seams and write

$$
W=I+sK_q+D .
$$

Horizontal entries of $K_q$ are $-m/\sin(\pi y/q)$ away from the seam. Multiply this by $(-1)^{r+b}$ across the horizontal seam because the difference of the lifted labels is q-1 instead of 1. The vertical rule interchanges a,b and x,y. All magnitudes are at most one.

For $s\le1$ and odd $q\ge129$, the symmetric residual obeys $\|D\|\le8/q$. Indeed, for cyclic distance $k\le(q-1)/2$, $\cos^r(k\pi/q)\le u^{k^2}$. This follows by integrating the increasing function $\tan(t)/t$ against t to bound $-\log\cos(t)$. A coordinate's contribution at distances at least two is at most $2L$ with $L=u^4/(1-u)$. All target denominator magnitudes are at least m. The absolute residual row sum is bounded by

$$
\frac{4u^2+4(1+2u)L+4L^2}{m}\le 8/q,
$$

using $u\le m\le\pi/(2q)$. This estimate also proves eventual feasibility at each fixed odd q by letting r grow and the off-diagonal entries decay.

## Limiting operator and a uniform error bound

On the half-integer square lattice $(\mathbb Z+1/2)^2$ let K have symmetric nearest-neighbor edge weights $-1/(2y)$ horizontally and $-1/(2x)$ vertically. Its absolute row sums are bounded by four. Parity of the sum of the coordinates conjugates K to -K, so $\lambda=\|K\|$ is also the top Rayleigh supremum of -K. Define $\lambda_q$ as the largest eigenvalue of $-K_q$.

For nonseam interior edges the difference of the two weights is bounded by $\pi^3/(48q)$: with $t=\pi|y|/q$ and $t_0=\pi/(2q)$ their unsigned ratio is $\operatorname{sinc}(t_0)/\operatorname{sinc}(t)$, where $\operatorname{sinc}(t)=\sin(t)/t$. This ratio lies between 1 and $1+\pi t^2/12$ by $\operatorname{sinc}(t)\ge2/\pi$ and $1-\operatorname{sinc}(t)\le t^2/6$. Multiply by $1/(2|y|)$ and use $|y|\le q/2$. The comparison on any interior square therefore costs at most $\pi^3/(12q)$ in norm.

For either operator and a normalized test vector, consider cuts around the square $|x|,|y|<R$ with integer $\lceil q/8\rceil\le R\le \lfloor q/4\rfloor$. There are at least $q/16$ choices. Each site belongs to the incident boundary layers of at most two cuts, hence some cut has total squared mass on those layers at most $32/q$. Removing the crossing edges changes the quadratic form by at most $64/q$: each site has at most two crossing edges, all weights have magnitude at most one, and $2|ab|\le|a|^2+|b|^2$. The outer block on either lattice has norm at most $2+4\pi/q$ by absolute row sums. At least one coordinate has magnitude at least $q/8$, making the two edges controlled by this coordinate at most $2\pi/q$ each, including the seams.

Apply the comparison in both directions, extending central test vectors by zero. Each Rayleigh supremum is at most the larger of the other supremum plus $\pi^3/(12q)$ and the outer bound, plus $64/q$. The numerical lower certificate $\lambda>2.78$ below exceeds $2+(4\pi+64)/q$ for $q\ge129$. Consequently

$$
|\lambda_q-\lambda|\le 67/q,
\qquad |\lambda_{\min}(W)-(1-s\lambda)|\le75/q .
$$

No convergence assumption about seam signs or a unique extremal eigenvector is needed.

## Threshold and the certificate for λ

For odd $q\ge129$, success requires $s\le(1+75/q)/\lambda$ and is guaranteed when $s\le(1-75/q)/\lambda$. Both comparison values are below one. Therefore the exact threshold lies between the ceilings of

$$
\frac{\log(\lambda/m)-\log(1+75/q)}{-\log c}
\quad\text{and}\quad
\frac{\log(\lambda/m)-\log(1-75/q)}{-\log c}.
$$

Expanding $m$ and $-\log c$ gives the claimed $O(q)$ remainder.

For the numerical constant, let $K_R$ denote the compression of K to $|x|,|y|<R$. Let B be diagonal there, containing at each site the sum of absolute edge weights crossing outside. Bounding each crossing by the sum of its two endpoint squares gives

$$
\lambda_{\max}(K_R)\le \lambda\le
\max\left\{\lambda_{\max}(K_R+B),2+\frac{2}{2R+1}\right\}.
$$

The second quantity in the maximum bounds the exterior block with its own added boundary diagonal: its row sums are no greater than the original absolute row sums there. On this lattice the two exterior directions controlled by the large coordinate each have magnitude at most $1/(2R+1)$.

At R=12, python3 spectral.py checks that $2.78047778 I-K_R$ has a negative pivot after 563 positive ones, while $2.78047780 I-K_R-B$ has all 576 strictly positive pivots. It uses exact rational entries enclosed by the certificate chapter's 192-bit dyadic arithmetic. The leading Schur eliminations preserve the half-bandwidth 24 because the pivot row has no entries further to the right. The archive spectral.json stores every pivot interval. This verifies the bracket for the infinite operator with no fitted extrapolation.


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

Two-input exact fusion has success 1/2 and produces another valid operand. A binary tree with one copy per leaf and no retries must win every one of its $N-1$ fusions. Its $2^{1-N}$ success is already optimal among all collective instruments. The deterministic optimal binary rule above sends equatorial coherence of visibilities $v,w$ to visibility $vw/2$. Applying it in any tree to noiseless inputs yields visibility $2^{1-N}$, also optimal for deterministic output. The encoded type survives while reliability declines. Buffering successful subtrees and preparing fresh leaves on failure changes the resource contract.

## Proposed experiment and finite-sample error budget

Use q=4 and N=2,3,4,5 in each of two arms, exact heralding and deterministic replacement. Generate fresh independent labels per shot with a trusted preparer. A device isolated from those settings performs the controlled-NOT fanout. Store the flag before revealing the target to a separate verifier. Equatorial projection can be implemented by an inverse target phase rotation followed by an X measurement. At q=4 these are signed X or Y tests. Randomize trial order, equalize preparation duration, and withhold all target-dependent signals until delivery of the output. Record missed preparations, losses and timeouts separately. Define an absent output as rejection in the heralded arm and a failed verification in the deterministic arm. No postselection on the verifier outcome is allowed.

| N | Ideal exact acceptance | Ideal deterministic fidelity | Ideal signed score, both arms |
|---:|---:|---:|---:|
| 2 | 1/2 | 3/4 | 1/2 |
| 3 | 1/4 | 5/8 | 1/4 |
| 4 | 1/8 | 9/16 | 1/8 |
| 5 | 1/16 | 17/32 | 1/16 |

**Primary statistic.** Score each attempt +1 for accepted and correct, -1 for accepted and incorrect, and 0 for rejected. Its expectation is exactly $p(2F_{\mathrm{cond}}-1)$. The single statistic avoids dividing by a small random acceptance rate. Report the flag fraction and accepted fidelity separately to distinguish the two implementations. At M=65,536 independent shots per arm and N, the one-sided Hoeffding margin $\sqrt{2\log(8/0.05)/M}$ is about 0.01245. With eight predeclared tests the chance of any spurious upper-bound violation is at most 5% under the ideal assumptions. A deficit alone does not falsify an upper bound. If independent calibration bounds the absolute score bias by b, add b to that margin. For example an input trace-distance error at most δ per joint preparation and verifier effect error at most ε in operator norm contribute at most $2δ+2ε$ in total. If those bounds are estimated statistically, allocate separate confidence error to calibration. A statistically significant excess calls first for checks of information leakage, correlated inputs, extra copies and selection bias.

**Imperfections and controls.** For independent dephasing with equatorial visibilities $v_j$ and unchanged populations, the ideal fanout still accepts with probability $p_*$. The exact arm now has conditional fidelity $(1+\prod_jv_j)/2$ and the deterministic arm $(1+p_*\prod_jv_j)/2$. These follow by multiplying the corner coherences. An independently randomized hidden phase on one input should reduce the signed mean to zero. A q=2 measure-and-prepare arm tests the orthogonal boundary. Neither control is included in the eight primary tests. No hardware trials have been performed.


# Independent check of deterministic phase multiplication

**Verdict.** Both optima hold for uniform independent labels in $\mathbb Z/q$, $q\ge3$, one copy of each input, a fixed phase reference, and unrestricted deterministic joint processing to one qubit. Fidelity here is target overlap, the squared Uhlmann convention. The measure-and-prepare bound allows arbitrary joint input POVMs and arbitrary output qubit states.

Let $z=e^{2\pi i/q}$, $c=\Re z$, $s=\Im z$, $h=1+c$. Write $\rho_{ab}^{\mathrm{in}}$ for the product of the two specified pure-state projectors. Define

$$
B=4q\,\mathbb E[z^{-ab}\rho_{ab}^{\mathrm{in}}]=A+iD,
\qquad A=A^\dagger,\quad D=D^\dagger .
$$

For two-bit indices u,v the entry is $z^{(u_1-v_1)(u_2-v_2)}$. Indeed summing over b enforces $a=u_2-v_2$ modulo q. This also works for composite q. Simultaneously complementing both indices preserves every entry, so B commutes with $X\otimes X$. In the two parity bases $(|00\rangle\pm|11\rangle,|01\rangle\pm|10\rangle)/\sqrt2$ the blocks are

$$
B_+=hI+2X+i sZ,\qquad B_-=(1-c)I-i sZ.
$$

For channel $\Lambda$ the mean fidelity is
$$
\bar F=\tfrac12+\frac{\operatorname{tr}[X\Lambda(A)]-\operatorname{tr}[Y\Lambda(D)]}{8q}.
$$
The score ignores coherences between parity sectors. One can first measure parity and choose the channel independently in each block.

**Unrestricted upper bound and attainment.** On the positive sector, the dual images of Pauli matrices are Hermitian contractions by positivity and unitality. The score numerator is at most $\|hI+2X\|_1+\|sZ\|_1=4+2s$. A unitary with dual images $X\mapsto X$, $Y\mapsto-Z$ attains both bounds simultaneously. On the negative sector B is diagonal. Each basis input contributes at most $|1-z|$ by the unit Bloch-ball constraint. Measuring that basis and preparing states aligned with the two equatorial score vectors gives $2|1-z|=4\sin(\pi/q)$.

**Measure and prepare.** In the positive sector write each nonzero effect as $w\sigma$, with $\sigma$ a density matrix having Bloch components x,y,t. The best output contributes $w|\operatorname{tr}(\sigma B_+)|$. The following is a pointwise certificate:

$$
(2+hx)^2-|\operatorname{tr}(\sigma B_+)|^2
=(4-h^2)(1-x^2)-s^2t^2
\ge 2(1-c)(1-x^2)\ge0 .
$$

Here $2+hx\ge0$. Completeness gives $\sum w=2$, $\sum wx=0$, bounding this block by 4. Projecting onto the X eigenstates and preparing the correspondingly signed X outputs attains 4. The negative-sector optimum already uses measure and prepare.

Consequently
$$
\bar F_{\mathrm{all}}=\frac12+\frac{4+2\sin(2\pi/q)+4\sin(\pi/q)}{8q},
\qquad
\bar F_{\mathrm{MP}}=\bar F_{\mathrm{all}}-\frac{\sin(2\pi/q)}{4q}.
$$

As a boundary check, at q=2 the same reasoning gives unity for both, consistent with orthogonal inputs. For large q the advantage is asymptotic to $\pi/(2q^2)$. This is an average-state conversion result. It does not imply exact multiplication, full label discrimination, or unbounded reuse of the output.


# What to test next in a field implementation

The most discriminating test of the original proposal is to remove access to the preparation history. Start with two independently randomized field preparations, erase the generators' control records from the processor's inputs, and require a third preparation that can enter the same apparatus again. Randomly interleave fresh and recycled preparations while keeping the nominal label fixed. Test both known shifts and unknown operands. Keep all losses in the denominator. A simple winding change under a known drive passes only the first control.

For a physical realization, first establish the state model, shared reference, copy budget and accessible modes. Optical coherent pulses, single-photon polarization qubits and whole classical field configurations have different distinguishability. A bright pulse may supply far more than one copy of a phase. Leakage to an additional mode or a common oscillator correlated with the label changes the input contract. A successful arithmetic demonstration under those conditions could indicate a useful extra information carrier. It would leave the ontological origin of spacetime unresolved.

## Reproducibility and scope

The archive includes the manuscript sources and a Python 3 standard-library replication script. Run python3 reproduce.py from its directory with assertions enabled. The script runs the calculations in a temporary copy and compares their JSON records. The exact arithmetic checks include integer addition thresholds, dyadic product certificates, a lattice norm enclosure, stochastic kernels and polynomial remainders. The circuit scores, rank elimination and probability estimates use floating point. Their mathematical claims are supported separately by analytic arguments. The half-integer lattice is an auxiliary operator arising from local Gram overlaps. It is not proposed as a microscopic spacetime.

This is an internally checked research note. Parallel derivations and code checks share the same research environment. They do not constitute external peer review. No hardware results or claims of priority are implied.
