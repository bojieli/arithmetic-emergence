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
