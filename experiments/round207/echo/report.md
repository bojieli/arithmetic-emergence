# Identifying a hidden wrap from a return to the source

**One scalar was changed at one position. Reading the same scalar over the next 140 ticks identified the axial period and the wrap in all 62 tested graphs for a sufficiently weak impulse.** This was a follow-up result with normalized strength .01. The first one-scalar design used .47 and recovered both parameters in 48 of 62 cases at tick 70 and 58 at tick 140. Those four late errors concerned length. All 62 wrap choices were correct by tick 140.

The experiment distinguishes members of a specified finite family from a controlled local response. It requires knowledge of the equations, sampling interval, launch time and candidate family. It measures neither an abstract continuum topology nor an absolute length without a lattice standard.

## What differs between the graphs

In both members of each pair the x,y,z periods are 20,10,5. Here z indexes the internal counter. A unit y step also advances z by x. The axial period W is even. Graph I identifies the two ends of the axial coordinate directly. Graph II adds 10 to x when passing across that identification. The translation by 10 commutes with every step, since 10 is zero modulo the counter period. Each graph admits the R205 alternating background. A walk with no axial winding behaves identically on both. At length W in unit steps, the two straight axial walks close at their starting state in I and terminate ten x steps away in II. This separates the rooted return counts at every starting point.

R205 also establishes an exact obstruction. A state repeated under x→x+10 evolves identically on both graphs because every operation descends to the same quotient. Here all writes are localized halfway around the chosen coordinate interval. There is no measurement along the route and no graph-dependent operation by the sender or receiver. Changing the coordinate origin along W only relabels the experiment.

## How early can the field carry a distinction?

The full nonlinear field update comes from R205/even/cover.cpp, with dynamic array sizes and local initialization and measurement. It retains all five counter states, positive one- and four-step bonds, the linear unit and fifth links, saturation and the sixth-power local potential. Set $\epsilon=1/8$, $\Delta=.025$, $k=K\epsilon^2$, $J=1+K-k$, $C=12(1+K)$ and $P=I-L/C$, with L the weighted graph Laplacian. The first experiment writes equal displacement h to all five counter values at one spatial position and zero momentum. This neutral subspace stays independent of z. With $v=Pu$, $S=g_n v$ and $b(S)=S/\sqrt{1+S^2}$ its exact force inside the kick is

$$
-Lu+P\left[\gamma\sum_{j\sim i}w_{ij}
\left((b_i+b_j)(v_i-v_j)+\tfrac12 g_n b'_i(v_i-v_j)^2\right)
-\epsilon^4 S_i^5/g_n\right].
$$

The bond weights are $.8k$ and $.2k$ at distances one and four. The kick multiplies this by $\Delta g_n^2/\epsilon^2$ with a half factor on the initial step. The position increment uses $\Delta p/(g_ng_{n+1})$. The reported field is normalized u, whose physical deviation is $\epsilon g_n u$.

Let $E=\{0,\pm1,\pm5\}$ and $F=\{0,\pm1,\pm4\}$. One step of the free equation can reach axial offsets E. The sixth-power term can reach the sum set E+E, and the bond term can reach E+F+E. The outer and inner filters both matter. Lift the two launches to the common cover of axial period 2W. Their initial difference lies at axial coordinate W relative to the detector. The dynamics agree inside any backward dependency region that misses that difference. Consequently the earliest permitted tick is the first n for which the n-fold sum of the appropriate offset set contains W modulo 2W. This is also valid outside the neutral subspace because counter averaging has zero axial reach. It is a necessary condition. It does not guarantee a nonzero reading. For example, at W=12 a radius-only estimate of 14 would allow a first-step effect, but 12 is absent from E+F+E.

The free equation gives a different prediction. Let $n=\min_b\{|b|+|W-5b|\}$, where b ranges over integer numbers of signed fifth steps. For these periods the shortest odd winding has displacement ±W. At that tick a shortest walk uses only axial steps, with no time for a transverse correction. The first linear difference between I and II per unit launch is

$$
\frac{.04^n}{g_n}\sum_{\text{minimizing } b}
{n\choose |b|}J^{|b|} k^{|W-5b|}.
$$

The two orientations cancel the factor one half from the first kick. Independent linear evolution on the double cover matched the predicted first tick and coefficient for all twelve initial periods to relative error below $10^{-12}$.

## Formal influence versus measurable return

The W=10 uncoupled neutral case already has a nonlinear first-step difference. Writing $\lambda=J/C$ and $r=g_1$, its value is $-.02\epsilon^4\,62\lambda^6 h^5/r$. At W=14 the only maximal path crosses two fifth filters and a length-four bond. The two filtered endpoint values are equal in I and one vanishes in II. The exact first-step difference is

$$
-\frac{.04\gamma}{r}\lambda(.2k)(\lambda h)^2
\left[(1+\lambda^2 h^2)^{-1/2}+\tfrac12(1+\lambda^2 h^2)^{-3/2}\right].
$$

The initial prediction omitted the nonzero endpoint in the saturation derivative. The error was .34% at h=1 and is preserved in [correction.md](correction.md).

Independent decimal arithmetic on the exact scalar reduction at two precisions resolved earlier effects than ordinary double precision. With $\gamma=.032$ and h=1, W=28,42,56 first differ at ticks 2,3,4 by approximately $1.127\times10^{-19}$, $9.524\times10^{-39}$ and $9.834\times10^{-58}$. In the full double-precision trajectories the first nonidentical numbers appear at ticks 5,11,13. The first absolute differences above $10^{-12}$ occur at ticks 11,16,18. These paired differences diagnose sensitivity. A physical receiver would have only one history.

Stronger signals need not arrive in order of period. At W=28 the first difference larger than $10^{-8}$ came at tick 20 for h=1, tick 30 for .1 and tick 39 for .01. At W=30 the corresponding times were 6,7,9. A winding of 30 consists of six high-weight fifth steps. Covering 28 requires weaker unit steps in the shortest linear response. A threshold time by itself can therefore be a poor estimator of period.

## How a receiver selects a candidate from one history

For each possible graph compute the linear response to a unit impulse on the common cover of period 2W, adding the copy at transverse displacement 0 or 10. A symmetric linear propagation matrix allows equivalently reading both image amplitudes from one impulse. Only these calculated templates enter the decision. Divide the measured postlaunch history by its own initial value and minimize the largest absolute discrepancy with a candidate over all observed ticks. Ties and zero initial values give no answer. The model has no fitted labels, but the candidate list is supplied.

- Over twelve periods from 10 to 60, three positive strengths and both $\gamma=0,.032$, the neutral experiment selected the correct period and wrap in 94 of 144 cases at tick 20 and 144 of 144 by tick 70. The latter minimum decision margin was $4.05\times10^{-6}$ in normalized postlaunch readings. All tested translated and negative single-source cases also passed at tick 70.
- A stricter challenge changed only z=0 and read only that same real scalar. It tested every even period 10 through 70 on both graphs. At h=.47 the tick-140 classifier confused 56 with 54 and 66 with 64 on both wraps. Those paired lengths are one unit to either side of a multiple of five and share the same shortest linear coefficient. Simply reversing the impulse sign gave the same counts.
- Reducing h to .01 gave 54 of 62 joint answers by tick 70 and 62 by tick 140. The minimum normalized half-gap between the two best residuals at tick 140 was $3.335\times10^{-6}$. With exact initial normalization, additional errors below $3.33\times10^{-8}$ per postlaunch scalar cannot reverse the nearest-template choices in those tested records, by the triangle inequality. This sufficient margin concerns those trajectories and the specified candidate set.
- Combining launches of opposite signs at .47 by centered differencing cancels the leading even nonlinear distortion. This required two distinct experiments. It gave all 62 joint answers by tick 70, with a much smaller normalized half-gap of $8.43\times10^{-10}$ at that time.
- The deliberate x→x+10 replicated source erased the difference exactly on every tested graph pair. Applying the single-source classifier to these data can still return an answer. It has no way to identify both members of an identical pair. This control illustrates why the assumed source matters.

## Replay

Use `sh replay.sh` for scoring, the decimal reduction and independent linear calculations. Use `sh replay.sh --fresh` to regenerate the full nonlinear trajectories serially too. This uses Python’s standard library and C++17. The source copy is local. The predeclared sequence is protocol.md, identification.md, one.md and polarity.md. The archived binary64 histories are in data.jsonl, one.jsonl and polarity.jsonl. Each row gives the test settings, the two scalar traces and the peak physical deviation. Thresholds for all initial strengths are in summary.json, ordered as W, γ, h, earliest permitted tick, free first tick, free coefficient, first unequal double, first crossing of $10^{-12}$ and $10^{-8}$, paired differences at the bound and free tick, and maximum paired difference. Precision checks and all candidate choices are recorded separately in precision.txt, identification.json and comparison.json. Byte hashes depend on the original numerical environment.

