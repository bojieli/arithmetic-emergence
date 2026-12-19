# A long transient explains why the unprepared fourth-order signal was small

**At exact four-wave resonance, preparing the second harmonic changes the transient but leaves the asymptotic rate of the fourth-order energy coefficient unchanged.** For this model the initially suppressed response follows a simple curve to a certified absolute accuracy better than .00003853 in units of the prepared response. This is a result about a Taylor coefficient. It places no uniform bound on higher-order terms over long times at finite amplitude.

![Calculated fourth-order signal approaching its limiting rate](asymptotic.png)

## Mechanism

The [prepared calculation](../../round267/quartic/report.md) supplies a second harmonic of the soft wave that solves a forced recurrence. An unprepared launch has zero second-order field initially. Its difference from the prepared solution therefore evolves as a free wave at that order. The frequency mismatch between the second harmonic and twice the soft frequency is tiny. This free transient initially cancels most of the prepared fourth-order signal.

Let P be the elapsed number of four-step periods. Let $\delta=\theta(2q)-2\theta(q)$ be the phase mismatch per period. In the measured phase convention, the ratio of unprepared to prepared fourth-order contributions at exact resonance satisfies

$$
\text{ratio}=1-\frac{\sin(P\delta)}{P\delta}+e_P,
\qquad |e_P|<0.00003853.
$$

The [proof](theorem.md) sums twelve free transients from six input pairs and two temporal branches. One slow pair of frequencies dominates. Directed interval checks cover both interaction stencils, both drive coefficients and every integer refinement from 32 through 62 in the specified three-dimensional diagonal resonance. There is no fit to a time history. At n=63 the other known geometry has an intermediate zero mode, so this argument does not apply there.

## Why time matters

In the certified range the absolute beat frequency is about $0.06266/n^3$. At refinement 32, after 131,072 periods, the envelope gives only .01044 of the prepared rate. It first reaches one near period 1,642,856. At refinement 62 that first crossing moves to about 11.95 million periods. The oscillation can overshoot one before settling. A short observation can therefore give a misleading picture even of the leading coefficient.

For comparison with finite-box experiments we evaluated the complete expression at the actual detuned momenta rather than imposing exact matching. Across all 40 settings of the [independent recurrence calculation](../../round272/bare/protocol.md), the largest absolute difference through 131,072 periods was below $1.89\times10^{-6}$ of the corresponding predicted peak. The two calculations use different representations of the same amplitude expansion. Neither this agreement nor the coefficient bound proves that a finite nonlinear wave maintains coherent growth. A separate long direct test is needed for that question.

[Interval proof](theorem.md) · Certificate (`verified.json`) · Numerical comparisons (`results.json`) · [Replay](replay.md) · Vector figure (`asymptotic.svg`)
