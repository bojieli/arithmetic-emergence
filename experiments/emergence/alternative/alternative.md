# Two reversible generators realize any positive integer growth dimension

**Countermodel.** A rotor of order m and one repeatable edit produce volume dimension m, spectral dimension m and a nondegenerate m-dimensional long-wave scalar operator. Taking m = 3 gives all three tests in three dimensions. This construction supplies an internal cyclic order and independent commuting edit histories. The dimension is inherited from these choices. It makes no claim of spontaneous selection, and does not satisfy the original class-two shear relations.

## Minimal specification and hidden resources

Start with a cyclic control state of period m. One operation R advances it and another A records an edit at the current control state. Allow inverse operations. Two histories represent the same state precisely when they have the same final control state and the same net number of edits at each control state. This equivalence relation is substantive. It assumes signed, unbounded, independently distinguishable, commutative memories and an observer able to distinguish the final rotor state. There is no input distance or prescribed spatial embedding. Assign unit cost to each forward or inverse action.

Conjugating A by R gives m edit generators. They commute, and any finite word can be rearranged into a product of their powers followed by a rotor residue. The equivalence rule makes the normal form unique. Thus the group is the restricted wreath product of the integers by the finite cyclic group, here simply

$$
G_m=\mathbb Z^m\rtimes C_m,\qquad (v,h)(w,j)=(v+P^h w,h+j),
$$

where P cyclically shifts the standard basis. Right multiplication by A changes v by $e_h$ and R only changes h. Coordinates appeared through normal form, but the rank already entered through independence. The generator R alone becomes trivial for m = 1. For m = 2 its inverse is identical. The diffusion and wave operators below still count all four oriented choices with multiplicity.

For m greater than one the commutator $RAR^{-1}A^{-1}$ edits by $e_1-e_0$. This is not invariant under R, so it is not central. Consequently even the countermodel at m = 3 cannot replace the Heisenberg group when the class-two commutator relation is required. Conversely, if the only data were two repeatable reversible transformations, that extra relation would require evidence.

**Identifiability control.** Keep the same m and identify edits made at any two positions. The group becomes $\mathbb Z\times C_m$ with growth dimension 1. Identifying only the uniform vector with zero instead gives $(\mathbb Z^m/\langle(1,\ldots,1)\rangle)\rtimes C_m$ of growth dimension $m-1$ for m at least 2. Indeed the first $m-1$ basis images span freely and the final one is minus their sum. Word length bounds each normal coordinate by a constant times radius and conversely all coordinates can be edited with linear total cost. Thus knowing the exact rotor period still fails to select a dimension. One must also know which histories are distinguishable.

## Exact volume and limiting metric

Let S be the support of v and let $c(S,h)$ be the shortest number of rotations starting at 0, visiting S and ending at h. Then

$$
\ell(v,h)=\|v\|_1+c(S,h),\qquad 0\le c(S,h)\le 2m .
$$

At least the first term in edits and the second term in rotations are unavoidable. Editing each coordinate to its final value on its first visit attains the bound. One circuit followed by travel to h proves the uniform bound. By left translation the difference between any pair's word distance and the projected ℓ¹ distance is at most 2m. At fixed m under large-scale rescaling the finite rotor collapses and the metric tends to ℝᵐ with ℓ¹ norm. This limiting metric has a polyhedral unit ball, despite the isotropic leading wave symbol below.

For a fixed support of size j there are $2^j\binom{r-c}{j}$ nonzero signed assignments of total absolute value at most $r-c$, by positive composition counting. Count the contribution as zero for $r-c<j$. Summing gives

$$
V_m(r)=\sum_{h,S}2^{|S|}\binom{r-c(S,h)}{|S|}
=\frac{m2^m}{m!}r^m+O_m(r^{m-1}).
$$

Only full support contributes at order m. This is an exact leading coefficient and exponent at fixed m. The convergence need not be uniform as m grows.

## Diffusion and waves from the same four choices

Fix the symmetric generator Laplacian L as four times identity minus the sum of the four right actions. Fourier transformation of v, with momentum $k\in[-\pi,\pi]^m$, gives

$$
L(k)=D+\operatorname{diag}(2-2\cos k_h),\qquad
D=2I-P-P^{-1}.
$$

The constant rotor vector has eigenvalue zero for D. For m at least 2 the gap to the other modes is $4\sin^2(\pi/m)$. The only zero of L(k) is at zero momentum because both quadratic forms are nonnegative and the first requires a constant vector. For fixed m the simple lowest eigenvalue and its spectral projector vary smoothly nearby. Denoting $v_h=k_h^2$ and using the inverse of D on the orthogonal complement of the constant vector, extended by zero on constants as $D^+$, one obtains

$$
\lambda_0(k)=\frac{|k|^2}{m}-\frac{\sum_h k_h^4}{12m}
-\frac{v^T D^+ v}{m}+O_m(|k|^6).
$$

Indeed, normalize the eigenvector to have mean 1. Its first correction is $-D^+v+O_m(|k|^4)$ by projecting the eigen-equation onto the mean-zero subspace. Taking the mean of the same equation yields the stated expansion. For m = 1 the inverse term is zero.

The lazy walk transition is $I-L/8$. Its spectrum is in [0,1] by the triangle inequality on four unitary shifts. The origin return probability integrates the rotor (0,0) entry of its nth power over normalized momentum. The lowest-band projector contributes $1/m$ at k = 0. All other bands and the region away from zero are exponentially suppressed by compactness. At $k=u/\sqrt{n}$, the lowest-band factor tends to $\exp(-|u|^2/(8m))$ with integrable Gaussian domination locally because the leading quadratic form is positive definite. Gaussian integration gives

$$
p(n)\sim\frac{1}{m}\left(\frac{2m}{\pi n}\right)^{m/2}.
$$

Thus the spectral dimension is m. For the wave rule $U_{t+1}=2U_t-U_{t-1}-LU_t/4$, the dispersion satisfies $4\sin^2(\omega/2)=\lambda/4$. The lowest branch has $\omega=|k|/(2\sqrt{m})+O_m(|k|^3)$. In the low-momentum acoustic sector, scaling space and time by the same small factor therefore gives the continuum symbol of $\partial_t^2 U=\Delta U/(4m)$. Other rotor branches remain gapped at fixed m. This is a statement about a chosen scalar wave and sector. It supplies neither Maxwell constraints nor dynamical gravity.

**Finite-scale discriminant.** At fixed momentum norm ρ, an equal-component diagonal momentum makes the potential constant. Its lowest eigenvalue is exactly $4\sin^2(ρ/(2\sqrt m))$. For the axis direction one needs $(D^+)_{00}=(m^2-1)/(12m)$. To see this, the function $g_j=g_0-j(m-j)/(2m)$ on the rotor solves $Dg=e_0-\mathbf1/m$ and zero mean fixes $g_0$. Hence

$$
\lim_{ρ\to0}\frac{\lambda_{\mathrm{diagonal}}-\lambda_{\mathrm{axis}}}{ρ^4}
=\frac{m^2+m-2}{12m^2}.
$$

At m = 3 this is 5/54. For a standard cubic nearest-neighbor Laplacian scaled by 1/3 to match leading speed, the corresponding contrast is 1/54, by expanding its cosine symbol. A measurement of this higher-order difference could reject one of the two specified discrete models even though their limiting dimensions and leading velocities agree. It does not select a unique microscopic law among all possible lattices.

## Computation

Run python3 alternative.py to regenerate alternative.json. The direct BFS explores the four choices through radius 11. An independent algorithm solves the finite rotor covering problem by BFS on visited subsets and final positions, minimizes over supersets, then sums the counting formula using exact integers. Counts agree for all 12 radii and all tested orders. The table gives direct counts and $\log_2[V(2r)/V(r)]$.

|m|V(11)|r = 8|r = 128|r = 32768|
|---:|---:|---:|---:|---:|
|1|23|0.95693|0.99719|0.99999|
|2|406|2.16516|2.01124|2.00004|
|3|3,305|3.42463|3.03093|3.00012|
|4|13,168|4.94715|4.06806|4.00026|
|5|35,619|6.34129|5.11651|5.00045|
|6|61,282|7.68657|6.18245|6.00070|
|8|99,816|9.44387|8.35511|8.00136|
|10|113,174|10.17906|10.58646|10.00225|

A Jacobi eigensolver independently checks the lowest-band prediction. At m = 3 and ρ = 0.0125 the measured quartic contrast is 0.09258925 versus 0.09259259 in the limit. All eight orders agree with theory within 0.0001 there. The JSON growth rows list volume, doubling exponent and ratio to leading volume. Wave rows list ρ, axis and diagonal eigenvalues, their approximating speeds $\sqrt{\lambda}/(2ρ)$ and quartic contrast. The return asymptotic is analytic. No random-walk simulation or external physical measurements were used.
