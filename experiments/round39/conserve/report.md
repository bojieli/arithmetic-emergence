# Local reversible conservation and the first pulse

**Replacing the onsite logarithmic force by a scalar secant gives an exact two-time energy and an exact local balance law.** The bounded branch is reversible and sends the first signal exactly one edge per tick. Its first amplitudes depend on how the paths merge. Two sites with the same shortest distance and number of shortest paths can differ by 1.75% in the first signal. This is a change of dynamics. It does not establish exact conservation for the original nonlinear update.

## Update and invariant

Use 4,500 sites $(X,Y,Z,W)$ modulo $(10,10,5,9)$. Each site has edges to the two X neighbors, the two neighbors with $(Y,Z)$ shifted by $\pm(1,X)$, and the two W neighbors. Let A be this symmetric adjacency matrix, $K=7I-A$, $h=0.2$ and
$$
V(t)=\tfrac{a}{2}t^2(1-\log t^2),\qquad a=0.1,\qquad V(0)=V'(0)=0.
$$
For consecutive slices z, x, y the original update is $y=2x-z-h^2[Kx+V'(x)]$. Replace the derivative by the componentwise discrete gradient
$$
D(y,z)=\frac{V(y)-V(z)}{y-z},\qquad D(z,z)=V'(z),
\qquad y_i+h^2D(y_i,z_i)=2x_i-z_i-h^2(Kx)_i .
$$
Each site solves one real equation using the present neighbors and two local values. There is no dependence on neighbors' future values. The equation is symmetric under exchange of old and new slices. A unique branch is required for this symmetry to imply a reversible map.

Use the same two-slice diagnostic as in round 38, with local density
$$
e_i(y,x)=\tfrac12\big[(y_i-x_i)^2/h^2+y_i(Kx)_i+V(y_i)+V(x_i)\big],\qquad E(y,x)=\sum_i e_i(y,x).
$$
Subtract $e_i(x,z)$, factor the kinetic difference, and substitute the equation for $y_i-2x_i+z_i$. The discrete chain rule $D(y_i,z_i)(y_i-z_i)=V(y_i)-V(z_i)$ cancels the onsite contribution. This leaves
$$
e_i(y,x)-e_i(x,z)=\tfrac12[z_i(Kx)_i-x_i(Kz)_i]
=\tfrac12\sum_{j\sim i}(x_i z_j-z_i x_j).
$$
Each edge contributes opposite values at its endpoints. The summed invariant is symmetric in its two arguments even though this assignment of local density is oriented in time. Exact conservation here concerns E, a two-slice expression with a cross term in K. The potential on its own is unbounded below for large amplitudes.

## A branch with a proof of existence and reversibility

The unrestricted scalar equation is ambiguous. When x and z vanish everywhere, the local equation admits $y=0$ and $y=\pm\exp(250.5)$. The following sufficient condition includes all simulations. Require initially every slice value in $[-100,100]$ and $E(x,z)\le30$.

1. In this interval $V''(t)=-a(2+\log t^2)\ge -M$, $M=0.1(2+\log 10000)$. The potential has a continuous first derivative and an integrable singularity in its second derivative at zero. Equivalently $V(t)+Mt^2/2$ is convex. Thus the left side of the scalar equation has lower slope $1-h^2M/2>0.977$. This uses monotonicity of secants of a convex function.
2. The six-regular graph gives $I\le K\le13I$. With $m=(x+z)/2$ and $d=x-z$, the cross term is $x^TKz=m^TKm-d^TKd/4$. Since $V(t)\ge-0.05(\log10000-1)t^2$, one obtains
$$
2E(x,z)\ge c(\|x\|^2+\|z\|^2)+21.5\|d\|^2,\qquad
c=0.5-0.05(\log10000-1)>0.0894.
$$
In particular each entry has magnitude below 26.
3. The right side of each scalar equation then has magnitude at most $(1.72+0.24+1)26<77$. Throughout the interval $h^2|D|\le h^2\max|V'|<3.69$. The endpoint values bracket the right side. There is exactly one solution in the interval. Its pair energy is unchanged by the balance law, so the argument applies at every later or earlier step.

The branch interval is fixed in advance. No site needs to evaluate the global energy to update. For a different all-amplitude model, a tangent-line continuation of V as a function of $|t|$ beyond 100 would preserve the lower curvature bound globally. The resulting left side is strictly increasing and onto. That modification would leave these trajectories unchanged and was unnecessary in the code.

## Exact front and its amplitude

Launch $z=0$ and $x=A_0\delta_o$ at the origin. Let $d_i$ be the unweighted shortest-path distance. Until tick $d_i$ every causal input to a previously unreachable site is zero and the bounded root is zero. For a positive launch the first amplitude $f_i$ at a non-source site satisfies
$$
f_i[1+0.002(1-\log f_i^2)]
=0.04\sum_{j\sim i,\ d_j=d_i-1} f_j .
$$
Strict monotonicity and induction show $f_i>0$. Thus the exact first nonzero time equals $d_i$. In contrast, the original rule gives $A_0(0.04)^{d_i}$ times the shortest-path count because its nonlinear term vanishes at the previously silent site. The secant law applies a nonlinear transformation to each precursor sum. The proof is for positive point launches. Opposite-sign sources could cancel.

Independent breadth-first search and time stepping agreed for all 4,500 vertices in all four pulse trials. Maximum relative residual in the front recursions was below $8\times10^{-16}$. The diameter is 14. With unit launch the first neighbor amplitude changes from 0.04 to 0.0394114. At distance 14 the new first amplitudes are 33.78–33.82% of the original values. For launch 0.001 they are 23.49–23.51%.

For unit launch the sites (0,5,2,1) and (8,7,4,6) both have distance 8 and 112 shortest paths. Their secant first amplitudes are $4.81266\times10^{-10}$ and $4.89697\times10^{-10}$. This pair was found by maximizing the amplitude ratio within equal-distance, equal-count classes. A noiseless instrument with fixed absolute threshold $10^{-8}$ registered the unit pulse on its true first tick at 1,427 sites for the original rule and 1,247 for the secant rule, including the source. For launch 0.001 the corresponding counts were 205 and 123. All other detections were late. Conservation affects operational timing here through signal strength.

## Numerical checks

Run Python 3 on run.py with a C++17 compiler. The code uses 300 forward ticks, reverses the steps and compares both recovered slices. The two dense controls reuse identical deterministic pseudorandom data with $|x|\le0.02$ and $|x-z|\le0.01$.

| Initial state | Original maximum relative E drift | Secant maximum relative E drift | Secant maximum absolute local balance residual | Secant round-trip maximum error |
|---|---:|---:|---:|---:|
|Unit point pulse|0.01113|1.57e−14|3.28e−15|2.11e−15|
|0.001 point pulse|0.02254|3.35e−14|6.04e−21|2.54e−17|
|Dense|0.005615|6.66e−15|6.94e−18|2.58e−16|
|Dense, a=0|6.22e−15|6.22e−15|6.83e−18|1.39e−16|

The scalar solver evaluates the secant using the larger absolute argument and a log ratio to avoid subtracting nearby potentials. It tries fixed-point iteration with a relative stopping criterion and has a bracketed bisection fallback. The singularity near zero precludes assuming uniform contraction. All tested updates used at most 21 iterations and no fallbacks. Maximum absolute implicit-equation residual was below $1.2\times10^{-16}$. The conservation and support proofs use exact arithmetic. Finite precision, a noise floor and a cost per iteration are additional limitations of an implementation.
