# A phase prediction transfers to finer grids, with one numerical failure

**The moving mean predicts the large phase changes on both new grids. The original reference calculation failed for the weakest short-wave shifts at n=60.** An independently predicted numerical offset explains most of this failure. The original scores remain part of the result.

![Primary score and two secondary precision checks for the weakest short wave](precision.png)

## What changed from the first experiment?

The [earlier direct test](../../round296/phase/report.md) examined the three incoming waves on a ring at resolution 32. Here n=48 uses 20,795 sites and 5,465,268 periods. At n=60 the ring has 22,750 sites and the endpoint is 10,681,961 periods. The long-wave physical wave number differs from 1 by less than 0.5% on each ring. Each ring was chosen from free dispersion alone. We used one original law, one zero-coupling control and two interventions on mean acceleration, each with ten amplitudes and two initial phase reversals.

We recomputed the leading mean displacement and its predicted effect on each phase without fitting new constants. At standard amplitude the original-law summed excess phases were −0.70215 and −2.6675 radians. The corresponding predictions were −0.70216 and −2.66751. These sums count the long wave twice and each short wave once. The [methods](methods.md) define the angular comparison modulo a full turn.

## Primary score

The original 2% comparison criterion passed for 240 of 240 trajectory-observable combinations at n=48 and 232 of 240 at n=60. Each grid supplies 48 trajectories with five observables apiece. These are deterministic comparisons. The summed phase is calculated from the three mode phases, and the controls share input data.

All eight failures concerned the same second short-wave phase, at amplitude multipliers 0.25 and 0.50 for each of the four laws. The worst error reached 11.27% of the relevant endpoint scale. The 0.25× scale was below the independent sensitivity threshold in each of the four comparisons. The 0.50× comparisons were resolved. Neither secondary calculation replaces these outcomes.

Across all amplitudes and interventions, the maximum summed phase error was 0.0133% at n=48 and 0.217% at n=60, scaled by the smaller of one radian and the absolute original prediction at the endpoint. Maximum displacement errors were 0.00216% and 0.00598%. The largest relative change in projected input amplitude was 0.0105% or less.
## Separating the numerical offset

The smaller of the two short-wave phase forecasts at n=60 is about 1.11 microradians for the weakest launch. A tiny error in the free phase advance per period accumulates over more than ten million periods. We tested this explanation two ways.

First, we divided the projected complex ratio for a coupled wave by its zero-coupling counterpart with matching inputs. The [secondary diagnostic](paired.md) was frozen after seeing n48 original-law measurements and before n60 measurements were complete. For this short wave on the original law, the worst error fell from 11.18% to 0.0908%.

Second, we computed the four-tick eigenphases using 65-digit decimal arithmetic with the same binary64 coefficient values as the solver. This [offset calculation](precision.md) followed the n60 original-law measurements and preceded the n60 free-control endpoint. It predicted a free-reference offset of −0.12448 microradian. At standard amplitude the subsequent free-control measurement gave −0.12458 microradian. The largest discrepancy across every free-control input and readout for this wave was $1.32\times10^{-10}$ radian. Correcting only the analytic reference reduced the worst original-law error on this wave to 0.0815%.

The primary protocol required the predicted comparison scale to exceed twenty times the largest control residual. The weakest n60 second-short-wave case failed this resolution check. The next amplitude was resolved and also failed the original error criterion. The reference corrections are useful evidence about the failure's cause. They leave the original decision rule intact.

## Scope

The result concerns three selected Fourier components in a single invariant sector. The grid, elapsed time, ring length and detuning all change together. These measurements do not establish independent convergence in each quantity, validity at infinite time, an exact interacting energy or universal clock behavior.

[Protocol](protocol.md) · [Replay](replay.md) · Vector figure (`precision.svg`)
