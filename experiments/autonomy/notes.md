---
title: Technical notes to Where does the number live?
lang: en
---

# What the source actually supplies

All page numbers refer to the local copy of the [November 2026 preprint](https://zenodo.org/records/24616012). Page 1 chooses the quotient $S^3/I^*$, a metric, time coordinate and scale. Pages 14–16 specify two transitions on an enlarged counter. In the article, binary words are shown most significant bit first. The paper indexes bits from the least significant. At $(n,d)=(3,2)$ the update is $(3,3)$, then $(4,3)$. Thus there is no function T satisfying $\pi F=T\pi$ for the number projection $\pi(n,d)=n$ and the single tick F. The first event that changes n does induce $n\mapsto n+1$. This statement uses the stated increment rule. It does not derive the increment from Maxwell dynamics.

The social post and the preprint differ in scope. The article addresses the supplied description of the hydrogen claim. It does not infer details from the X photograph, which could not be independently retrieved. In particular, a numerical spectrum would need a specified observable, independent input constants, uncertainty estimates and comparison with held-out transitions. No such test was run here. For the cosmological motivation see [Luminet et al., Dodecahedral space topology as an explanation for weak wide-angle temperature correlations in the cosmic microwave background](https://doi.org/10.1038/nature01944). That paper asks a cosmological question separate from the preprint's ontological interpretation.

The abc formulation used in the article is the qualitative idea. A standard version asks, for every $\epsilon>0$, for a constant $K_\epsilon$ such that $c\le K_\epsilon\operatorname{rad}(abc)^{1+\epsilon}$ for all coprime positive $a+b=c$. The radical multiplies each distinct prime once. The example $1+8=9$ exhibits repeated prime factors. It does not test the conjecture. The [Waterloo-hosted review](https://www.math.uwaterloo.ca/~mrubinst/alpoge_41_statements/forty-one-statements-detective.pdf) is a reconstruction by AI agents commissioned by Michael Rubinstein. Its description of what the December statement archive contains is the scope of the citation. No claims about subsequent releases or validity of proofs are required.

# Which geometry does the mode identify?

In unit quaternion coordinates the frame in the preprint is equivariant under every left translation. Indeed $X_j(hx)=hX_j(x)$ because it is given by right multiplication by a fixed imaginary unit, with the appropriate constant normalization. The frame and the trigonometric field thus descend to any quotient by a finite group of left translations. Left translation is an orientation-preserving isometry, so the divergence, curl and time-derivative identities survive locally. This comparison preserves radius and amplitude. Changing the group order changes total energy by changing volume. It does not assert that every other condition in the paper stays fixed.

At distance parameter $R\theta$, a flow line has form $x\exp(\theta k)$ up to a sign of direction. At $\theta=\pi$ this is $-x$. Since $-1\in I^*$ this is the same point in the quotient. At a generic x there is no shorter return, because a shorter return requires a noncentral element of the finite group to lie on the circle $x\exp(\theta k)x^{-1}$. Only finitely many axes are exceptional. The corresponding geometric path lengths are $\pi R$ and $2\pi R$ on the quotient and cover respectively for a generic starting point. The phase period from the specified angular frequency $2c/R$ is $\pi R/c$ in **both** models. Timing the field oscillations alone cannot tell them apart. Tracking a disturbance would require solving a separate propagation problem.

A continuous phase $g:M\to S^1$ induces $H_1(M;\mathbb Z)\to H_1(S^1;\mathbb Z)=\mathbb Z$. On the homology sphere the domain is zero. Therefore every loop has zero degree after applying g. Equivalently its fundamental group is finite and any homomorphism to the integers vanishes. This does not forbid temporal oscillation, a phase on a single orbit, zeros, patchwise phase coordinates or vector fields. For the circle degree construction see [Hatcher, Algebraic Topology, chapter 1](https://pi.math.cornell.edu/~hatcher/AT/ATchapters.html). Lifts of angles add under pointwise multiplication and the integer change across a full turn multiplies under composition.

# The single-qubit calculation

Write $|z\rangle=(|0\rangle+z|1\rangle)/\sqrt2$ for $|z|=1$. On two independent inputs z,w let the accepted subnormalized output be $\sigma$. Averaging twice the real part of $\overline{zw}\sigma_{10}$ over both phases leaves only the input matrix unit $|11\rangle\langle00|$ with coefficient $1/4$. Its output matrix element has modulus at most one, by Cauchy–Schwarz on the two columns of a Kraus dilation. Thus the mean signed score $p(2F-1)$ is at most $1/2$, with accepted-shot fidelity F and mean acceptance p. This upper bounds the minimum per-input signed score. Projecting onto the equal-bit subspace and sending 00 and 11 coherently to 0 and 1 succeeds with probability one half at every pair. Returning a maximally mixed answer on failure gives deterministic fidelity three quarters. The earlier study proves the stronger reparametrization result.

# Exact criterion for the lamp search

For arbitrary row states $x,y\in S$ let $F(x,y)=(A(x,y),B(x,y))$. A single nonconstant binary decoder d must return the sum on the first row after one tick and the product there after two. This holds exactly when
$$
d(A(x,y))=d(x)\oplus d(y),\qquad d(B(x,y))=d(x)\lor d(y).
$$
Indeed the next reading is the exclusive-or of the two first readings. Solving for the second uses $u\oplus v\oplus uv=u\lor v$. This explains why two successive readings alone can conceal a built-in arithmetic rule. At the level of decoded pairs the rule is forced. The individual microscopic transitions can still differ.

On a ring of n sites index the local truth tables by $4x_i+2x_{i-1}+y_i$, using bit zero for the all-off input. The rule shown in the article has upper table 89 and lower table 77. In order from index 0 to 7 the output bits are 10011010 and 10110010 respectively. Both updates use the old configuration.

## Why the two-site effect disappears

For $n\ge3$, let f and g be the upper and lower local rules. Any nonconstant decoder d depends on some input bit i. Varying $y_i$ alone can change the first required answer for every x with a suitable choice of the other y bits. It can affect only site i. Therefore f must switch for both values of $y_i$ at every upper neighborhood, giving
$$
A(x,y)=y\oplus H(x),\qquad H_i(x)=h(x_i,x_{i-1}).
$$
The identity $d(y\oplus H(x))=d(y)\oplus d(x)$ says translation by any vector in the span of the H values changes d by a constant independent of y. Those constants form a linear functional on the span.

Every Boolean h on two bits is a sum modulo two of a constant, the individual bits and their product with binary coefficients. If the product occurs, taking the mixed difference in coordinates i and $i-1$ isolates the unit vector at site i because no other site sees this same unordered pair. Thus the span is full. If h is affine and nonconstant the span contains the image of identity, shift, or identity plus shift, the last having codimension one since its kernel consists of constant strings. Constant h is impossible by the first identity. In all cases the span has codimension at most one. A function with constant differences along that span is affine, since the value on at most one extra coset remains to be fixed. Write $d(x)=c\oplus Lx$.

Now differentiate the lower identity by flipping $y_i$ for any i in the support of L. On the right the change is $1\oplus d(x)$. On the left it depends only on $x_i,x_{i-1}$. Thus the support of L lies in $\{i,i-1\}$ for every supported i. At $n\ge3$ this forces a singleton. Substitution leaves precisely the direct and complemented one-site rules. This proves the result for all such rings. At two sites the mixed difference and support steps both lose their force. The proof uses the asymmetric neighborhood and the two specified tick times. Changing either could change the answer.

## Controls and replication

Run python3 local.py and then python3 audit.py from the extracted directory. The first code solves the upper equations by exact elimination over the two-element field before testing the lower equations. For two sites the second code directly tests all 14 nonconstant decoders and all rules by iterating the actual machine. It finds 68 rule–decoder pairs on 66 rules, of which 64 use parity and two admit two one-site choices each. For each parity rule, flipping any one of its 16 truth-table bits breaks exact performance with that decoder. Of the 1,024 directed changes, 256 still succeed on 14 of 16 starting pairs. This illustrates the danger of a short sample.

A different null model samples an arbitrary table mapping 16 microscopic pair states to 16 pair states, independently and uniformly per entry. Exact inclusion–exclusion over all 14 readouts gives 72,260,262,444 successful tables out of $16^{16}$. For each intersection multiply the number of allowed outputs across input rows. This probability depends strongly on the rule distribution. It is not a significance level for the local-rule search or a probability about nature.

A closed reversible update on just the two binary rows cannot realize these exact readings under every preparation. At the decoded level the image misses the pair (1,0), yet that pair has a nonempty fiber. Surjectivity would be violated. If a hidden register is initialized, or preparation is restricted, this argument no longer applies. The separate clock study in search.md concerns maps on a pair of individual residues, without the row decoder or locality condition. Its statements about composite moduli use integer residues, not finite fields of the same size.
