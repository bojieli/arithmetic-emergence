# Stationary period-three cores on the six-edge graph

**Result.** The same spatial graph used for directed event order supports an exponentially localized period-three solution of a homogeneous scalar recurrence. Two equal single-site launch frames retain more than 80% of squared displacement at that individual site at every tick. This pins the core simultaneously in X, Y, W and the central residue. The launch need not be exactly periodic. The construction supplies the nonlinear force. It proves neither transport nor that arithmetic selects this force.

## Rule and exact orbit

Use $(x,y,w)\in\mathbb Z^3$, $z$ modulo $p\ge5$. X increments $x$, Y increments $y$ and adds $x$ to $z$, and W increments $w$. Include all three inverses. The proof also applies to the periodic base sizes in the order experiment. Write $L=6I-\mathrm{Adj}$. At every site take
$$
u_{t+1}+u_{t-1}=2u_t-\tfrac18(Lu_t+F_b(u_t)).
$$
The odd onsite function vanishes through magnitude 0.30. On positive inputs it equals $b/2$ on $[0.36,0.64]$ and $b$ from 0.80 upward. Join the gaps linearly. Let $17.5\le b\le17.75$. Knowing any two consecutive frames determines both future and past. The coefficient $1/8$ places the period-three spatial eigenvalue 24 above the free band $[0,12]$.

Choose any site $e$. Let $B$ be adjacency with the center removed and $j$ the indicator of the six neighbors. Set
$$
a_e=1,\qquad a_{\mathrm{out}}=-(18I+B)^{-1}j,\qquad
R=-\langle j,a_{\mathrm{out}}\rangle,\qquad V=18-R .
$$
The inverse series converges since $\|B\|\le6$. Its first $r$ terms reach graph distance at most $r$. The omitted $\ell^2$ norm is at most $(\sqrt6/12)3^{-r}$. This controls each base direction since a graph step changes any base coordinate by at most one. Also $\|a_{\mathrm{out}}\|_\infty\le1/12$. Direct block substitution gives $(L+V P_e)a=24a$ where $P_e$ projects onto $e$.

There are no triangles, so $\langle j,Bj\rangle=0$. For the spectral probability measure of $B$ at $j/\sqrt6$, both $(18+s)^{-1}$ and $(18+s)^{-2}$ are convex on $[-6,6]$. Their expectations lie between the value at zero and the midpoint of the endpoint chord. Consequently
$$
1/3\le R\le3/8,\quad
\|a_{\mathrm{out}}\|_2^2\le3(12^{-2}+24^{-2})<0.162^2,
\quad 0.990<A=b/V<1.008.
$$
Let $s_t$ repeat $(1/2,1/2,-1)$. Then $u_t=A s_t a$ stays in the plateaus with $F_b(u_t)=b s_t\delta_e$. This verifies the exact orbit. The projection $P_e$ appears only in the proof. The simulation applies the same local rule everywhere.

## All-time guarantee for a point seed

Set $u_0=u_1=D\delta_e$ with $0.49\le D\le0.51$, independently of $b$. On the proposed plateaus, the force is prescribed by the same signs as the exact orbit. The difference therefore obeys the free recurrence. Its candidate solution is
$$
u_t=A s_t a+
\frac{\cos((t-1/2)\Omega)}{\cos(\Omega/2)}
(D\delta_e-Aa/2),\qquad
\Omega=\arccos(I-L/16).
$$
Since $\cos^2(\Omega/2)=I-L/32\ge5I/8$, the multiplier norm is at most $\sqrt{8/5}$. The initial mismatch has norm at most $\sqrt{0.015^2+(1.008\cdot0.162/2)^2}<0.084$. The correction stays below 0.107 in norm for all integer times. Every exterior magnitude is below $1.008/12+0.107<0.192$. At the center the small frames lie in $(0.388,0.611)$ and large frames in $(-1.115,-0.883)$. These margins close the nonlinear argument exactly.

On small frames the entire exterior norm is below $1.008\cdot0.162/2+0.107<0.192$, so the center fraction exceeds $0.388^2/(0.388^2+0.192^2)>0.80$. On large frames use center magnitude above 0.883 and exterior norm below 0.271. The bounds persist if a common perturbation of norm up to 0.003 is added to both frames, with a slightly reduced concentration margin. No control of arbitrary independent velocity noise is assumed.

## What central blindness changes

A launch blind to the central residue uses identical values on every $z$ over the base origin. This invariant subspace evolves exactly as the cubic base graph since Y merely permutes equal values. At equal per-site amplitude $D$, the proof above applies to the base. The trapped fraction splits evenly over $p$ sites. This launch costs $p$ times the squared norm of a resolved point launch.

At equal total squared norm the per-residue amplitude is $D/\sqrt p$. The free half-tick propagator on the base gives a uniform site bound $\sqrt{8/5}\,0.51/\sqrt5<0.30$. The force never switches on. On the infinite base the mean squared displacement in any fixed finite region tends to zero in Cesàro average. Indeed the Fourier symbol $6-2\sum_i\cos k_i$ has zero-volume level sets by slicing in one coordinate. The site time series is a sum of Fourier coefficients of atomless finite measures under the two phase maps $\pm\Omega$. Averaging their squared moduli kills off-diagonal phase pairs by the geometric sum formula, and the diagonal has zero measure. Finite periodic bases can recur.

These controls distinguish the ability to address a single central residue from the ability to localize a base position. The proof itself needs only a six-regular triangle-free graph. It cannot identify a Heisenberg commutator from the existence of a core.

## Full-graph validation

Run **python3 run.py** with the standard library. It checks the rational inequalities, computes a 32-term test profile, and updates all residues directly through tick 122. The table gives minimum single-site and base-origin fractions over ticks 2–122, and the mean base fraction over ticks 99–122, for $(L_x,L_y,L_w,p)=(10,15,10,5)$ at $b=17.625$, $D=0.5$ for the point launch.

| Launch | Minimum site | Minimum base | Late mean base |
|---|---:|---:|---:|
| Prepared orbit | 98.04% | 98.04% | 98.04% |
| Resolved point | 95.11% | 95.11% | 97.17% |
| Blind, same site amplitude | 18.99% | 94.96% | 97.07% |
| Blind, same total norm | below 0.01% | below 0.01% | 0.16% |

Across this graph and $(9,9,9,9)$ and $(12,12,12,6)$, all nine point runs retained at least 94.86% on the launch site. Each plane $x=0$, $y=0$, $w=0$ separately retained over 97.5%. The prepared orbit error stayed below $10^{-11}$. These are amplitude fractions and numerical agreement checks. They provide no conservation law for nonlinear energy and no moving clock.
