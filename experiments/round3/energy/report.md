# Energy across a breather switch

**Result.** The nonlinear map is globally symplectic. Its prepared breather conserves a positive quadratic on the fixed branch. Switching can change that quadratic even when the trajectory returns to its original plateau. There is no nonconstant globally real-analytic first integral. On every finite quotient an isolated period-six orbit also rules out the entire map being one tick of a continuous autonomous flow on the same phase space. The statements leave open more general nonanalytic invariants.

## Rule and symplectic form

On the integer Heisenberg group or a finite quotient, take the four horizontal steps with adjacency $A$ and $L=4I-A$. Write $x=u_{t-1}, y=u_t$ and

$$
T(x,y)=(y,z),\qquad z=2y-x-\tfrac14(Ly+V D(y)y),
$$

where $D(y)$ is diagonal with entries $S(|y_i|)$. Put $s=\min(1,\max(0,10(r-0.32)))$ and $S(r)=s^2(3-2s)$. Take $7\le V\le8$. On the infinite group use real square-summable fields.

The derivative is

$$
DT=\begin{pmatrix}0&I\\-I&H(y)\end{pmatrix},\quad
H=2I-L/4-(V/4)\operatorname{diag}\big(S(r_i)+r_i S'(r_i)\big).
$$

Since $H$ is self-adjoint, direct substitution preserves the canonical pairing $\langle dx,dy'\rangle-\langle dy,dx'\rangle$ on tangent vectors. Equivalently with $q=y,p=y-x$, kick $p$ by minus the gradient of

$$
U(q)=\langle q,Lq\rangle/8+(V/4)\sum_i\int_0^{q_i}sS(|s|)\,ds
$$

and then drift $q$ by the new $p$. The ordered pair of shears is exact. This alone gives no conserved Hamiltonian for the combined map.

## Exact budget and a compact counterexample

For a fixed diagonal plateau mask $P$ with entries zero or one define

$$
E_P(x,y)=\tfrac12\|y-x\|^2+\tfrac18\langle x,(L+VP)y\rangle .
$$

It is nonnegative because $0\le M=L+VP\le16I$. Indeed for $c=(x+y)/2$, $v=y-x$, it equals $\langle c,Mc\rangle/8+\langle v,(16I-M)v\rangle/32$. Substituting the update gives the exact identity

$$
E_P(y,z)-E_P(x,y)=\tfrac V8\langle(P-D(y))y,z-x\rangle .
$$

The period-three breather with its center saturated and the exterior off uses the same $P$ forever. A transition can have either sign in this budget. Reversing the trajectory exchanges $x,z$.

Here is a single excursion ruling out even a nonanalytic invariant that agrees with the free quadratic $E_0$ on every pair of low frames. At the origin set $x_e=-0.14,y_e=0.43$. Give each of its four neighbors amplitude $0.30$ in both frames and set every other entry to zero. Calculate the preceding frame $w$ from $x,y$, then $z$ and the following frame $v$ from the recurrence. Both $(w,x)$ and $(z,v)$ are entirely below $0.32$. Only the central entry of $y$ is active. In fact

$$
z_e=0.87-0.1075 V,\qquad
E_0(z,v)-E_0(w,x)=\tfrac V8(0.43)(-0.14-z_e)<0 .
$$

To check the thresholds without rounding, compute $w,z$ and the candidate free update $v$ at $V=7,8$. Their sup norms are respectively $(0.27,0.1175,0.205)$ and $(0.27,0.1075,0.3125)$. The candidate fields are affine in $V$ between endpoints, so convexity proves the bounds throughout. The rational check uses coordinates modulo seven. All supports are in word radius three, which injects in this quotient since horizontal coordinates have magnitude at most three and $|z|\le2$ there. Thus this particular test is equally valid on the infinite group. At $V=7.4740218984$ the two energies are $0.26885$ and $0.1858758961$.

## Why a globally analytic repair fails

Suppose a globally real-analytic $F$ satisfies $F\circ T=F$. Write $T_0$ for the free linear map and $T_i$ for the linear map with only site $i$ saturated. Both equal $T$ on respective nonempty open sets. The analytic identity theorem gives $F\circ T_0=F\circ T_i=F$ everywhere. This also holds on the infinite Hilbert space by restricting each identity to affine lines from its open set.

The composition $T_0^{-1}T_i$ adds $Vy_i/4$ to $x_i$ and leaves every other coordinate fixed. Freeze all variables except $a=x_i,b=y_i$. Then $f(a+Vb/4,b)=f(a,b)$. Locally expand $f=\sum_{j\ge0}c_j(a)b^j$ near $b=0$. The coefficient of $b$ forces $c'_0=0$. Inductively, once $c_0,\ldots,c_{j-1}$ are constant, the coefficient of $b^{j+1}$ forces $c'_j=0$. Analytic continuation gives independence of $x_i$ everywhere. Apply at each site and use density of finite coordinate changes. Now $F$ depends only on $y$, and $T_0$ sends $y$ to a vector that ranges over the entire space as $x$ varies. Hence $F$ is constant.

This excludes polynomial and quadratic global energies. The gate itself is only continuously differentiable, so the analyticity hypothesis materially limits the conclusion.

## A separate obstruction to autonomous time interpolation

On any finite quotient the spatially uniform sequence

$$
a,a,0,-a,-a,0,\ldots,\qquad S(a)=4/V
$$

is an exact least-period-six solution. This is a different orbit from the localized period-three breather. Along this orbit every Laplacian eigenspace of eigenvalue $\lambda\in[0,8]$ reduces the tangent map to $J(h)=\left(\begin{smallmatrix}0&1\\-1&h\end{smallmatrix}\right)$ with

$$
h=c=2-\lambda/4\quad(q=0),\qquad
h=d=1-\lambda/4-VaS'(a)/4\quad(|q|=a).
$$

Here $0.5\le s(a)\le0.6$ by monotonicity of the gate, so $a\ge0.37$, $S'(a)\ge14.4$ and $d<-1$. The half-period product $J(c)J(d)^2$ has determinant one and trace $c(d^2-1)-2d>2$. The full-period product is its square. Thus no multiplier equals one and the point is isolated among fixed points of $T^6$ by the inverse function theorem.

If a continuous autonomous flow $\phi_t$ had $\phi_1=T$, the path $\phi_t$ of this point would consist entirely of fixed points of $T^6$, by commutation. Isolation forces that path to be constant, contradicting least period six. This argument excludes even non-Hamiltonian autonomous flows on these same finite-quotient fields. Uniform nonzero configurations are outside infinite-volume $\ell^2$. Scheduled dynamics, hidden clocks and interpolation restricted to a branch fall outside the obstruction.

## Numerical controls

Run `python3 run.py` here. It writes `results.json` with exact rational checks and double-precision trajectories. The tangent pairing was preserved exactly at $-2877/10000$ for two test vectors spanning a field of mixed amplitudes.

For the longer trajectories all three coordinates are reduced modulo seven, giving 343 sites. We recompute the branch profile using 64 iterations of the off-center resolvent series and obtain $V_7=7.47404376508$. It is a finite-volume control. With that profile $q$, use the time-symmetric start $u_0=q$, $u_1=q-(Lq+VD(q)q)/8$ with each trial's own $V$. Hold the reference mask fixed at the center. Evaluate the quadratic directly after every update and separately sum the exact budget increments.

| Quantity | Tuned $V_7$ | Detuned $V_7-0.02$ |
|---|---:|---:|
| Initial energy | 0.4023603 | 0.4036072 |
| First center departure from saturation | none through 128 | 34 |
| Change through update 36 | below $10^{-15}$ in magnitude | +0.0002447634 |
| Maximum absolute change through 128 | $1.12\times10^{-16}$ or less | 14.49239 |
| Largest budget mismatch | $1.12\times10^{-16}$ or less | $6.22\times10^{-15}$ or less |

The detuned changes at updates 64 and 96 were +10.85 and +1.74. The discrepancy can shrink again. Long finite-volume traces are illustrative, sensitive to recurrences and rounding. The algebraic switch calculation independently establishes failure of global conservation for the branch energy.
