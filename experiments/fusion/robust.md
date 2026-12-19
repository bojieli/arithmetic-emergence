# Robust Fourier obstruction to deterministic addition

## Model and conclusion

Let $a$ range over $G=ℤ/qℤ$. Each $ρ_a$ is an arbitrary density matrix on one finite register. Put $d=\operatorname{rank} S$, where $S=q^{-1}\sum_aρ_a$. One fixed completely positive trace-preserving channel $F$ takes two independently prepared registers and returns one register. Allow discarded environments and fixed ancillas. Trace distance is $D(A,B)=\|A-B\|_1/2$. Write $ε$ for the **mean** distance between $F(ρ_a\otimes ρ_b)$ and $ρ_{a+b}$ over independent uniform a,b. The results also hold with any larger upper bound on that mean, within each stated range.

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
