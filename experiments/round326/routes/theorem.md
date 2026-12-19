# What integer multiplication can and cannot preserve in a local wave law

## 1. Where arithmetic enters

On a ring of size N let $e_k(j)=\exp(2\pi i k j/N)$. These are the complex Fourier modes, with indices in the cyclic group. Pointwise multiplication of two such fields satisfies $e_k e_\ell=e_{k+\ell}$. The labels add modulo N.

Consider any relabeling $e_k\mapsto e_{\sigma(k)}$ that preserves this product. Equality of characters gives $\sigma(k+\ell)=\sigma(k)+\sigma(\ell)$ modulo N. Applying this to the generator 1 proves $\sigma(k)=ak$ where $a=\sigma(1)$. Conversely every a works. The associated action on a field is the pullback

$$
(D_a x)(j)=x(aj\bmod N).
$$

Then $D_a e_k=e_{ak}$, $D_aD_b=D_{ab}$ and $D_a$ is invertible exactly when a is coprime to N. Thus addition of indices and multiplication of multipliers have a common algebraic representation. The arithmetic is modular. Calling a Fourier coefficient the fourth harmonic already uses this representation.

## 2. Exact same-time symmetry is restrictive

**Proposition.** Let F be a translation-invariant update on a ring of arbitrary independent site states, with a deterministic output at each site determined by sites at offsets $[-R,R]$. The site state can include several fields and finitely many preceding slices. Let a be an integer representative with $|a|>1$ and $N>2|a|R$. If $F D_a = D_a F$ on all configurations, then each output can depend only on its own site.

**Proof.** An offset is active if two local configurations differing only there can give different outputs. Suppose r has maximal absolute value among active offsets, with $|r|>0$. At site zero the left side applies the update to the values $x(aj)$ for $|j|\le R$. These locations are distinct because $2|a|R<N$. The configurations witnessing activity of r can therefore be realized by two fields differing only at $ar$. On the right the output at zero is exactly the ordinary update at zero. The offset $ar$ lies farther than every active offset and has no alias among them. Varying its value cannot affect that output, a contradiction. Translation invariance gives the same statement everywhere. No continuity or differentiability is required. ∎

This result applies to scalar and vector fields, arbitrary local nonlinearities and independent initial states. For a fixed multiplier, it rules out exact same-time commutation on a sufficiently large grid for any propagating update with bounded local range. It does not concern a constrained solution family, field-dependent changes of coordinates, an internal mixing of components accompanying the dilation, a transformation between resolutions, or an approximate low-frequency symmetry.

### Complete classification for the present law

The neutral diagonal sector has spatial linear symbol

$$
L(k)=6[K(1-\cos k)+H(1-\cos 5k)],\quad
K=.20890894205034952/n^2,\quad H=1+.20890894205034952-K.
$$

Here and below k denotes an angle $2\pi j/N$. A symmetry of the full one-tick update on both temporal slices must commute with its derivative at zero. Thus $L(ak)=L(k)$ at every allowed k. For $N>10$ the nonconstant Fourier coefficients on the right are supported at the four distinct indices $\pm1,\pm5$, with respective values $-3K$ and $-3H$. The left side has at most four nonconstant coefficients, at $\pm a,\pm5a$. Equality forces these four indices to be distinct and nonzero. Since $0<K\ne H>0$, the weights identify $\pm a$ with $\pm1$. This proves $a=\pm1\pmod N$, with no initial assumption that a is invertible. Identity and reflection preserve the complete nonlinear update since the spatial operators and interactions use equal weights for both directions. These two multipliers exhaust the symmetries of the specified form.

## 3. What if one also rescales time?

There is a different, physically reasonable hypothesis. Applying one update to a spatially compressed field might correspond to applying a updates to the original, and then compressing it. A pure shift satisfies this relation. To allow for a different choice of temporal state variables, ask only that the two *eigenvalue multisets* agree for the linearized mode maps at every frequency. This is weaker than asking the maps themselves to agree.

**Proposition.** Let $P(k)$ be a two-component period matrix of determinant one whose trace $t(k)$ is a real even Laurent polynomial in $z=e^{ik}$ with maximal positive exponent $M\ge1$. Let $a\ge2$ be an integer with $N>2aM$. Suppose the eigenvalues of $P(ak)$ and $P(k)^a$ agree as multisets at each ring frequency. Then

$$
t(k)=2c\cos(Mk),\qquad c=1\ \text{or}\ c=-1\ \text{when a is odd}.
$$

Conversely these traces satisfy the eigenvalue condition. This does not guarantee equality of the eigenvectors, Jordan forms, or nonlinear dynamics.

**Proof.** A determinant-one matrix has reciprocal eigenvalues. Its a-th power has trace $C_a(t)$, where $C_0=2$, $C_1=t$, $C_{a+1}=tC_a-C_{a-1}$. Equivalently $C_a(t)=2T_a(t/2)$ for the Chebyshev polynomial $T_a$. This polynomial is monic of degree a with all lower terms of degree at most $a-2$. The hypothesis implies

$$
t(z^a)=C_a(t(z)).
$$

The difference has Laurent degrees between $-aM$ and $aM$. Multiplying by $z^{aM}$ gives an ordinary polynomial of degree at most $2aM$ vanishing at N distinct roots of unity. The equation thus holds as a polynomial identity.

Let c be the coefficient of $z^M$. Evenness and reality give the same real nonzero coefficient at $z^{-M}$. The highest term forces $c=c^a$, hence $c=1$ or, for odd a, $c=-1$. If a second nonzero exponent below M and above $-M$ exists, write the highest such exponent as $M-d$ with $0<d<2M$ and coefficient b. The coefficient of $z^{aM-d}$ on the right is $a c^{a-1} b$, because the lower powers of t reach at most $(a-2)M$. On the left the second highest exponent is $aM-ad<aM-d$. This contradiction leaves only exponents $\pm M$. Substitution proves the converse. ∎

For the experiment the four tick matrices are

$$
\begin{pmatrix}2+.04(f_j-L(k))&-1\\1&0\end{pmatrix}.
$$

Their product has determinant one and a real even trace. The only contribution at exponent 20 is the product of the four degree-five upper-left coefficients. Its coefficient is $c=(.12H)^4$, strictly between zero and one. Thus even the weaker spectral condition fails for a=3 on both tested grids. The obstruction permits a model with nearly linear dispersion at small wave numbers. It excludes exact matching across the whole spectrum under the stated assumptions.

## 4. Interpretation

The same integer a multiplies harmonic labels and indexes the corresponding spatial pullback. Ordinary multiplication appears through composition of these pullbacks. Neither fact requires a new physical law. The dynamical test asks a separate question about compatibility of those maps with propagation. The result distinguishes exact modular selection of output positions, amplitude prediction through the field equation and a possible space-time symmetry. Only the first follows from character multiplication alone.

## 5. Why a low-frequency test can give a different impression

For the matched periodic drive used here, the homogeneous mode has trace 2. Write

$$
t(k)=2-c^2 k^2+b k^4+O(k^6),\qquad c>0.
$$

The polynomial $C_a$ satisfies $C_a(2+x)=2+a^2 x+a^2(a^2-1)x^2/12+O(x^3)$ by expansion of $2\cos(a\theta)$ about $\theta=0$. It follows that

$$
t(ak)-C_a(t(k))=a^2(a^2-1)(b-c^4/12)k^4+O(k^6).
$$

In the positive-frequency branch at small positive k,

$$
\theta(ak)-a\theta(k)
=\frac{a^3-a}{2c}(c^4/12-b)k^3+O(k^5).
$$

A fixed number of periods will therefore show progressively better phase agreement as k decreases. Accumulating over a number of periods proportional to $k^{-3}$ can retain a finite phase difference. This distinguishes a low-frequency approximation from a uniform statement over observation times.

The [coefficient verifier](symmetry.py) constructs the trace as a Laurent polynomial with rational arithmetic, choosing the binary64 value of the initial drive coefficient as a rational parameter and imposing the exact matched relation on the second coefficient. At multiplier 3 it gives fourth-order trace mismatch coefficients 7440.21 and 7440.80 at n=32 and 48. The calculated trace discrepancies at the first nonzero frequencies are about $6.6\times10^{-11}$ and $4.1\times10^{-12}$. Across the entire discrete spectrum the maximum discrepancy is about 3.68 on each ring. The near-zero numerical differences are sensitive to rounding. The coefficient check is exact under the indicated convention.

These observations concern dispersion of a linear mode in the diagonal sector. They alone provide no evidence of a Lorentz transformation, a relativistic mass shell, an emergent time coordinate or a universal causal speed.
