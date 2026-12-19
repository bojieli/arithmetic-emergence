# Three rectangle registers and the difference between isotropy and averaging

Three central registers still leave **one preferred axis per nonzero character**. Equal weights on three coordinate directions hide that axis in second moments while retaining a detectable difference between axial and diagonal probes. A continuous mixture can hide every directional difference of a sign-even spectral measurement and retain signed products at the same scale. Its preparation then breaks rotational symmetry in a different observable.

## The enlarged graph

Use three integer base coordinates x,y,w and three residues modulo p. Orient the X,Y,W steps so X adds w to the second register, Y adds x to the third, and W adds y to the first. Their inverses undo those steps. The YW, WX and XY rectangles increment the corresponding first, second and third registers by the signed product of their sides. The tests directly walk 1,701 rectangles over seven moduli.

For a single internal Fourier character with vector r, each rectangle in plane j has phase $\exp(2\pi i r_j ab/p)$. With lattice spacing h and fixed physical field $\mathbf B=2\pi\mathbf r/(ph^2)$ the continuum covariant derivatives are
$$
D_x=\partial_x+iB_y w,\qquad
D_y=\partial_y+iB_w x,\qquad
D_w=\partial_w+iB_x y.
$$
Their curvature is the antisymmetric matrix $F_{ij}=\epsilon_{ijk}B_k$. The cyclic formula follows directly by differentiating the three link phases. It has rank two whenever B is nonzero, even if all three components are equal. A rotation and a scalar gauge change reduce the operator to the one-plane magnetic problem of round 33. Spatial eigenvalues are $(2j+1)|\mathbf B|+k_\parallel^2$, with free direction parallel to B. For example a character $(1,1,1)$ gives equal axial measurements yet the body diagonal is free. All components of B must vanish to remove this curvature within the character. A constant central spring contributes a scalar in each sector and cannot change this conclusion.

For the same local logarithmic force, charge moment R and mechanical momentum P obey $\dot P=\dot R\times\mathbf B$ by integration by parts. If the total charge is nonzero and P stays bounded, the charge center cannot drift indefinitely transverse to B. This is a statement about individual continuum clocks with those bounds. An ensemble of independent clocks and a coherent superposition within one nonlinear field need not follow the same equation. The logarithmic term generally mixes superposed characters.

## What a direction-blind detector misses

Use the sign-even spectral probe of round 33. Filter the spatial operator by heat time $\ell^2$, and divide the magnitude at displacement $2\ell\mathbf n$ by the on-site magnitude, with n a unit direction. Writing $\mathbf b=\mathbf B/|\mathbf B|$, $\xi=|\mathbf B|\ell^2$ and $c=\xi\coth\xi$, one obtains
$$
K(\mathbf n,\mathbf b)=\exp[-c+(c-1)(\mathbf b\cdot\mathbf n)^2].
$$
This follows by multiplying the one-dimensional free heat kernel along b and the radial magnetic heat kernel in its perpendicular plane. It is a spectral observable, not real-time diffusion of the nonlinear clock. Average magnitudes over independent preparations. For unequal magnitudes of B the on-site weights are proportional to $\xi/\sinh\xi$.

For equal weights on the six signed coordinate axes the mean field vanishes and the second moment is $I/3$. The averaged filter is
$$
\overline K(\mathbf n)=\tfrac13 e^{-c}\sum_{j=1}^3 e^{(c-1)n_j^2}.
$$
At $\xi=\pi/2$ its value is 0.242880 on an axis and 0.228750 on the body diagonal. The difference is strictly positive by convexity. A single sector's transverse-to-parallel ratio is 0.490324. Even for an isotropic second moment, a prescribed common charge current J has mean squared instantaneous force $2|\mathbf B|^2|J|^2/3$ for fixed magnitude, by the cross-product identity. Cancellation of the mean force permits large deflections of individual members.

There is a sharper restriction for a fixed nonzero magnitude. Suppose a probability measure μ over the sphere gives constant averaged K at every direction. Let σ be μ minus the uniform probability measure. Rotational averaging fixes the constant to the uniform value. Therefore
$$
0=\iint e^{(c-1)(\mathbf b\cdot\mathbf n)^2}\,d\sigma(\mathbf b)\,d\sigma(\mathbf n)
=\sum_{j\ge0}\frac{(c-1)^j}{j!}\left\|\int \mathbf b^{\otimes 2j}\,d\sigma(\mathbf b)\right\|^2.
$$
The power series converges uniformly and every coefficient is positive. Thus all even moments are uniform. Polynomials approximate continuous functions on the sphere, so the antipodally symmetrized measure must be uniform. No finite shell of directions achieves exact isotropy in this probe. Conversely any odd bias in a uniform density leaves every sign-even angular average unchanged.

## A constructive exception for a limited readout

For fixed magnitude, an oriented loop with normal n and signed physical area A has mean complex interference signal
$$
W(\mathbf n,A)=\int e^{it\mathbf b\cdot\mathbf n}\,d\mu(\mathbf b),\qquad t=|\mathbf B|A.
$$
Uniform orientation gives $\sin(t)/t$. This is isotropic and distinguishes some product magnitudes, but it erases sign. More generally any rotation-invariant W must be real because a proper rotation can send n to its negative, conjugating W. Signed multiplication is incompatible with complete rotational symmetry of this single ensemble signal.

Choose instead the probability density $1+P_3(\mathbf b\cdot\mathbf e)$ relative to the uniform sphere, with $\mathbf e=(1,1,1)/\sqrt3$ and $P_3(u)=(5u^3-3u)/2$. It is nonnegative with integral one. Its mean field is zero by $\int_{-1}^1uP_3(u)\,du=0$. The filter K is exactly isotropic. For the loop, averaging the cubic polynomial in azimuth around n gives $P_3(\mathbf n\cdot\mathbf e)P_3(\mathbf n\cdot\mathbf b)$ by expanding the cube. Integrating the remaining exponential gives
$$
W=\frac{\sin t}{t}-iP_3(\mathbf n\cdot\mathbf e)
\left[\left(\frac{15}{t^4}-\frac6{t^2}\right)\sin t
-\left(\frac{15}{t^3}-\frac1t\right)\cos t\right],
$$
with value one at zero. Each positive coordinate normal has $P_3(\mathbf n\cdot\mathbf e)=-2/(3\sqrt3)$. Thus all three oriented coordinate planes retain signed signals, while other orientations reveal the chosen pole. Already at $A=\ell^2$ and $\xi=\pi/2$, $W=0.636620+0.012366i$ on a positive coordinate normal. This example hides orientation from one class of observables. Its radial correlation near 0.234 differs substantially from the free value $e^{-1}=0.367879$.

## Integer approximations and a readout test

Take $\ell=1$, $h=1/n$, $p=4Rn^2$ and approximate a unit vector b by the integer character $\mathbf r=\operatorname{round}(R\mathbf b)$. Then $\mathbf B=(\pi/2)\mathbf r/R$. Sample R equally spaced midpoint heights on the upper hemisphere and 2R azimuths at each height, including antipodes with the stated biased weights. The largest directional rounding error in $\mathbf r/R$ relative to b in Euclidean norm is at most $\sqrt3/(2R)$. The quadrature converges by continuity. The fields approach a continuous shell by increasing the number of supported characters and the physical area per register cycle. This extra limit is a preparation and geometry choice.

|R|Weighted samples|Filter spread over 18 directions|Maximum complex loop error|
|---:|---:|---:|---:|
|8|256|0.001203|0.03661|
|16|1,024|0.000447|0.00631|
|32|4,096|0.0000183|0.00306|
|64|16,384|0.00000845|0.00127|

For input integers a,b between −2 and 2, the physical paths of sides a,b use na,nb signed steps. The largest area is four filter-length squares. Use the continuum W formula as a fixed codebook for all nine integer outputs from −4 to 4. The minimum code distance is 0.024732, so the R = 64 errors leave a positive deterministic margin. Across all 25 operand pairs, three marked planes and 100 repetitions per setting, nearest-complex-value recovery gives 7,500 of 7,500 noiseless, 7,500 at Gaussian noise 0.003, 7,032 at 0.01 and 5,832 at 0.03. Each noise number is the standard deviation per component of the **already averaged** complex readout. The simulation assumes the exact weighted average is accessible. It does not simulate finite-sample preparation noise, and the noiseless repetitions repeat the same 75 settings.

Run python3 run.py. The graph calculation tests the central displacement by direct composition. The spectral values use the continuum kernel with the stated integer characters, and the loop formula is exact on the integer mesh. Removing the odd bias gives identical sign-even values within $10^{-12}$ and zero imaginary loop signals within the same tolerance. No change of the underlying individual magnetic trajectories is implied.
