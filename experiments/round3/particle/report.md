# A single-site launch traps a persistent oscillation

At the exact tuned coefficient, any time-symmetric launch with amplitude $1.07\le D\le1.20$ at one site of the infinite integer Heisenberg group retains **over 52% of its instantaneous squared displacement at that site at every tick**. No spatial tail is needed at launch. The solution contains a period-three localized component plus a bounded remainder. The full trajectory need not become periodic or converge. The parameter still comes from the engineered resonance in round 2.

## Dynamics

Use the four right steps from $(x,y,z)$ to $(x\pm1,y,z)$ and $(x,y\pm1,z\pm x)$, with matched signs for the latter. Write $A$ for adjacency and $L=4I-A$. At every site use
$$
K(u)=Lu+V S(|u|)u,\qquad u_{t+1}+u_{t-1}=2u_t-K(u_t)/4,
$$
where $s=\min(1,\max(0,(r-0.32)/0.10))$ and $S(r)=s^2(3-2s)$. Set $u_0=D\delta_e$ and $u_1=u_0-K(u_0)/8$. The second frame follows from the same rule and time symmetry. Translation invariance allows arbitrary choice of $e$.

## Proof on the infinite group

Delete the center row and column of $A$ to obtain $B$ and let $b$ indicate the four neighbors. Define $a_e=1$, $a_{\mathrm{out}}=-(8I+B)^{-1}b$ and $V_*=8+\langle b,a_{\mathrm{out}}\rangle$. The comparison operator $M=L+V_*|\delta_e\rangle\langle\delta_e|$ satisfies $Ma=12a$ by direct substitution. The inverse series converges since $\|B\|\le4$, and gives $7\le V_*<8$ by the norm bound and positivity of the inverse. Thus $0\le M<16I$.

**Projection estimate.** The first ten terms of the exterior inverse series have squared norm exactly $84135627664027128/1152921504606846976$ by the integer recurrence in run.py. The remainder has norm at most $(\|b\|/8)2^{-10}/(1-1/2)=1/2048$. Hence $\|a_{\mathrm{out}}\|<0.271$. If $P$ projects orthogonally onto $a$ and $Q=I-P$, then
$$
p=\|P\delta_e\|^2=1/\|a\|^2>0.931,\qquad q=1-p<0.069 .
$$

**Linear candidate.** Write $C_t=\cos(t\arccos(I-M/8))$. Its operator norm is at most one. The proposed trajectory divided by $D$ is
$$
C_t\delta_e=p\cos(2\pi t/3)a+w_t,\qquad w_t=C_tQ\delta_e.
$$
Here $\|w_t\|\le\sqrt q$ and $w_t\perp a$. In particular $|w_t(e)|\le\|Q\delta_e\|\sqrt q=q$. The center magnitude after multiplying by $D$ is at least $D(p/2-q)>1.07(0.3965)>0.42$.

**Exterior control.** The step graph admits a quarter-turn $(x,y,z)\mapsto(-y,x,z-xy)$ and reflection $(x,y,z)\mapsto(x,-y,-z)$ fixing $e$. Both symmetries preserve $a$ and $w_t$. At any site with $(x,y)\ne(0,0)$ the rotation orbit has size four. The two terms of the candidate there sum in magnitude to at most
$$
D\left(\sqrt{pq}/2+\sqrt q/2\right)<1.20\sqrt{0.069}<0.32,
$$
since the squared exterior norm of $pa$ equals $pq$. At a nonidentity central site the reflection orbit has size two, so the remainder is bounded by $\sqrt{q/2}$ before scaling. Such sites are at least four steps from $e$. The inverse series there starts at power three of $B$, so $|a(x)|\le (1/8)\sum_{j\ge3}2^{-j}=1/32$. The total amplitude is bounded by $1.20(1/32+\sqrt{0.069/2})<0.32$. Thus only the center saturates, every other site stays in the zero branch, and the comparison trajectory solves the actual nonlinear update at all times.

**Concentration bound.** With $c=|\cos(2\pi t/3)|\in\{1/2,1\}$, orthogonality gives
$$
\frac{|u_t(e)|^2}{\|u_t\|^2}\ge
\frac{(pc-q)^2}{pc^2+q}>0.52.
$$
For either value of $c$ the numerator increases and the denominator is nonincreasing as $p$ increases with $q=1-p$. Substitution of $p=0.931$ gives the worst lower bound 0.52100. The same lower bound applies after pooling consecutive frames.

## Long-window tests and failure region

Run **python3 run.py** with standard Python 3 and a C++17 compiler. It computes the integer certificate, compiles wave.cpp in a temporary directory and writes results.json. The dynamics are evaluated independently on finite quotients modulo $n$ in all three coordinates. The sweep uses eight amplitudes for the rounded coefficient 7.474021898415632 and a matched free launch at 1.14. We compare center values at tick four across sizes and record four windows ending at ticks 4, 64, 512 and 2048. The core is the radius-one fraction of $u_t^2+u_{t-1}^2$. The template error is the root mean square of $u_t(e)/D-0.932\cos(2\pi t/3)$ using the rounded projection estimate from the ten-term sum.

| $n$ | Free core | Tuned core | Tuned template error |
|---:|---:|---:|---:|
| 11 | 3.431% | 92.041% | 0.00955 |
| 19 | 1.160% | 91.867% | 0.00598 |
| 31 | 0.557% | 91.799% | 0.00383 |

Entries refer to $D=1.14$ and ticks 513–2048. These finite quotients can recur and wrap around. They check size sensitivity separately from the exact infinite-group proof.

At $n=31$ the final-window core was 0.557% at $D=0.25$, 0.031% at 0.80, 91.796% at 0.95, and 91.799% at 1.00, 1.07, 1.14, 1.20 and 1.30. The 0.25 case stays exactly linear by the free cosine norm bound. The 0.80 run produced exterior peaks above 21 on all three sizes. This is a warning about large amplification outside the proven regime. Reversibility alone gives no global amplitude bound. The sweep cannot establish a unique threshold or global stability. The single-site theorem concerns the stated interval, exact coefficient and time-symmetric data. Transport, attraction, and parameter robustness remain unproved.
