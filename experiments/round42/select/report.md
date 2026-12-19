# Does stability of the real logarithmic field select three dimensions?

Neither the constrained static minimum nor the first unstable wavelength singles out three. We found localized standing profiles in two, three and four extended directions at the same initial potential energy. Every nonzero static solution also has a universal growing amplitude perturbation if its norm is free. These are separate tests. The actual real update conserves neither a fixed field norm nor, in general, the continuous-time total energy.

## Begin without a specified number of directions

Let L be the positive combinatorial Laplacian of any finite connected graph. Use the round38 update written in graph-independent form,
$$
u_{t+1}-2u_t+u_{t-1}=-0.04[Lu_t+u_t-0.1u_t\log u_t^2].
$$
Here $L u(i)=\sum_{j\sim i}(u(i)-u(j))$, and the logarithmic product vanishes at zero. Adding a direction changes the degree contribution to L. Keeping the literal coefficient seven from the six-neighbor example would also change the bare mass and would bias this comparison.

The vector inside brackets is the gradient of
$$
V(u)=\tfrac12[\langle u,Lu\rangle+\sum_i u_i^2(1.1-0.1\log u_i^2)] .
$$
Define a normalized real shape f with $\sum f_i^2=1$. For $u=Rf$,
$$
J(f)=\langle f,Lf\rangle-0.1\sum_i f_i^2\log f_i^2,\qquad
V(Rf)=\frac{R^2}2[1.1+J(f)-0.2\log R].
$$
The normalized shape is classical data. We are testing a constrained stability proposal. The equation itself does not impose that constraint.

## Exact product rule for shape selection

For any Cartesian product of connected graphs A and B, the minimum J on the product equals the sum of the separate minima. Write $r_i^2=\sum_j f_{ij}^2$ and $g_{ij}=f_{ij}/r_i$ for nonzero rows. The entropy of the squared entries is the entropy of $r^2$ plus the row entropies weighted by $r_i^2$. The B gradient energy has the same row decomposition. The A gradient energy is at least the gradient energy of r by the reverse triangle inequality on each edge. Thus
$$
J(f)\ge J_A(r)+\sum_i r_i^2J_B(g_i)\ge\min J_A+\min J_B.
$$
A product of minimizers attains equality. Compactness guarantees a minimizer. Absolute values cannot increase the edge contribution, and at a zero bordering a positive value adding a small positive amplitude lowers the energy to first order. Thus one may choose a strictly positive minimizing profile.

For a positive stationary shape, define $M_f=L-0.2\,\mathrm{diag}(\log f)-J(f)I$. The Euler equation is $M_f f=0$. The positive zero mode is the ground state, as the quadratic form on a vector y equals $\sum_{i\sim j}f_i f_j(y_i/f_i-y_j/f_j)^2$ with edges counted once. The constrained stiffness for the half functional $J/2$ is $M_f-0.2I$ restricted to directions orthogonal to f. For product stationary profiles M is the sum of factor operators acting on separate coordinates. Its eigenvalues add. The lowest nonzero eigenvalue is therefore the smallest factor gap. Repeating one factor increases multiplicity without selecting a preferred number of copies. This applies to an arbitrary twisted XY-residue graph times any number of independent cycles.

## Uniform stability and unconstrained escape

For a uniform constrained profile the tangent gap is $\lambda_1(L)-0.2$. A cycle of length n has first nonzero eigenvalue $4\sin^2(\pi/n)$. On any number of equal ordinary cycles the uniform state changes from positive to negative tangent gap between lengths 13 and 14. Repeating the direction changes the number of unstable modes. It leaves the first crossing unchanged.

An unconstrained static solution $u_*$ satisfies the vanishing gradient equation. Scaling by a positive c gives $\nabla V(cu_*)=-0.2c\log c\,u_*$ exactly, including at zero entries. The amplitude direction is unstable on every graph. Its first-order multiplier solves $\rho+\rho^{-1}=2.008$, giving $\rho=1.093532117$. With a growing perturbation of fractional size $10^{-7}$ the homogeneous numerical test measured amplification 213.744 after sixty ticks against 213.743 predicted. This is a counterexample to using nonzero static stability of this particular potential as a selection principle. It does not exclude moving or oscillating localized solutions.

## Twisted examples with equal initial energy

Use side 20 for each base cycle. X increments x, Y increments y while adding x to the residue modulo five. For d from two through four add d−2 ordinary cycles. A one-dimensional positive stationary profile g gives a product $f=5^{-1/2}\prod_i g(x_i)$ independent of the residue. Then $J(f)=dJ(g)+0.1\log5$. The factor equation and all three product equations were checked numerically. We applied normalized gradient steps of size 0.2, with reflection symmetry through either a site or a bond. The bond-centered solution at n = 20 gave $J(g)=0.27168661656$, below the uniform value 0.29957322736. The highest full product residual was below $5\times10^{-15}$.

The constrained tangent eigenvalue for the soft position perturbation is approximately $2.22\times10^{-9}$ above zero for the bond-centered branch and approximately the same amount below zero on the site-centered branch. These are numerical estimates from double precision without interval certification. The next bond-centered tangent eigenvalue is 0.18789. Nonuniform residue modes cannot lower it to zero here. For residue character k, the X and Y shifts commute up to phase $2\pi k/5$. The commutator bound gives $L_{XY}\ge s/(1+s)$ with $s=2|\sin(\pi k/5)|$. Indeed for a unit vector with XY energy E the expectation of the shift commutator has magnitude at most E by applying Cauchy-Schwarz to the shift differences. The overlap with the two-step shift has real part at least $1-E$. The hidden tangent lower bound is therefore
$$
\frac{s}{1+s}+2[-0.2\log(\max g)-J(g)]-0.2\ \ge\ 0.1442 .
$$
Other independent axes add nonnegative factor operators. The small positive tangent estimate concerns local shape stability at fixed norm. No claim that this numerically located profile is the global minimizer is needed for the exact product theorem.

For the unconstrained dynamical test set equal previous and initial frames, with $V(Rf)=0.5$ on the lower amplitude branch. The three required R values were 0.73191, 0.68157 and 0.64061. The discrete initial difference is zero. This matches the initial static energy and does not fix the squared norm simultaneously. On any exact stationary shape, the nonlinear law preserves the separated form and the amplitude obeys
$$
R_{t+1}-2R_t+R_{t-1}=-0.04 R_t[1+J(f)-0.2\log |R_t|].
$$
At zero use the continuous extension. We initialized the spatial profile on every base vertex, checked the full sum including all five copies, and evolved the separated scalar recurrence. This tests a constructed standing family. It does not simulate its formation or establish long-term stability. Scaling R by $\exp[(1+J(f))/0.2]$ removes the graph-dependent linear coefficient in this recurrence, at the cost of changing the energy.

For perturbations along an eigenvector of $M_f$ with eigenvalue λ, the tangent recurrence has present-frame multiplier $2-0.04[0.8+J(f)-0.2\log|R_t|+\lambda]$ and previous-frame coefficient −1. We propagated the two by two transfer matrices for five low modes along each equal-energy trajectory. For the soft position mode the largest singular values in the two-frame Euclidean norm after 2,048 steps were 79.85, 182.67 and 72.61 respectively. At 128 steps they were 14.26, 6.79 and 3.22. Such finite-time gains depend on the observation window and can include shifts of position. No asymptotic growth rate or nonlinear stability can be inferred from these samples.

Run python3 run.py to regenerate results.json. The Jacobi diagonalization adapts the standard-library routine in round22/geometry. A second run reproduced the file byte for byte.
