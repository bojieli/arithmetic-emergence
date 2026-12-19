# Commuting tilted strides retain a product but expel its elementary steps

**Result.** In a nonzero central character of the period-five graph, a complete rectangle acts as a phase on every kinetic band. The individual operations used to trace it behave very differently. For the specified tilted walk and nearest coupling .25, either elementary X or Y sends over 91.6% of any state of kinetic energy support at most one into the orthogonal complement of that spectral window. At the numerically located bottom of the r=1 band the lost fraction is about 99%. There is a distinction between transmitting a completed product and performing the operation while staying in the low-energy sector.

## Geometry

Use $XY=SYX$ with $S^5=1$. Choose $U=X^2Y$ and $V=X^{-1}Y^2$ with those orderings. Inverses reverse the factor order. The words are noncentral since their displacements pair nontrivially with some elementary displacement modulo five. They commute with one another because the determinant is five. Their displacements are orthogonal, each of physical length one when $h=1/\sqrt5$. W commutes independently and uses $W^5$ of length one, so $h_W=.2$. These different microscopic spacings are specified, and the neutral X and Y quadratic coefficient is $1+.25/5=1.05$ versus $1+.25/25=1.01$ along W.

Work with dimensionless Bloch phases x,y per microscopic step and $\omega=e^{2\pi i/5}$. At central character r, a word acts on a five-component column by

$$(X^aY^b v)_j=e^{i(ax+by)}\omega^{rb(j+a)}v_{j+a}.$$

In the cell at x=y=0, $V=\omega^{2r}U^2$ and $U^5=I$. For nonzero r the eigenvalues of U are all five roots, each simple. Upon allowing Bloch phases the joint eigenpairs of U and V are

$$\left(e^{i(2x+y)}\omega^j,\ e^{i(-x+2y)}\omega^{2j+2r}\right),\qquad j=0,\ldots,4.$$

The commuting long Laplacian $H_0=4I-U-U^*-V-V^*$ has eigenvalues equal to squared Euclidean chord distances from these pairs to (1,1). Every pair of distinct points is separated by $\sqrt5$, by the sum of all fifth roots. In particular for r=1 the joint zero of the long dispersion sits at $x=4\pi/25$, $y=2\pi/25$, j=−1. Ignoring path ordering would miss this phase displacement. The opposite character is its complex conjugate.

## A uniform leakage proof

Set $H=H_0+I+D$ with $D=-(X+X^*+Y+Y^*)/4$. The positive microscopic term $I+D$ has $\|D\|\le1$. For an eigenstate $Hv=Ev$ with $E\le1$, let h₀ be the smallest eigenvalue of $H_0$ at that momentum. Then $h_0\le1$ and every other long eigenvalue is at least $m=(\sqrt5-\sqrt{h_0})^2>1$. By the min-max principle there is at most one H eigenline in the energy window in that fiber. Let e be the minimizing long eigenvector, $Q=I-ee^*$, and $v=ae+w$, $w=Qv$.

X, its inverse, Y and its inverse shift the U eigenindex by four distinct nonzero residues $\pm r,\pm2r$. Thus $\langle e,De\rangle=0$ and $\|QDe\|=1/2$. Projecting the eigenvalue equation first onto Q and then onto e gives

$$\frac{\|w\|}{|a|}\le \frac{1}{2(m-1)},\qquad h_0\le\frac{1}{4(m-1)}.$$

Indeed $Q(H-E)Q\ge (m-1)Q$ on the complement, and $a\ne0$ by the same lower bound. Starting with $h_0\le1$ and reinserting each bound into m, conservative successive bounds for $\sqrt{h_0}$ are 1, .693, .436, .347 and .317. Using $\sqrt5>2.236$ at each stage gives $\|w\|/|a|\le .186390$.

For $A=X$ or Y, $Ae,A^*e$ are orthonormal and perpendicular to e. By Cauchy-Schwarz with $t=\|w\|/|a|$,

$$|\langle v,Av\rangle|\le (\sqrt2 t+t^2)/(1+t^2).$$

For unit v this gives leakage $1-|\langle v,Av\rangle|^2>0.9168$. Each elementary operation stays in the same Bloch fiber and central character. The W contribution is nonnegative and commutes. Integrating the bound proves it for the spectral projection onto the entire stated window, including wave packets, for the nonzero characters. The statement concerns spectral support, not a bound on the mean kinetic energy. It does not apply to the neutral character. At κ=0, the isolated long line has exactly zero overlap after either elementary step.

Even apart from the leakage bound, a one-dimensional compressed X and Y are scalars in each fiber. With projection between individual unit steps, an elementary rectangle acts by $|\langle X\rangle|^2 |\langle Y\rangle|^2$. Its phase is zero when nonvanishing. In contrast $X^aY^bX^{-a}Y^{-b}=S^{ab}$ commutes with H exactly, so forming the complete word first preserves every spectral subspace and both signs. This is an obstruction to the specified projected implementation. It does not preclude operations using other controls, degeneracies, excursions to higher bands or effective interactions.

## Numerical verification

Following the [protocol](preregister.md), the C++ solver diagonalizes the realification of the Hermitian cell by Jacobi rotations. Python checks each returned ground eigenvector by direct action of the ordered words and their inverses. Scan a 41×41 reduced Brillouin zone, include the analytically known long zero, and refine the best point in 24 local mesh steps. The continuous minimizer is a numerical estimate. The uniform bound above needs no numerical minimization.

| κ | r | Approximate minimizing (x,y) | Lowest value | X, Y quadratic coefficients | W coefficient |
|---|---|---|---|---|---|
| 0 | 1 | (.502655,.251327) | 0 | 1, 1 | 1 |
| .25 | 1 | (.502825,.251371) | .94884443 | .981839, .981574 | 1.01 |
| .25 | −1 | (−.502825,−.251371) | .94884443 | .981839, .981574 | 1.01 |

The coefficients are half the physical-momentum Hessian from centered differences and Richardson extrapolation. The off-diagonal entries are below $10^{-7}$ in magnitude. At κ=.25 the largest elementary surviving fraction among sampled fibers with energy at most one was .011393 or less. At the minimum the X and Y fractions are .010841 and .010651. The power remaining after projecting at every step of a unit rectangle is $1.3332\times10^{-8}$ and the product phase is erased. Applying the complete word first recovers all 25 signed pairs modulo five by relative phase with maximum error below $3\times10^{-15}$. A default zero-phase answer would score 9/25. The zero-coupling projected output vanishes exactly, so its numerical phase is undefined.

Run `python3 run.py` with a C++17 compiler. The build uses a temporary directory and checks the protocol digest. These calculations concern the linear kinetic operator, with no claim that a nonlinear onsite force preserves its low-energy projection. Full propagation was unnecessary for the uniform spectral obstruction.
