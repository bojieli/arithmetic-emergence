# Worst transverse gain in a specified low-mode space

## Domain of the test

The round 28 tangent equation for transverse Hermite level N is
$$
w_{tt}=\Delta_\parallel w-(1.2+0.2N-0.1\log |u|^2)w
+0.2u\,\mathrm{Re}(\bar u w)/|u|^2.
$$
Here u solves $u_{tt}=\Delta_\parallel u-(1.2-0.1\log|u|^2)u$ on the tuned two-torus. Use $h=0.6295882304218697$, $q=0.8651534144943511$, $\Omega=\sqrt{1.2}$ and $D=(rh)^2+(jq)^2$. The background initial field and velocity are evaluated from
$$
e^{i\Omega t}[1+\epsilon\!\!\sum_{(r,j)=(1,1),(3,-1),(2,3)}
(X+v\bar X)],\qquad X=e^{i(rhz+jqx+\nu t)},
$$
where $\nu=\sqrt{D+2.3-\sqrt{5.29+4.8D}}$ and $v=0.1/(D-\nu^2+2\Omega\nu-0.1)$. The main amplitude is 0.03. The subsequent evolution has no forcing or prescribed carrier.

The tangent initial data are **arbitrary real combinations** of the constant and sines and cosines at $(1,0),(0,1),(1,1),(1,-1),(2,2)$, separately for each of the four components of $(w,w_t-i\Omega w)$. Thus a single block has 44 real input dimensions. For $N=1$ omit the four constant components, leaving 40. The pair (0,1) and (2,2) was included to test the closest transverse splitting from round 28 with both incident perturbations present. The output includes all Fourier modes of the spatial grid. The N blocks evolve independently. Each of the $N+1$ Hermite shapes within a level obeys the same equation. Consequently under the sum of squared block norms the largest gain over levels 1 through 5 and their multiplicities is the largest individual gain, with $2\cdot40+(3+4+5+6)\cdot44=872$ real input coordinates in total.

## Measuring growth and center drift

Write $\theta=\arg\langle u\rangle$, $a+ib=e^{-i\theta} w$ and let brackets denote spatial average. Use the positive norm
$$
\|(w,p)\|_N^2=
\left\langle |p-i\Omega w|^2+|\nabla_\parallel w|^2+0.2(N-1)|w|^2+0.2 b^2 \right\rangle
+0.2\,\mathbf{1}_{N=1}\langle a\rangle^2.
$$
For the unperturbed carrier, and without the last regularizer, this is conserved. In co-rotating variables the velocity coupling is skew and the spatial stiffnesses are $D+0.2(N-1)$ and $D+0.2N$. The regularizer lifts the zero stiffness of the real mean at N=1. At finite amplitude this is a specified norm using the mean carrier phase. It need not equal a conserved energy. In particular the gains should not be compared directly with field-only norms.

At level 1 the translated solution gives an exact tangent state $s(t)=(u,u_t)$. Its boost partner has field $u_t-0.1t u$. A drift proportional to $t s(t)$ can dominate the raw gain without amplifying the intrinsic shape. Report the raw result separately and measure the residual by subtracting the best real multiple of $s(t)$ in the above metric at output. This is a distance from a translated trajectory. The projection removes position drift and retains velocity error. It does not constrain the initial total transverse momentum to zero. Removing the homogeneous initial modes also omits two oscillatory initial coordinates at level 1, a restriction of this test.

## Direct singular-value computation

The real sine and cosine basis has unit root mean square. Initial field basis vectors are divided by the square root of the corresponding stiffness and initial co-rotating velocity vectors are unscaled. The script verifies that the initial raw Gram matrix differs entrywise from identity by less than $10^{-10}$. For every input vector it integrates the full tangent and background pair with the same Fourier collocation and fourth-order symmetric drift-kick composition as in round 28. The tangent kick differentiates the nonlinear force with respect to both real components. The background is recomputed identically for each column. Independent processes write real output features into a temporary directory.

For propagated columns $Y_i$ build $B_{ij}=\langle Y_i,Y_j\rangle_N$. The projected matrix is $B_{ij}-c_i c_j/\|s\|_N^2$ with $c_i=\langle Y_i,s\rangle_N$ at level 1. Cyclic Jacobi rotations diagonalize each symmetric matrix to maximum off-diagonal entry below $10^{-11}$. Its largest eigenvalue gives the **squared** gain. Each sample permits a different maximizing input. Maximization over input and a finite set of times commutes, so the largest sampled gain is also the optimum of the sampled peak over a single initial vector. This is a numerical optimization for the discretization. It provides no certified bound between samples or on discarded modes.

## Results and numerical sensitivity

Across the specified 872 input coordinates the largest sampled gain after removal of center drift was **1.35190**, at level 2 and time 440. Samples run from 0 to 1280 in steps of 40. The baseline uses a 16² grid and timestep 1/32.

|N|Peak time|Peak gain|Gain at 1280|
|---:|---:|---:|---:|
|1 after projection|440|1.024951|1.022388|
|1 raw|1280|2.073988|2.073988|
|2|440|1.351898|1.269271|
|3|200|1.095643|1.031337|
|4|480|1.306098|1.248015|
|5|80|1.019748|1.016228|

A potential level-2 scattering channel was omitted by a search restricted to a pump splitting into two transverse daughters. The ground A mode plus the spatially constant level-2 lower mode can scatter to the level-2 lower mode with A's parallel label (1,1). Using the lower frequency at D shifted by 0.4 gives mismatch 0.40094994 + 0.12188389 − 0.52953796 = −0.00670413. This is a candidate for further tests. The singular values alone cannot assign the observed gain to this channel.

|N|Peak at 16² and step 1/64|Peak at 32² and step 1/32|
|---:|---:|---:|
|2|1.351888|1.351898|
|4|1.306588|1.306098|

Both refinements keep the reported peak times. The unexcited level-4 control on the baseline grid gave peak 1.00000178, close to the exact unit gain. This control directly checks the field and velocity scaling. The projected level-1 value and the raw value use the same propagated columns, so the larger raw gain contains a substantial contribution along translation. Neither a transient gain above one nor its reduction at the final sample determines an asymptotic exponent.

To reproduce, run Python 3 on run.py with a C++17 compiler. It uses up to ten subprocesses at once. Each configuration in results.json lists grid width, inverse timestep, N, duration and amplitude. The trace includes every singular value in ascending order, with raw gain separately recorded for the translation block. The two largest residual blocks receive independent space and time refinement. No scan over N above 5, nonlinear feedback, or arbitrarily small spatial scales was performed.
