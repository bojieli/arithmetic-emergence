# Can a thermally driven cycle execute an autonomous successor?

A steady drive can make an event highly directional without supplying precise timing, a strictly monotone path, or a readable endpoint. These properties can be separated exactly in a solvable stochastic model. All data below are simulations.

## Model and observables

Let the lifted coordinate $X_t$ start at zero on the integer line, with constant rates $k_+$ and $k_-$ for nearest-neighbor jumps. A period consists of $m$ links. Set $r=k_++k_-$, $p=k_+/r$, $v=k_+-k_-$ and the dimensionless affinity $B=m\log(k_+/k_-)$. All rates are positive. The projected phase is $X_t$ modulo $m$. For one or two phase bins the forward and backward channels must be individually labeled to define a current. The simulator tracks them even when the projected state cannot.

There is no time-dependent drive. Under local detailed balance with identical internal energies and a steady thermodynamic bias, a forward step transfers entropy $k_B B/m$ to the environment and a backward step transfers its negative. This is the **bath** contribution for this model. It omits preparation, memory, measurement and reset. See [Seifert on stochastic thermodynamics](https://arxiv.org/abs/1205.4176). The first-passage comparison is motivated by [Gingrich and Horowitz](https://arxiv.org/abs/1706.09027). The formulas below follow directly from this walk.

Separate four questions.

1. At the first exit $\tau=\inf\{t:|X_t|=m\}$, is the exit forward?
2. Are all first $m$ jumps forward?
3. At an externally nominated time $t=1$, does $X_1=m$ exactly?
4. Can an observer with only the final wrapped phase distinguish forward from backward?

Only the dynamics are autonomous. The first-exit rule requires access to a lift or a path monitor. A prescribed observation time uses an external clock. An always-forward guess can score highly even when the phase conveys zero information.

## Exact laws

Reflect each path first reaching $+m$ at a given time into one first reaching $-m$ at that time. The holding-time densities cancel and the likelihood ratio is $(k_+/k_-)^m=e^B$. Thus the exit sign is independent of the exit time, even at finite thresholds. The probability of a negative exit is

$$
e=\frac{1}{1+e^B},\qquad
\mathbb E[\Delta S_{\mathrm{bath}}(\tau)]/k_B=B(1-2e)
=(1-2e)\log\frac{1-e}{e}.
$$

This gives a model-specific dissipation cost for a desired **direction** error. It is not a universal energetic price of counting. Both exits have the same wrapped phase zero. Neither that phase nor the stopping time contains information about which exit occurred. It is impossible to recover a particular realization from those two observations better than the prior guess. If the applied bias is secretly reversed at random with equal probabilities, the best possible accuracy using them falls to one half because reflection exchanges the two experiments.

For $v>0$, stopping the compensated walk gives $\mathbb E\tau=m\tanh(B/2)/v$. The stopped exit problem has finite mean because a run of $2m$ consecutive positive steps guarantees absorption from any interior point. At zero bias the martingale $X_t^2-rt$ gives $\mathbb E\tau=m^2/r$.

For a different stop, $T_m=\inf\{t:X_t=m\}$ with $v>0$, the waiting time is a sum of $m$ independent one-level passages by translation invariance and the strong Markov property. First-step conditioning gives the transform $f(s)=\mathbb E[e^{-sT_1}]$ via $(r+s)f=k_++k_-f^2$. Choose the smaller root, which equals one at zero. Differentiation gives

$$
\mathbb E T_m=m/v,\qquad
\operatorname{Var} T_m=mr/v^3,\qquad
\operatorname{CV}^2(T_m)=\frac{1}{m\tanh(B/2m)}\ge\frac{2}{B}.
$$

The inequality uses $\tanh x\le x$. The one-sided passage eventually succeeds with certainty at positive drift, but choosing to wait for success hides earlier reversals. The simulated stopping times below are **two-sided**. The one-sided precision formula is analytical.

For $B>0$ choose $r=m/\tanh(B/2m)$, so the mean signed speed is one period per unit time. At time one, independent Poisson counts yield $\mathbb E(X_1/m)=1$ and $\operatorname{Var}(X_1/m)=r/m^2$, equal here to the one-sided squared coefficient of variation. The exact endpoint probability is

$$
\Pr(X_1=m)=e^{-r}\sum_{j\ge0}\frac{k_+^{m+j}k_-^j}{(m+j)!j!}.
$$

At fixed positive B, variance in periods decreases toward $2/B$ as $m$ grows, while exact occupation of one bin goes to zero. For example, Fourier inversion bounds every point probability by the integral average of $e^{-r(1-\cos t)}$ over $[-\pi,\pi]$, which is $O(r^{-1/2})=O(1/m)$ by $1-\cos t\ge2t^2/\pi^2$. **The exact-bin tolerance shrinks as m grows.** This is not a loss of precision at fixed physical resolution. Meanwhile the probability of a completely forward period is $p^m$, tending to zero even with constant exit error. Increasing m also increases the activity r quadratically, so this comparison does not hold microscopic rates fixed.

## Numerical checks

Run `python3 walk.py` with Python 3.10 or newer. Independent exponential holding times and Bernoulli directions generate continuous-time trajectories. An additional independent Bernoulli block tests no backward jump. Each row has 20,000 trajectories, with seeds and Wilson intervals in `walk.json`. The fixed-time Poisson sum truncates above $3r+99$ backward jumps. Omitted mass is bounded by that Poisson tail. Simulated frequencies and means are checked to six standard errors plus a one-count allowance for frequencies. These are implementation diagnostics, not confirmatory significance tests.

|B|m|Observed negative exits|Predicted error|Forward-only count|Exact bin at t=1|Predicted exact-bin probability|
|---:|---:|---:|---:|---:|---:|---:|
|0|4|9993|50%|1253|869|4.30%|
|2|4|2431|11.92%|3020|1956|9.94%|
|6|1|52|0.247%|19944|7371|36.74%|
|6|4|39|0.247%|8923|3197|15.98%|
|6|16|58|0.247%|3|876|4.30%|
|6|32|55|0.247%|0|410|2.16%|
|12|4|0|0.000614%|16449|3803|18.75%|

For B=6 the approximate 95% Wilson intervals for error are 0.198–0.341% at m=1 and 0.211–0.358% at m=32. The corresponding observed fixed-time variances in periods were 0.991 and 0.334. Zero observed errors at B=12 still allows about 0.019% by the Wilson upper limit. The unbiased control matches the activity of B=6, m=4 and has zero drift. No finite positive B eliminates all backward transitions.

## What would falsify this model?

Record a lifted position and a wrapped phase independently. Estimate both rates from separate calibration trajectories. Freeze the threshold and rates before testing. Randomize the sign of the bias, keep trial duration and wrapped phase available to a blinded decoder, and reserve the lifted exit sign for scoring. With equal prior probabilities and matched opposite rates, classification above chance in independent trials would contradict the model or indicate a side channel. Within one bias, a reproducible dependence of exit direction on the exit-time bin contradicts the constant-rate reflection argument. State-dependent barriers, overshoots, hidden internal phases and nonequivalent detection latencies are concrete alternatives. A biased cyclic current can support a stochastic direction of counting, but cannot by itself supply an unbounded register or guarantee exact successor steps at designated times.
