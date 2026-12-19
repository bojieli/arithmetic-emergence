# R822 · Finite relaxation can reduce splitting at a switching cost

**At 64 relaxation ticks per proposal, the local flux decision lowered W carrier splitting in 28 of 32 pairs.** Median splitting was 1.169% versus 1.621% after neutral edits. With the same 80,000-tick budget, spending most of the ticks after accepted switches improved that result to .852% in a follow-up. All 32 pairs then improved relative to the neutral control.

**Every accepted switch in those two runs raised the instantaneous strain energy.** A strict rule requiring the switch itself to lower energy accepted zero edits at either tested cadence. The experiment shows how a driven material could gain some of the [R819](../../round819/relax/report.md) benefit with finite propagation. It does not explain where the drive or the switching rule comes from.

## Local field and decisions

Use the first 32 R819 closed 125-step paths, same seeds and primitive six-step proposals with endpoints fixed. One sweep is 125 proposals, including redraws of the current word. Start every label g and bond j at unit strain S. At fixed offset path use the [R718](../../round718/mixing/report.md) assignment bⱼg=b(pⱼg) with local flux F=bS. Each synchronous tick updates every strain using adjacent fluxes

    Sⱼ ← Sⱼ + .22 (Fⱼ₋₁ − 2Fⱼ + Fⱼ₊₁).

This is overdamped nearest-neighbor relaxation. It conserves mean strain on each periodic wire, propagates information at most one site per tick and keeps positive flux positive since 2×.22×max(b)<1. Define E=mean bS² in twice-energy units. Its change per tick equals −.44 mean (ΔF)² + mean b(ΔS_tick)² ≤ 0 since mean (ΔS_tick)² ≤ 4×.22² mean (ΔF)². At equilibrium the constant flux on each wire is L/U for U=Σⱼ1/bⱼ. E then equals K=mean_g L/U. The h→0 reduction omits the graph mass contribution to this strain equation. No original-model time or clock frequency calibrates the ticks.

A candidate changes summed compliance by d_g on the edited segment. Let y_g be the mean measured flux over its six old bonds. Assuming known unit mean strain and L, accept if

    mean_g [−y_g² d_g / (1+y_g d_g/L)] / L < −10⁻¹³.

This equals the true ΔK only with the equilibrium flux. On acceptance keep each S fixed, update b and F, and resume the same field. The fully relaxed K change, assessed separately, labels false decisions. Only the exact control uses it to decide. The [code](dynamics.cpp) monitors instantaneous switching work mean (b_new−b_old)S² and dissipated energy E_initial + work − E_final. No reset or external supply of equilibrium profiles occurs.

## Ten sweeps under the local rule

The [primary test](protocol.md) uses 0–64 ticks and 32 seeds. The [follow-ups](extension.md) include 256 and 1024 ticks with the first eight seeds. K excess means K/c*²−1 where c*=.71276819. W RMS measures the weighted spread of the branch speeds around their coherent projection relative to the neutral speed, as in R815 and R819. Both transport metrics concern the frozen final material in the h→0 limit after relaxation. They do not measure a propagating clock in the changing field.

| Ticks before each attempt | Seeds | K excess | W RMS | W RMS <1% | W better than neutral | Accepted edits raising K | Net switch work |
|---|---:|---:|---:|---:|---:|---:|---:|
| 0 | 32 | .978% | 1.595% | 2 | 17 | 49.88% | 0 |
| 1 | 32 | .936% | 1.496% | 1 | 19 | 49.65% | 28.48 |
| 4 | 32 | .897% | 1.465% | 0 | 25 | 49.59% | 31.34 |
| 16 | 32 | .683% | 1.297% | 3 | 26 | 49.18% | 28.86 |
| 64 | 32 | .507% | 1.169% | 7 | 28 | 48.53% | 22.66 |
| 256 | 8 | .216% | .754% | 8 | 8 | 40.75% | 8.10 |
| 1024 | 8 | .0956% | .470% | 8 | 8 | 16.45% | 2.47 |
| Neutral redraw, 16 ticks | 32 | 1.035% | 1.621% | 1 | — | 49.97% | 36.19 |
| Exact ΔK, 16 ticks | 32 | .0965% | .510% | 32 | 32 | 0% | 1.79 |
| Passive switch, 16 ticks | 32 | 1.069% | 1.616% | 2 | 17 | — | 0 |

Figures are medians except counts and the pooled fraction of accepted edits raising K. The comparison uses matched neutral redraws. On just the first eight seeds the neutral and exact W medians are 1.634% and .554%. The 1024-tick sensor can end at a different local minimum from the exact control. Its close aggregate performance leaves 112 actual increases among 681 accepted edits. It misses 4.37% of true opportunities, versus 13.88% at 64 ticks. Across the same cadences, median relative flux RMS over candidate segments falls from 9.17% at 64 to .851% at 1024. Median unrelaxed E−K drops from .0246 to 4.32×10⁻¹⁰. At 64 ticks all 32 pairs improve K, but none brings every graph mass branch within 1% of neutral. At 1024 ticks 3/8 do, against 13/32 under exact decisions. The median worst individual label departure at 64 ticks is 10.1%.

The instantaneous cost is substantial compared with initial E=.9495. All 23,397 accepted 64-tick switches consumed work. Even the exact control with 16 ticks required positive work on all 2,043 accepted switches. For the passive control requiring ΔE<−10⁻¹³ at unchanged strain, neither 4 nor 16 ticks produced a single switch over 40,000 proposals each. This result is specific to discrete relabeling at frozen strain, without simultaneous changes of the field or thermal activation.

## Sensitivity and a fixed tick budget

A one-bond reading at 16 ticks produced median W RMS 1.287% versus 1.297% for the six-bond sensor. Sampling just beyond the two ends gave 1.077% at 64 ticks. The tendency to keep switching therefore persists across these local readouts. A larger estimated cost for finite edits can temper it. In an exploratory 16-seed experiment at 64 ticks, replacing the estimated numerator and denominator combination by −y²d + 2y³d²/L reduced median W RMS to .801% and work to 2.80. It missed 70.4% of favorable global changes. Doubling this penalty again yielded 1.221% RMS and 96.8% missed. These are choices made after initial results.

In another follow-up, keep the 80,000 ticks of the 64-tick experiment but wait 1024 ticks before the first proposal and after each acceptance, with one tick after rejection. The field still evolves by the same nearest-neighbor equation. The rule uses a common scheduler. The median number of proposals fell to 235 (175–348), with a median 77 accepted. Median work was 2.36 and W RMS .852%, with 29/32 below 1%. The K excess was .257%, and 810 of 2,468 accepted switches raised K. A 512-tick wait yielded .917% RMS, 22/32 below 1% and work 4.78. Neither variant met the all-branch 1% test on any seed. The original neutral chain after 1250 proposals is the comparator, with its uniform closed-path distribution preserved by symmetry. The diffusion budgets agree. The differing proposal counts ignore the time taken to evaluate a proposal.

## Audit and replay

Summary (`summary.txt`) · Measurements (`data.txt`) · Energy checks (`audit.txt`) · Scheduler counts and paths (`cooldown.txt`). In the summaries sensor 0 uses six fluxes, 1 a single central bond, 2 instantaneous energy, 3 neutral accept-all, 4 exact relaxed energy and 5 flanking fluxes. Sensors 6–9 use the two penalty factors, the bound from R819 and a fixed margin respectively. Sensor 10 reports the 80,000-tick endpoint in the sweep-10 slot. The `ticks` column for sensor 10 means the wait after a switch. The zero-tick neutral and exact controls reproduce their paths with a frozen field and have no physical switching-work interpretation for relaxed fields.

Run `sh replay.sh` with clang++, NumPy and SciPy. The source reuses R819's proposal tables and initial data. The raw path checks verify both exact and neutral controls against R819 at one and ten sweeps. [Validation](validate.py) found maximum mean strain error 4.57×10⁻¹³ or less over 1,504 records. A separate constant-material replay checked the energy identity over 2048 ticks to 3×10⁻¹⁶. The dissipated-energy totals for switching runs are obtained by balance. Modeling a passive offset dynamics would require a separate mechanism for financing the observed local switching cost.
