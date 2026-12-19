# Test 4. Does a reversible scalar wave generate source-free electromagnetism?

**Verdict.** The scalar recurrence carries one oscillator at each nonzero ordinary character. A Maxwell field in three commuting spatial directions carries two independent transverse oscillators. The Heisenberg relations do yield a consistent gauge complex *after* one chooses additive edge potentials and loop measurements. Even this enlargement has a different long-wave spectrum from cubic vacuum Maxwell theory. The original scalar model supplies neither the additional independent preparations nor the choice of a gauge-field action.

The character arguments use finite quotients or generalized plane waves. Readouts are linearized at a stationary homogeneous vacuum, commute with spatial and temporal translations and act on those modes, as finite stencils do. Mode-wise weighted estimates assume translation-invariant uniformly bounded coercive weights.

## Test contract and degrees of freedom

On the discrete free class-two group on two generators, let X,Y act by right shifts of the field argument, with $XY=ZYX$ and Z central. A coordinate realization useful only for computation is $(x,y,z)(u,v,w)=(x+u,y+v,z+w+xv)$. Write $\delta_U=U-I$ and use the counting inner product. The positive generator Laplacian and the specified recurrence are

$$
L=\delta_X^*\delta_X+\delta_Y^*\delta_Y,\qquad
u_{t+1}=2u_t-u_{t-1}-Lu_t/4 .
$$

The bound $0\le L\le 8I$ follows from unitarity. The update is reversible by solving for the previous field. Its conserved quadratic form is $\|u_t-u_{t-1}\|^2/2+\langle Lu_t,u_{t-1}\rangle/8$ for real fields, by taking the inner product with $u_{t+1}-u_{t-1}$. Conservation tests the integrator, not the spin of the field.

Ordinary one-dimensional characters force $Z=1$. Put $X=e^{ik_x}$, $Y=e^{ik_y}$ and $p^2=|\delta_X|^2+|\delta_Y|^2$. Then $4\sin^2(\omega/2)=p^2/4$. The two initial values per site are the position and velocity data of one second-order oscillator. The two time-frequency signs are shared by every real oscillator. At fixed generic k and **positive** frequency the eigenspace is complex dimension one; real fields impose conjugacy on the opposite sign and opposite momentum. No differentiable translation-equivariant readout linearized at a homogeneous vacuum can map that mode onto two independent transverse polarizations at the same k and frequency. Derivatives and delayed copies only multiply the same amplitude. This is a linear-response obstruction, allowing neither a hidden second field nor symmetry breaking in the readout.

The tempting assignment $E=(\delta_Xu,\delta_Yu)$ is longitudinal. Its Gauss residual is $Lu$, generically nonzero. Moreover the apparent square in X,Y is an open path on this group. A naive curl on a gradient gives $(XY-YX)u=(Z-I)YXu$. Central sectors beyond ordinary characters exist but do not transform as extra copies of the same ordinary momentum. On an M-site quotient, the scalar recurrence has $M-1$ nonconstant oscillators altogether. The finite controls below test the whole quotient as well as its ordinary characters.

## A gauge complex from the relator words

Make a new assumption. Assign a real potential to each oriented generator edge, with reversed edge contributions negated, and read circulation on closed words. A vertex potential $f$ adds its endpoint difference to each edge. This change cancels on every closed word. The resulting redundancy is the linearized abelian gauge transformation. A choice of compact phases, charge normalization and quantum dynamics would require more assumptions.

First allow an **independent** central edge c, alongside a,b on X,Y, respectively. The paths XY and ZYX have the same endpoint. The two commuting relations XZ=ZX and YZ=ZY close two further loops. Subtracting line integrals gives

$$
D(a,b)=(I-ZY)a+(X-Z)b,\qquad D(\delta_X f,\delta_Y f)=\delta_Z f,
$$

$$
d_0 f=(\delta_X f,\delta_Y f,\delta_Z f),\quad
d_1(a,b,c)=\bigl(D(a,b)-c,\ -\delta_Z a+\delta_X c,\ -\delta_Z b+\delta_Y c\bigr),
$$

$$
d_2(F,G,H)=\delta_Z F+D(G,H).
$$

The identity for D and centrality give $d_1d_0=0$ and $d_2d_1=0$ exactly. A consistent vacuum-like evolution, **chosen** using Euclidean inner products on these cells and $v=1/2$, is

$$
\dot B=-v d_1 E,\qquad \dot E=v d_1^* B.
$$

It conserves the sum of squared norms and preserves $d_0^*E=0$ and $d_2B=0$ when initially satisfied. These are genuine constraint identities; they do not uniquely determine the equations or their metric.

If the only independent edges are X,Y, then $Z=XYX^{-1}Y^{-1}$ and the circulation along this word is $c=D(a,b)$. Substituting gives the two-component curvature

$$
K(a,b)=-(Z-I)(a,b)+(\delta_X,\delta_Y)D(a,b).
$$

On the right the ordered pair of differences acts on the scalar D. This is a different model from the three-edge dynamics. One cannot simply impose the substitution on the evolving three-edge system without proving that the constraint is invariant. The formulas define a two-edge theory with its own energy.

## What the constraints do and do not buy

At $Z=1$ and $p>0$ use the orthonormal transverse directions $(-\bar\delta_Y,\bar\delta_X,0)/p$ and $(0,0,1)$. The remaining horizontal direction is the pure gradient. In this basis the extended curvature energy matrix is

$$
d_1^*d_1\big|_{\perp}=\begin{pmatrix} p^2&-p\\-p&1+p^2\end{pmatrix},
\qquad
\lambda_\pm=\frac{(\sqrt{1+4p^2}\pm 1)^2}{4}.
$$

The two-edge K annihilates gradients and has its only transverse eigenvalue of $K^*K$ equal to $p^4$. Frequencies in the continuous gauge models are $v\sqrt\lambda$. The three-edge model has one quadratic low branch and one finite gap. Its determinant $p^4$ and nonvanishing limiting trace explain the quadratic branch. Uniformly positive, bounded local energy weights preserve these singular-value orders by comparison of norms. See [Müller, Peloso and Ricci on the Heisenberg Hodge Laplacian](https://arxiv.org/abs/math/0508543) for related continuum analysis. This discrete calculation uses the stated word operators directly.

**A stronger two-edge obstruction.** Take any fixed finite list of translation-covariant, finite-support linear measurements of a,b that vanish on all gradients of vertex functions on the infinite group. Each row is a finite weighted edge chain with zero boundary, by testing vertex delta functions. Such a chain is a linear combination of closed paths, by subtracting a fundamental cycle for each edge outside a spanning forest of its finite support. The group presentation after eliminating Z has relators XZ=ZX and YZ=ZY with Z replaced by the commutator. Every identity word is a product of conjugates of these relators and their inverses in the free group. Additive integration makes conjugating paths cancel, leaving a finite sum of translated signed relator circulations. Hence any such measurement is a finite shift combination of rows of K. On the ordinary characters its symbol is $O(p^2)$, and a sum of squares with bounded weights is $O(p^4)$. With a uniformly nonsingular kinetic energy on the transverse sector this excludes a linear-frequency mode for this entire class of curvature energies. The argument concerns fixed local stencils. Finite-torus wrapping cycles, nonlocal inverse derivatives, singular kinetic weights, additional variables and first-order terms outside this action are not covered. The order change has an analogue in the [Rumin complex on contact groups](https://www.degruyterbrill.com/document/doi/10.1515/agms-2024-0002/html). We do not identify this discrete operator with that continuum complex.

## Matched cubic positive control

Keep three potentials, the same incidence convention, time integrator and speed. Make X,Y,Z independent commuting shifts, replace D with $D_0(a,b)=-\delta_Y a+\delta_X b$ and remove the subtraction of c from the first face. The second and third faces and the Bianchi operator use the same formulas with $D_0$ in place of D. All three faces are now ordinary square circulations. For $\xi=(\delta_X,\delta_Y,\delta_Z)^T$,

$$
d_1^*d_1=\|\xi\|^2 I-\xi\xi^* .
$$

There is one gradient and two transverse modes at every nonzero momentum. At $k_z=0$ their frequencies are both $p/2$. Using a staggered step h gives $2\sin(\omega h/2)/h=v\sqrt\lambda$. Thus the low-frequency classification survives time discretization. This is the expected source-free lattice Maxwell benchmark with a divergence-preserving Yee-type update, consistent with [this treatment of Gauss constraints](https://sites.science.oregonstate.edu/~gibsonn/Papers/TR/GibsonTR13.pdf). The control does not presume that physical space was already cubic in the original system.

## Independent finite checks

Reduce each coordinate modulo n, giving $M=n^3$ sites. The exact ranks can also be predicted before constructing any matrix. In a nontrivial central eigenspace $\delta_Z$ is invertible. Then $d_1(a,b,c)=0$ forces $(a,b,c)=d_0(\delta_Z^{-1}c)$ by its last two components. For K the same proof works with $c=D(a,b)$. In the trivial central sector all nonconstant ordinary modes have the ranks computed above. At the constant mode the extended Heisenberg curvature still maps c to −c, while K and the cubic curvature vanish. Counting one oscillatory electric-magnetic pair per nonzero singular value gives ranks $2M-1$, $M-1$ and $2M-2$, respectively.

The script directly injects every basis edge at every site and eliminates the resulting integer columns modulo 65,521. The modular rank lower bound matches the analytic upper bound in every case. No spectral decomposition is needed in this test.

|Sites|Scalar nonconstant modes|Two-edge K rank|Extended Heisenberg rank|Cubic Maxwell rank|
|---:|---:|---:|---:|---:|
|27|26|26|53|52|
|64|63|63|127|126|
|125|124|124|249|248|
|343|342|342|685|684|

For numerical dynamics, choose integer seed fields and initialize $E=d_1^* B_0$, $B=d_1 A_0$. Use 128 staggered steps with $h=1/2$ followed by their inverses. The maximum absolute residual across both geometries and four sizes was below $4.1\times10^{-14}$ for either constraint and below $2.5\times10^{-14}$ after reversal. The scalar recurrence run with its specified unit step had relative energy drift below $2.4\times10^{-15}$. These check numerical implementation. By contrast the naive square curl on the same random gradients gave maximum magnitude 7 or 8 on Heisenberg, zero on cubic. All seeds and exact values are recorded in the script or results.

A separate two-dimensional Gram calculation evaluates $k=(2\pi/n,4\pi/n,0)$. These are symbol samples without allocating a large real-space grid. At n=2048, $p\approx0.00686016$.

|Model|First frequency|Second frequency|
|---|---:|---:|
|Specified scalar, per unit step|0.00343008|absent|
|Two-edge gauge, continuous|0.00002353|absent|
|Extended Heisenberg gauge, continuous|0.00002353|0.50002353|
|Cubic Maxwell, continuous|0.00343008|0.00343008|

A decisive future test would independently prepare two transverse inputs at each of several small, fixed ordinary momenta, recover the rank and poles of the linear response and verify the two divergence constraints. Two independent polarizations at the same positive-frequency pole dispersing with the same nonzero linear slope would contradict the scalar reading and the stated two-edge class, and would challenge the extended word action. A single scalar speed close to a light speed is insufficient evidence. A Maxwell system on a non-Euclidean background can itself have nonstandard dispersion, so this comparison specifically tests the emergence of the ordinary flat-space vacuum at long wavelengths.

Run `python3 maxwell.py` here to regenerate `results.json`. Only the Python standard library is required. No hardware data or physical measurements are claimed.
