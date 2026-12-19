# Can averaged waves reveal a hidden cycle of five?

**Yes, when the launch contains unknown positive fluctuations with a genuine five-step period.** The real logarithmic wave makes these fluctuations detectable in the mean. If the preparation is exactly uniform, every twist and every period gives the same mean history. A repeated five-step seed on a ten-residue graph also duplicates the five-residue experiment exactly. The identifiable quantity is the period excited by the source.

## What is visible

Use the real wave from [round 38](../../round38/joint/report.md). The visible base is a known $10\times10\times9$ periodic grid with oriented coordinates $x,y,w$. Each site hides a residue $z\bmod p$. An X or W step preserves z. A Y step adds $g(x)$ to z, with inverse steps undoing that change. The arithmetic case has $g(x)=x$, so a rectangle in the interior advances the hidden residue by its area. The field obeys
$$
u_{t+1}=1.72u_t-u_{t-1}+0.04\sum_{\text{six neighbors}}u_t+0.004 u_t\log u_t^2 .
$$
The final term is zero at zero. The observer knows this law, the base graph and time steps. It can launch a pulse at the base origin and measure only the signed **mean** over hidden residues at each base site. No individual residue can be set or read. The previous field is zero. At tick zero the source may be exactly uniform, or its unknown hidden gains may vary around the commanded mean. Overall amplitude need not be supplied to the estimator.

A uniform field on each fiber stays uniform because every link merely permutes the hidden entries. This holds for any sequence of uniform inputs and also for nonlinear onsite forces. If the log term were absent, even nonuniform inputs would give closed mean dynamics independent of the permutations.

## Recover a fluctuation statistic from means

Let $m_t$ denote the measured residue mean. Neighbor averaging removes the link permutations exactly. Hence at a site with positive entries the observer can compute
$$
J=\frac{m_{t+1}-1.72m_t+m_{t-1}-0.04\sum_{j\sim i}m_t(j)}
{0.008m_t}-\log m_t
=\frac1p\sum_z\frac{u_z}{m_t}\log\frac{u_z}{m_t}.
$$
Convexity gives $J\ge0$ with equality precisely when all entries agree. Multiplying the entries by any positive constant leaves J unchanged. This construction relies on knowing the onsite law and coefficients. No direct second-moment sensor is used.

Let the initial vector be s. At $(k-1,1,0)$ on tick $k=1,\ldots,5$, a wave can arrive only along shortest paths. Each path takes one Y step, at x equal to one of $0,\ldots,k-1$. There is no wraparound shortcut. The previous value at that target is zero, so the local nonlinear term cannot affect the first arrival. Induction over the path length gives
$$
u_k(z)=0.04^k\sum_{j=0}^{k-1}s_{z+j}
$$
for the linear twist. The sign convention on z can be reversed without changing J. Two consecutive values of this sum differ by $0.04^k(s_{z+k}-s_z)$. Thus J vanishes exactly when k is a period of the hidden seed. The first such k is its least period. A continuous random draw has full period with probability one. The first five fronts can certify periods through five, or return no zero through five. Longer periods require other paths.

For k equal to one, the source gives the same J as the first front. For $k=2$, averaging adjacent entries strictly lowers J for any nonuniform seed on a single cycle. A flat graph leaves it unchanged. The parity twist $g(x)=x\bmod2$ gives the same two-path test as the arithmetic graph, but has no five-step cancellation for generic five-residue seeds. Other permutations can mimic these finite tests. The protocol tests the proposed model family and does not reconstruct arbitrary wiring.

## Simulations and ambiguity checks

Each launch draws independent factors uniformly in $[0.35,1.65]$, divides them by their sample mean and scales by an unknown log-uniform amplitude between 0.1 and 10. We evolve all six ticks on the full hidden graph and use the measured means. In 104 tests, eight launches per case, the inferred J differed from direct hidden-vector calculations by at most $3.56\times10^{-13}$. With threshold $10^{-8}$, all 72 linear-twist trials at periods 2 through 10 returned the correct first zero or no zero through five. At period five, all eight flat controls retained the initial J, all eight parity controls lacked a zero, and the reversed and doubled twists both gave period five in all 16 trials.

Exact ambiguities limit the interpretation.

- A uniform five-residue arithmetic graph and a uniform seven-residue flat graph agreed to within $1.12\times10^{-16}$ in every recorded mean.
- Repeating a five-vector twice in a ten-fiber graph gave identical data. Repetition commutes with shifts and the pointwise force for all future times.
- Reversing or doubling the twist at period five and applying the corresponding residue permutation to the unknown seed gave identical mean records. An exchangeable source distribution also makes the corresponding observation distributions identical. The sign and choice of generator remain hidden.
- A nonzero ten-vector with opposite entries five sites apart gave zero mean everywhere. Odd dynamics preserve the cancellation. Positivity of the first arrivals matters.

## How much can just two paths reveal?

For small centered fractional deviations $\delta_z$, $J=\overline{\delta^2}/2+O(\max|\delta|^3)$. The two-path front averages adjacent deviations. Conditional on the unordered amplitudes, exchangeability gives mean adjacent product $-\overline{\delta^2}/(p-1)$. Therefore
$$
\mathbb E[J_2/J_1]\simeq\frac{p-2}{2(p-1)}.
$$
The unknown scale and leading variance cancel. The expectation is approximate and depends on exchangeability. With 10,000 independent five-residue draws, the ratio averaged 0.3760 for 3% gain spread and 0.3689 for 65% spread, against the weak-fluctuation prediction 0.375. Standard deviations were about 0.17. Selecting the nearest theoretical mean among periods 2 through 10 gave only 227 of 1,000 correct batches of ten at 3% spread. With 500 launches per batch, 19 of 20 batches passed at each spread. This simulation uses the analytically reduced front statistic after checking its equivalence to the six-tick mean measurements.

## Precision matters

The fifth front has mean $5(0.04)^5=5.12\times10^{-7}$ times the launch mean. Extracting J also subtracts terms and divides by 0.008. Independent Gaussian errors were applied once per measured site and tick, reusing that value wherever needed. The previous target value was fixed at its known zero. For each of periods 4, 5 and 6, use twelve fixed random seeds with 100 independent noise draws per seed. Classify as 4, 5 or no zero through five, counting any other report as wrong. Use threshold 0.001 for these tests.

At relative standard deviation $10^{-6}$ of each reading, 1,944 of 3,600 individual measurements passed. Averaging J across the twelve launches before deciding raised this to 299 of 300 batches. At relative noise $10^{-5}$ only 117 of 300 batches passed. With a constant noise floor equal to $10^{-12}$ of each launch mean, all 300 batches passed. At $10^{-11}$, 236 passed. The repeats measure sensor noise on these seed sets. They do not sample 300 independent seed ensembles.

Run `python3 run.py` with the Python standard library. A fresh-directory run reproduced `results.json` byte for byte.
