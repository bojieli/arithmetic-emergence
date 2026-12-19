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

The lower bound follows by measuring whether any register lies outside P. For the upper bound put $B=Z-QZQ- (1-α)R$. The part $L_n(QZQ)-αR^{\otimes n}$ has half trace norm α. To bound the rest split B into $B_1=PZP-(1-α)R$, $B_2=QZP$, and $B_2^†$. Both $B_i$ have trace zero and $B_iP=B_i$. For any such X, set $S=R^{\otimes n}$. Using the inverse on its support,

$$
\|L_n(X)\|_1\le\|L_n(X)S^{-1/2}\|_2\|S^{1/2}\|_2
=\sqrt{\operatorname{tr}(XR^{-1}X^†)/n}.
$$

Indeed the $n(n-1)$ cross terms vanish by the zero trace and right support condition. Trace norm is invariant under adjoint, so the off-diagonal term and its adjoint both vanish in the limit.

Contractivity through the tree now gives $D(Z,R)\le α$. The Q measurement gives the opposite inequality. Equality means Q captures the entire positive part of $Z-R$ and none of its negative part, by the positive/negative spectral decomposition. Hence $QZP=0$ and $PZP\le R$. If α=0 the states are equal. If α=1 they are orthogonal. Otherwise write $Z=(1-α)A+αT$ with A supported on P and T on Q. Since $A\le R/(1-α)$ and $F(R,R)=R$, both $F(A,R)$ and $F(R,A)$ are supported on P. The absorber identities force $F(T,R)=F(R,T)=T$ by comparing Q blocks, then $F(A,R)=F(R,A)=A$. The same one-defect argument for A in place of Z now implies $D(A,R)=0$. It uses only the one-defect identities. Finally $F(Z,Z)=Z$ implies

$$
F(T,T)=\frac{1-α}{α}R+\frac{2α-1}{α}T.
$$

Positivity forces $α\ge1/2$. Conversely measure P versus Q and prepare R on PP, T on the two mixed outcomes, and the displayed mixture on QQ. This proves the classification.

## Finite fields

In a field of size q greater than 2, assign one orthonormal basis state to each nonzero element. Let zero be the uniform mixture of those q−1 states. Measuring, multiplying the outcomes in the nonzero group, then preparing the resulting basis state works because multiplication by any nonzero element permutes that group. Thus q labels fit in q−1 dimensions, with distinct mixed zero overlapping every nonzero input. The zero/unit distance is $1-1/(q-1)$. At q=2 the uniform construction collapses both labels. Use the XOR counterexample instead. These constructions cannot supply an exact adder on the same overlapping states, as the additive group forces orthogonal supports for distinct labels.

## All integer moduli, including zero divisors

For $q=p^e$, reserve one basis flag T and one basis state per nonzero residue. All formulas in this section use probability vectors. Define η by placing weight $w_t=2^t/(2^e-1)$ uniformly on each valuation layer $t=0,\ldots,e-1$. Set $Z=ρ_0=(η+T)/2$, and encode every nonzero x by its basis vector. Define the kernel on nonzero basis pairs by $F(x,y)=ρ_{xy\bmod q}$, extending by bilinearity. Define the other columns by

$$
F(T,x)=F(x,T)=2Z-F(η,x),\qquad F(T,T)=F(η,η).
$$

For a unit x, $F(η,x)=η$ by invariance. For a nonzero nonunit of valuation s, multiplication maps each surviving layer t uniformly onto layer t+s because reduction of a uniform unit modulo a smaller power of p is uniform. The surviving distribution has density $2^{-s}\le1/2$ relative to η on those layers. The lost mass β, from $t+s\ge e$, produces βZ. Thus $F(η,x)\le η/2+Z\le 2Z$ coordinatewise. All columns are probabilities. The definitions give $F(Z,x)=Z$ for every nonzero x and $F(Z,T)=Z$ by averaging the first identity for $F(x,T)$ over η and using the second. This also gives $F(Z,Z)=Z$.

For any $q\ge2$, use the Chinese remainder decomposition, tensor the prime-power codes and apply the channels componentwise. The code is injective and zero overlaps every other codeword. Associativity holds on the encoded labels. The construction does not assert that two unknown copies can be extracted from one, or that a single output reveals an exact classical answer.

## Computational check and scope

Run `python3 absorber.py`. Using exact rational probabilities, it verifies positivity and normalization of every kernel column and the full output distribution for all 9,669 ordered pairs across 15 prime-power alphabets. It separately checks 62,353 Chinese remainder identities for moduli 12, 72, 80 and 225. The general result rests on the proof. The circuits encode a known multiplication rule, so they test logical necessity rather than spontaneous emergence.
