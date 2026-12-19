# A translation-invariant scalar rule supports a stationary breather

A single amplitude-dependent term suffices to produce a localized period-three orbit on the infinite integer Heisenberg group. The initial profile selects the center. The rule is identical at every vertex. The period and the saturation strength were designed together, so this tests existence and stability of prepared states. It leaves spontaneous formation and mobility open.

## Rule and exact construction

Use $(x,y,z)(a,b,c)=(x+a,y+b,z+c+xb)$ with four right steps along the first two axes. Write $A$ for adjacency, $L=4I-A$, and take
$$
u_{t+1}+u_{t-1}=2u_t-K(u_t)/4,\qquad
K(u)(p)=(Lu)(p)+V S(|u(p)|)u(p).
$$
Use $s=\min(1,\max(0,(r-0.32)/0.10))$ and $S(r)=s^2(3-2s)$. This continuously differentiable rule is reversible by swapping time neighbors and invariant under left translations. The additional amplitude scale and restoring term are model inputs.

Choose any center $e$. Remove its row and column from $A$ to get $B$ and let $b$ indicate its four neighbors. Define
$$
a_e=1,\qquad a_{\mathrm{out}}=-(8I+B)^{-1}b,\qquad
V_* = 8 + \langle b,a_{\mathrm{out}}\rangle .
$$
Both the square-summable and sup operator norms of $B$ are at most four. Thus the Neumann series converges, with $\|a_{\mathrm{out}}\|_\infty\le1/4$, $\|a_{\mathrm{out}}\|_2\le1/2$ and $7\le V_*<8$. Truncation after $r$ terms has error at most $2^{-r}/2$ in the square-summable norm and support within radius $r$. This gives exponential localization.

Let $M=L+V_*|\delta_e\rangle\langle\delta_e|$. Direct substitution in the center row and the complementary rows gives $Ma=12a$. Since $1-12/8=-1/2$, the exact solution is
$$
u_t=\cos(2\pi t/3)a .
$$
Indeed, the center magnitude is always either 1 or 0.5, and every other magnitude is at most 0.25. On this orbit $K(u_t)=Mu_t$. The matrix $M$ is a proof device for the active amplitude branch. The update code evaluates $S$ locally everywhere, without a center parameter.

## Stability in a specified class

Set $u_0=a+h$ with $\|h\|_2\le0.06$ and use the time-symmetric initialization $u_1=u_0-K(u_0)/8$. Since $0\le M\le(8+V_*)I<16I$, the candidate trajectory $\cos(t\arccos(I-M/8))(a+h)$ stays within $0.06$ in $\ell^2$ of the exact orbit for every integer tick. Hence its center magnitude remains at least 0.44 and every exterior magnitude at most 0.31. These strict margins keep the candidate on the same branch forever, proving the nonlinear recurrence by substitution. This is neutral stability for time-symmetric perturbations at the exact parameter. It gives no attraction, no guarantee for arbitrary two-frame errors, and no guarantee for a detuned parameter.

## Numerical test

Run **python3 run.py** in this directory with Python 3 and a C++17 compiler. It builds wave.cpp in a temporary directory and regenerates results.json. The direct recurrence starts from the ten-term truncation, optionally adding $0.05$ at the positive first-axis neighbor, with time-symmetric initialization for each rule. The exact seed error bound including this perturbation is $0.05+2^{-11}<0.06$. The code uses the 32-term approximation to $V_*$. Uniform propagation through tick 36 from radius ten reaches at most radius 46, inside the enumerated radius 50. There is no periodic wraparound.

The core fraction sums $u_t^2+u_{t-1}^2$ in word radius one about the prepared center and divides by the global sum. It measures displacement concentration. The error compares the trajectory with the 32-term profile times the period-three cosine, divided by the norm of that profile.

| Rule | Neighbor addition | Mean core ticks 25–36 | Max relative error ticks 1–36 | Minimum center magnitude |
|---|---:|---:|---:|---:|
| Free | 0 | 1.815% | 1.6531 | 0.00013 |
| Free | 0.05 | 1.775% | 1.6491 | 0.00161 |
| Tuned | 0 | 99.644% | 0.000024 | 0.50000 |
| Tuned | 0.05 | 99.370% | 0.03755 | 0.49375 |
| $V_*-0.02$ | 0 | 99.641% | 0.08113 | 0.41880 |
| $V_*-0.02$ | 0.05 | 99.365% | 0.09032 | 0.41629 |

The detuned runs retain high core concentration while leaving the saturated branch. Measuring localization alone would miss this loss of the period-three guarantee.

| Series terms | Estimated $V_*$ | Full residual norm $\|(L+V_r P_e-12I)a_r\|_2$ |
|---:|---:|---:|
| 4 | 7.4765625000 | 0.01907 |
| 10 | 7.4740317464 | 0.0001425 |
| 16 | 7.4740219726 | $1.48\times10^{-6}$ |
| 24 | 7.4740218986 | $4.02\times10^{-9}$ |
| 32 | 7.4740218984 | $1.20\times10^{-11}$ |

Here $P_e$ projects onto the center and $V_r$ uses the corresponding truncated profile. The residual includes the next exterior shell. The numerical convergence checks the spatial construction. The all-time theorem uses the exact parameter, independently of floating-point iteration.
