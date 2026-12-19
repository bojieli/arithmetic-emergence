# Independent check of deterministic phase multiplication

**Verdict.** Both optima hold for uniform independent labels in $\mathbb Z/q$, $q\ge3$, one copy of each input, a fixed phase reference, and unrestricted deterministic joint processing to one qubit. Fidelity here is target overlap, the squared Uhlmann convention. The measure-and-prepare bound allows arbitrary joint input POVMs and arbitrary output qubit states.

Let $z=e^{2\pi i/q}$, $c=\Re z$, $s=\Im z$, $h=1+c$. Write $\rho_{ab}^{\rm in}$ for the product of the two specified pure-state projectors. Define

$$
B=4q\,\mathbb E[z^{-ab}\rho_{ab}^{\rm in}]=A+iD,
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
\bar F_{\rm all}=\frac12+\frac{4+2\sin(2\pi/q)+4\sin(\pi/q)}{8q},
\qquad
\bar F_{\rm MP}=\bar F_{\rm all}-\frac{\sin(2\pi/q)}{4q}.
$$

As a boundary check, at q=2 the same reasoning gives unity for both, consistent with orthogonal inputs. For large q the advantage is asymptotic to $\pi/(2q^2)$. This is an average-state conversion result. It does not imply exact multiplication, full label discrimination, or unbounded reuse of the output.
