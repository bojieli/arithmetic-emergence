# What survives a change of edge weights?

A neutral wave can measure an acoustic metric on the three base directions. Expressing the area of one full internal cycle in that metric gives the same relation to the first non-neutral angular frequency in all six continuum models,
$$
\omega_{\mathrm{gap}}^2\,A_{\mathrm{acoustic}}=2\pi.
$$
The individual frequencies and shortest loop lengths vary. The normalized identity follows from this class of positive quadratic energies and the central area law. It does not show that arithmetic selects a metric.

## Six perturbations of the original graph

Start with X moving one step along x and Y moving one step along y while adding the current x-index to the central residue. W moves along a third base axis. Take the positive graph Laplacian with coefficients a,b,c on the inverse pairs X,Y,W, plus d on the pair consisting of the instruction X then Y and its exact inverse. The latter is one extra graph edge. Each pair contributes its weight times twice the field minus its two neighboring values. The clock equation remains $\phi_{tt}=-L\phi/h^2$ with $p h^2=12$.

Test weight vectors $(a,b,c,d)$ of $(1,1,1,0)$, $(4,1/4,1,0)$, $(1,1,4,0)$, $(4,1,1,0)$, $(1,1,1,1)$ and $(1/\sqrt3,1/\sqrt3,1,1/\sqrt3)$. These change the stiffness, available directions, or both. Rates are per inverse pair, without further normalization by the degree.

## Acoustic calibration and non-neutral propagation

A neutral long wave of covector $(q_x,q_y,q_w)$ obeys
$$
\omega^2\ \to\ a q_x^2+b q_y^2+d(q_x+q_y)^2+c q_w^2.
$$
Let C denote the planar matrix with diagonal $a+d,b+d$ and both off-diagonal entries d. Write $D=\sqrt{\det C}=\sqrt{ab+d(a+b)}$. The directional speed squares along X and Y and along their bisector determine C. The speed square along W is c.

In harmonic k, the continuum X and Y momentum operators are $P_x=-i\partial_x$ and $P_y=-i\partial_y+B_k x$ with $B_k=2\pi k/12$. The symmetric inverse pair for the diagonal contributes $d(P_x+P_y)^2$. In the expansion of the two opposite ordered shifts the cross term is the sum of the two orderings. The first-order area correction from choosing the diagonal lift cancels.

The transformed momenta $C^{1/2}P$ have a sum of squares equal to the planar operator and commutator $-iD B_k$. Equivalently use the spatial coordinates $C^{-1/2}(x,y)$ and $w/\sqrt c$ so a neutral wave has unit limiting speed in every direction. The area of one full cycle becomes $A_{\mathrm{acoustic}}=12/D$. In a fixed nonzero harmonic the transformed operator is a harmonic oscillator transverse to W, giving
$$
\omega^2=c q_w^2+(2n+1)D |B_k|,\qquad n=0,1,\ldots
$$
Thus the first internal gap has square $2\pi D/12$. This argument applies to constant positive definite C and c in the continuum with fixed harmonics. The lattice commutator bound below excludes modes with diverging harmonic indices from any fixed frequency window. For the fixed-index continuum limit, the single X fiber can be gauged to a real hopping magnitude $|a+d e^{it}|$. Near each minimum the magnitude tends to $a+d$ while the quadratic potential coefficient tends to $b+ad/(a+d)$, with product $D^2$. The positive b term confines low states near those minima. As h shrinks the wells separate by order $1/h$ in physical X. This recovers the same limiting oscillator as the direct differential operator.

## Dimension and mode count

Count positive phase frequencies per unit original physical base volume. Below the first gap only the neutral ellipsoid contributes, giving $\omega^3/(6\pi^2D\sqrt c)$. At higher frequencies include
$$
\frac{1}{6\pi\sqrt c}\sum_{k=1}^\infty\sum_{n=0}^\infty
k\sqrt{\left[\omega^2-(2n+1)\pi D k/6\right]_+}.
$$
Here the two signs have already been counted. The transverse degeneracy per original area for each sign is $k/12$, since the number of oscillator centers per area is the magnetic phase per area divided by $2\pi$. Integrating W gives the square-root factor. Equivalently, the entire isotropic phase count evaluated at $\omega/\sqrt D$ is multiplied by $\sqrt{D/c}$. At high frequencies after refinement, the leading total is $\omega^5/(5\pi D^2\sqrt c)$ by summing the oscillator levels, as in round14/dimension. The powers three and five survive all these changes. Raw counts and the crossover frequency depend on the coefficients. Per acoustic volume multiply by $D\sqrt c$. The low-frequency coefficient then has its unit-speed value, while the high-frequency coefficient retains the acoustic cycle area. No such invariance is implied if the tensor becomes singular or if additional independent fields are introduced.

## Which length is measured by an echo?

Weight changes alone preserve the edge-count distance when all original weights stay positive and no new edge appears. A shortest XY loop with lifted area p then takes $2\lceil 2\sqrt p\rceil$ edges. The square bound is attained by cutting a corner from a nearly square rectangle. With the extra diagonal, the tested periods are $p=3m^2$ where $m=2/h$. An ordered hexagon with m moves each along X, XY, Y, inverse X, inverse XY and inverse Y gives exactly p in $6m$ steps.

For a general upper bound on area, let A,B,F count X,Y,diagonal edges including reversals. Let r be net forward diagonal count, so net X and Y counts are both −r. Replace diagonal moves by straight segments. Ordering the six directions cyclically maximizes signed area. To see this, in a maximizing cyclic word an edge moved past any following block cannot increase area, so every vertex lies on the left side of each oriented edge. This traces the boundary of a convex polygon. Multiple covers give smaller area than combining corresponding parallel edges. For the ordered polygon the shoelace formula gives $(AB+AF+BF-r^2)/4$. Restoring the diagonal lifts adds $r/2$. Thus n edges accumulate at most $n^2/12+1/4$, excluding $6m-1$ at the tested periods. Reversal handles the negative sign.

The code independently finds the first n at which the maximum lifted return reaches p. For each endpoint it retains the greatest signed area after exactly n edges. A further move depends only on endpoint and adds its area, making the recurrence exact. W cannot shorten a planar loop. The explicit constructions ensure exact p is attainable even if the maximum exceeds it.

At p = 3072, the ordinary and determinant-matched diagonal graphs have gaps near 0.723509 and 0.723530, yet the corresponding lengths are 222 and 192 edges. Their acoustic areas agree while their full planar speed tensors differ. A product of raw edge count, h and frequency therefore depends on the generating set. In contrast, the shortest continuous planar curve enclosing the cycle area in the acoustic metric is a circle of length $\sqrt{4\pi A_{\mathrm{acoustic}}}$. Its product with the gap is $2\sqrt2\pi$ in these models. This last length assumes access to arbitrary continuum directions. The construction only specifies a length. A time measurement requires a signal model. The continuous-time lattice equation has no strict first return tick.

## Numerical controls

The program sweeps $h=1,1/2,1/4,1/8,1/16$. In sector k use Y momentum t and set W momentum to zero at the minimum. With $\theta=2\pi k/p$ the p-site X fiber has diagonal $2(a+b+d)-2b\cos(t+j\theta)$ and forward hopping $-a-d e^{i(t+(j+1)\theta)}$. Minimizing over the boundary twist aligns all hopping phases. Replacing off-diagonals by negative magnitudes gives the exact optimum for each t. Cyclic tridiagonal elimination followed by bisection tests the lowest eigenvalue.

The lowest band is periodic in t with period $2\pi\gcd(k,p)/p$. Sample 16 equally spaced angles. At the exact minimizing t, hold its original complex eigenvector and boundary twist fixed. The derivative of this trial energy vanishes and its second derivative is bounded in magnitude by $2(b+d)$. The sampled minimum therefore exceeds the exact one by at most $(b+d)(\pi\gcd(k,p)/(16p))^2$ in unscaled squared frequency. These angular bounds allow ordinary floating-point roundoff. For excluded sectors apply $\min(a,b)s/(1+s)$ where $s=2|\sin(\pi k/p)|$. This follows by dropping the nonnegative diagonal term and applying the XY commutator energy bound from round11/scaling. The script checks that every sector other than ±1 lies above the upper estimate for k = 1.

At h = 1 the stretched model gives angular frequency 0.62653–0.62659, versus the ordinary model's 0.69977–0.69998. At h = 1/16 all six frequency intervals lie within 0.028% of their respective predictions. Altering only W leaves the gap fixed while changing the mode density. Run python3 run.py with a C++17 compiler to regenerate results.json. The numerical experiment checks gaps and loop lengths. The mode-count scaling here is an analytic consequence of the continuum operator.
