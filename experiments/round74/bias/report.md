# Bias opens a weak coupling and also an unstable band

**A small static bias alone lifts the zero-frequency pole. Retuning the short-step coupling restores a pole with squared-field residue proportional to the bias squared. Every sufficiently small nonzero fold on this local branch has an exponentially growing spatial perturbation on an infinite axial lattice.** At zero bias an exact cancellation survives even if the solution breaks sign symmetry. These conclusions concern a prepared checkerboard and linear response, without a gravitational interpretation.

## System and periodic branch

Use the even [R72 graph](../../round72/topband/report.md), including the counter, with steps of weights κ and 1 at strides one and five. Let L be the positive spatial Laplacian, S the checkerboard, C=12(1+κ) and SLS=C−L. At h=.2 let D=h⁻²=25. We add a spatially uniform, time-independent force b to the centered update

\[
 δ_{tt}u+Lu+f(u)=b,\qquad f(u)=u(1-.2\log|u|).
\]

The numerical floor is inactive on the local periodic branch. Take u=P+SQ, with four samples P=(x,y,y,x), Q=(A,B,−B,−A), followed by P repeated and Q negated. Both have a reflection point between samples −1 and 0. With z=(A,B,x,y), let g(s,t)=[f(s+t)+f(s−t)]/2 and j(s,t)=[f(s+t)−f(s−t)]/2. The four equations are

\[
 R(z,C)=\begin{pmatrix}
 D(B-A)+CA+g(A,x)\\
 D(A-3B)+CB+g(B,y)\\
 D(y-x)+j(A,x)\\
 D(x-y)+j(B,y)
 \end{pmatrix}=b e,\qquad e=(0,0,1,1)^T.
\]

The Jacobian J with respect to z is symmetric. At fixed C,x solve the first two rows and the difference of the last two rows. Their common last value determines b. Differentiating this constrained solution at fixed C gives v=∂z/∂x and Jv=bₓ e. A fold bₓ=0 supplies a zero mode.

At x=0 the positive ratio r=B/A satisfies D(2+r−1/r)=−.2 log r. The critical C₀=14.506907304604, κ₀=.20890894205035, yields A₀=84.79319, B₀=35.20998. The checkerboard block K of J has largest eigenvalue −.2 with eigenvector (A₀,B₀) and negative second eigenvalue. The ordinary block has a simple zero with positive eigenvector (1,η), η=1.00352172, and negative second eigenvalue. Thus the three constrained equations have an invertible derivative in (A,B,y), since e has nonzero overlap with the zero mode. The implicit function theorem gives a local analytic family. The remaining time-parity blocks are invertible by the [four-tick spectral reduction](../../round72/checkpole/report.md) with this C and D. The analysis addresses this local, reflection-symmetric family.

## Nonlinear normal form

Under x→−x the quantities y and b are odd and A,B are even. At x=0 the checkerboard amplitudes scale by exp(5(C−C₀)), so the ordinary block changes by −(C−C₀)I. At C=C₀ the order-x² changes in A,B have coefficients

\[
 (p,q)^T=K^{-1}(.1/A₀,.1η²/B₀)^T.
\]

Both are negative since the inverse of this negative definite two-by-two matrix with positive off-diagonal has negative entries. Projection on (1,η) eliminates the unknown cubic change of y. Writing d=C−C₀ gives

\[
 b=-k d x+c x^3+O(d^2x+dx^3+x^5),\quad
 k=\frac{1+η^2}{1+η},\quad
 c=\frac{-.2(p/A₀+qη^2/B₀)+(.2/6)(1/A₀^2+η^4/B₀^2)}{1+η}.
\]

Here k=1.001764 and c=3.98432×10⁻⁵>0. Hence bₓ is positive at fixed C₀ for small x≠0. The fold instead requires d=3cx²/k+O(x⁴) and b=−2cx³+O(x⁵). At fixed C₀ a bias of +3.98581×10⁻⁵ gives x=1 and bₓ=.000119604. At the retuned fold x=1 the bias has the opposite sign.

## Exact cancellation for the squared-field source

For ANY periodic orbit away from the floor, write J for the full periodic derivative on space and time with the standard inner product. The identity uf′(u)=f(u)−.2u gives

\[
 Ju=b\mathbf1-.2u,\qquad Jv=0\ \Longrightarrow\
 \langle v,u\rangle=5b\langle v,\mathbf1\rangle .
\]

The same identity holds in the reduced coordinates with e replacing the constant. It requires no sign symmetry of the orbit. At b=0 the source proportional to u, obtained by varying u²/2, is exactly orthogonal to every periodic zero mode. At a simple fold with b≠0 this coupling is nonzero.

For a normalized spatial harmonic with L eigenvalue μ, the ordinary and checkerboard variations have spatial eigenvalues μ and C−μ. Their static reduced derivative is J+μW with W=diag(−1,−1,1,1). The susceptibility to a **positive** applied right-hand side proportional to u, measured by the change of the mean u²/2, is zᵀ(J+μW)⁻¹z/2. The factor 1/2 averages the two distinct time samples. The sign reverses if the interaction is added to the potential with positive sign. At the fold its residue is

\[
 \lim_{μ\downarrow0} μχ=\frac{(v^Tz)^2}{2v^TWv}
 =\frac{25b^2(v^Te)^2}{2v^TWv}.
\]

The denominator stays positive near the critical orbit. The prefactor tends to 25(1+η)²/[2(1+η²)]. For x=1 the residue is 1.58643×10⁻⁷. A regular background of order −21,100 masks the pole until very small μ. Subtracting the explicit response −5z before multiplying by μ gives 1.58594×10⁻⁷ at μ=10⁻⁸. This is a formal periodic particular response. At μ=0 a drive with nonzero projection has no such solution.

## Why a small bias is dynamically dangerous

On each spatial pair the tangent step uses a symmetric two-by-two stiffness matrix with diagonals μ+g′ and C−μ+g′ and off-diagonal j′. Here g′ and j′ are the half-sum and half-difference of f′ at Q±P. The sign of j′ flips after four ticks. Multiply the four-step transfer by the sign reversal of the checkerboard component and its previous value to obtain M. The full eight-step transfer is M². Both matrices are symplectic. The two quantities ζ+1/ζ for reciprocal eigenvalue pairs ζ solve a quadratic with discriminant

\[
 Δ=2\operatorname{tr}(M^2)-(\operatorname{tr} M)^2+8.
\]

Negative Δ forces complex values and exponential growth. In blocks ordered by component, write M as [E,F;G,H]. Symplecticity gives det E+det G=det H+det F=1. Thus

\[
 Δ=(\operatorname{tr} E-\operatorname{tr} H)^2+
 4[\det F+\det G+\operatorname{tr}(FG)].
\]

At x=0 the off-diagonal blocks vanish. The traces cross at a μ* in (.00030570929,.00030570931). Along the fold C−C₀ is even in ξ=x/A₀ and so are E,H. At this same μ* the trace difference squared is O(ξ⁴). F,G are odd. Only their first derivatives are needed for the quadratic term.

The replay file `certificate.py` uses exact integer intervals at scale 10³⁰. It brackets r using 40 rational terms of twice the inverse hyperbolic tangent series for −log r with argument (1−r)/(1+r) and the geometric tail bound. It brackets C₀ by the determinant equation (Dr+C₀+.2)[D(1/r−2)+C₀+.2]=D². A sign change in the trace difference then brackets μ*. The code propagates the two diagonal blocks at zero and off-diagonal derivatives using the signed amplitudes .2 times (1,η/r,−η/r,−1) divided by D in the transfer. The resulting coefficient of ξ² is between **−.000171701260 and −.000171701258**. This proves Δ<0 for all sufficiently small nonzero ξ on the fold without assuming a continuum time limit. The same leading coefficient applies on any smooth continuation with C−C₀=O(x²). The axial spectrum on an infinite lattice contains μ*. A short ring can miss the narrow band.

|x|κ at fold|b|Squared-field residue|Numerical interval with Δ<0|
|---:|---:|---:|---:|---:|
|.1|.2089090415|−7.969×10⁻⁸|1.587×10⁻¹³|.000282 to .000330|
|.5|.2089114275|−9.960×10⁻⁶|2.480×10⁻⁹|.000196 to .000439|
|1|.2089188796|−7.965×10⁻⁵|1.586×10⁻⁷|.000111 to .000596|
|2|.2089486244|−6.364×10⁻⁴|1.013×10⁻⁵|.0000128 to .000982|

The numerical intervals track this one collision only. At x=1 an 1800-site W ring has first μ=.00030716 and growth rate .00345 per time unit. A 500-site first harmonic is outside the interval. Tiny apparent zero-mode growth in floating-point output at the fold is unreliable because the prescribed root is marginal.

## Removing the force

At the x=1 fold hold κ fixed and remove b. Solving the periodic equations at zero bias gives the symmetric branch and a nearby pair x≈±1.73162. Their slopes are −.00011946 and +.00023919 respectively, so none recovers the pole. At this detuning both also show growing homogeneous perturbations. Returning the control parameter and preparing the original x=0 state restores the original marginal, energy-decoupled pole.

For a direct switch test continue the exact two-sublattice recurrence from the x=1 initial slices without retuning. Sample the ordinary field at the same phase every eight steps. With bias maintained the maximum deviation from one was 7.1×10⁻⁹ over 2048 periods. With bias removed the ordinary component reached 2.489 at period 128 and −1.709 at 256. Over the last 1024 periods it ranged approximately from −12.22 to 7.75. The switch does not produce prompt relaxation to the symmetric state. This finite test is confined to the invariant spatial pair, excludes nonuniform noise, and provides no asymptotic stability claim.

Run `python3 run.py` with Python 3 and its standard library. The certificate covers the infinitesimal instability sign. Branch values, band widths, response values and switch trajectories are exploratory floating-point checks. The additive bias is a new external force. A weak formal pole in this unstable, tuned background supplies no evidence of universal attraction.
