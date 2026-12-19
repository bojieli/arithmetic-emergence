# A single-site launch with independent tolerances on the force and the seed

**Theorem.** On the infinite integer Heisenberg group with the four horizontal right steps, let $L=4I-\mathrm{Adj}$. Consider
$$
u_{t+1}+u_{t-1}=2u_t-\tfrac14[Lu_t+F_b(u_t)] .
$$
The same odd onsite function is used everywhere. For $r\ge0$ take $F_b(r)=0$ through $0.31$, $6r+b/2$ on $[0.42,0.58]$, and $6r+b$ on $[0.84,1.16]$. Continuous interpolation elsewhere can be arbitrary. Launch two **equal** frames at any site $e$,
$$
u_0=u_1=D\delta_e,\qquad 1.469\le b\le1.479,\quad 0.545\le D\le0.546 .
$$
The entire rectangle works. At every integer time, the center lies between $0.425$ and $0.575$ for $t=0,1\bmod 3$, and between $-1.077$ and $-0.923$ otherwise. Every exterior magnitude stays below $0.25$. The launch site retains over 59% of the instantaneous squared displacement. These bounds require no prepared spatial profile or adjustment of $D$ to $b$.

The two equal frames correspond to symmetry about a half tick. The construction proves bounded trapping with recurring signs. The full trajectory may contain additional frequencies. The result does not establish attraction, propagation, arbitrary two-frame stability, or an origin for the chosen onsite force.

## Proof

**Two spatial modes.** Write $P$ for the center projection, $B$ for adjacency with the center removed, and $j$ for the indicator of its four neighbors. For $c>4$ put
$$
x(c)=-(cI+B)^{-1}j,\qquad R(c)=-\langle j,x(c)\rangle .
$$
As $\|B\|\le4$, the inverse exists. By the two block rows of $L+vP$, $(1,x(c))$ has eigenvalue $4+c$ when $v=c-R(c)$. In particular, put $a=(1,x(8))$, $V_*=8-R(8)$ and $A=b/(V_*-6)$. For $M=L+6P$ let $d=(1,x(c_*))$ with $c_*-R(c_*)=6$. The function $R$ is strictly decreasing by the resolvent derivative. The estimates below ensure a solution and give
$$
6.63<c_*<6.67,\quad 1.4739<V_*-6<1.4741,\quad
0.996<A<1.004,
$$
$$
\|x(8)\|<0.271,\quad \|x(c_*)\|<0.341,\quad
0.090<\langle x(8),x(c_*)\rangle<0.092 .
$$
All norms here are in $\ell^2$. Let $E$ be projection onto $d$ and $Q=I-E$. Then $\|Q\delta_e\|<0.324$. The spectrum of $M$ on $Q$ lies in $[0,8]$. Indeed $M\ge0$ and a spectral subspace above 8 of dimension two would contain a vector vanishing at $e$, contradicting $L\le8I$.

**Half-tick cancellation.** Let $s_t$ repeat $(1/2,1/2,-1)$. In the proposed branches the forcing is $6Pu_t+b s_t\delta_e$. A particular solution is $A s_t a$ since $(L+V_*P)a=12a$ and $b=A(V_*-6)$. To cancel its exterior on both launch frames take
$$
h=D\delta_e-Aa/2,\qquad
u_t=A s_t a+G_t h,\qquad
G_t=\frac{\cos((t-1/2)\Omega)}{\cos(\Omega/2)},\qquad
\Omega=\arccos(I-M/8).
$$
Here $G_0=G_1=I$ and $G_t$ solves the homogeneous comparison recurrence. Its norm on $Q$ is bounded by $\sqrt2<1.415$ and on $E$ by $\sqrt{16/(16-10.67)}<1.74$. By the estimates above,
$$
\|h\|^2\le0.048^2+(1.004\cdot0.271/2)^2<0.145^2,
\qquad
\|Eh\|\le|\langle d,h\rangle|
=\left|D-\tfrac A2\langle d,a\rangle\right|<0.0035.
$$
Therefore $\|G_t h\|<0.212$. At the center its magnitude is bounded more tightly by
$$
\|Q\delta_e\|\,1.415\|h\|+1.74\|Eh\|<0.073 .
$$
This proves the center intervals in the theorem.

**Closing the nonlinear branches.** Take $e$ at the identity. The right steps are $(x\pm1,y,z)$ and $(x,y\pm1,z\pm x)$ from $(x,y,z)$, with matched signs for the latter. Both the spatial mode and correction are invariant under the graph automorphisms $(x,y,z)\mapsto(-y,x,z-xy)$ and $(x,y,z)\mapsto(x,-y,-z)$. Away from the central axis, sites belong to four-element rotation orbits. Their magnitudes are therefore bounded by $(1.004\cdot0.271+0.212)/2<0.25$. Nonidentity central sites form reflection pairs and have word distance at least four. The inverse series for $x(8)$ there starts at power three of $B$, giving pointwise bound $\sum_{k\ge3}2^{-k}/8=1/32$. Thus central exterior sites have magnitude at most $1.004/32+0.212/\sqrt2<0.25$. This verifies every branch and proves the candidate satisfies the actual recurrence. The total exterior norm is less than $0.349$ on the small frames and $0.485$ on the large ones. Combining these with the lower bounds $0.425$ and $0.923$ on the respective center magnitudes gives a squared displacement fraction above $0.59$.

## Reproducible estimates and independent dynamics

Run **python3 run.py** with the standard library to regenerate results.json. The proof estimates use exact rational arithmetic. Truncate $x(c)=-\sum_{k\ge0}(-B)^k j/c^{k+1}$ to 14 terms at $8,6.63,6.67$. The omitted norm is bounded by $2(4/c)^{14}/(c-4)$. Multiplying this error by two bounds the error in $R(c)$. The graph is bipartite by parity of $x+y$, so the terms contributing at each site all have the same sign and absolute values decrease with $c$. Consequently the truncation at $6.67$ gives a lower bound on the mixed inner product when paired with the truncation at 8. For the upper bound use $6.63$ with both error terms bounded by Cauchy–Schwarz. The program checks the stated margins by rational inequalities and stores the exact fractions.

Separately, a floating-point update on quotients modulo 9 and 13 uses linear bridges, extending the last affine branch above 1.16. It starts from the two single-site frames and uses no mode data. The four corners and midpoint of the parameter rectangle were tested through tick 384. Across the ten runs, small center values ranged from 0.45906 to 0.54600, large magnitudes from 0.97774 to 1.02109, and the largest exterior magnitude was below 0.15767. Finite quotients are a numerical cross-check. The all-time statement uses the infinite-group proof.
