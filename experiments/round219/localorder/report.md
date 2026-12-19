# Can one scalar return reveal the order of a hidden commutator?

**Yes for the specified family and weak point impulse.** All twelve possible orders on the same 60³ array give distinct scalar histories by tick eight. The smallest difference at that time is only 2.21×10⁻¹⁸ of the launch amplitude. With a normalized error bound of 10⁻⁷ per sample, an observer using the specified templates needs a longer trace. All twelve orders separate by tick 240. Equal orders in counters of different sizes remain exactly indistinguishable in linear response.

## What one observer can measure

X advances x by one, and Y advances y by one while adding qx modulo m to an internal counter. The loop X,Y,X⁻¹,Y⁻¹ restores position and adds q. Its order r=m/gcd(m,q) counts the repetitions needed to restore the counter. The W direction carries no extra shift. We use spatial periods 60,60,60 and m=60, with q=60/r for every divisor of 60. The lattice spacing, alternating background and unit and fifth links are those of [R207](../../round207/echo/report.md).

The observer displaces one real scalar, with every other scalar initially zero, and measures that scalar alone at the same site. There are no readings along the path and no counter averages. The observer knows the normalization, launch convention, equations and candidate family. The primary data describe the derivative at zero amplitude. The two-slice launch follows [R213](../../round213/response/report.md). The original centered-momentum launch is a separate control.

A path returning to its starting position has accumulated a signed area A in the X,Y projection, measured in elementary squares. It restores the counter precisely when r divides A. The same local trace therefore tests whether certain paths close, even though the observer cannot see the hidden counter move.

## Exact distinction and experimental resolution

Of 66 order pairs, 21 first separated on tick four, 38 on tick six and seven on tick eight. The calculation uses integer-weighted path counts. A separate direct calculation on the full three-dimensional vertex labels, including equal-order variations of m and q, checked all 66 first differences. Four-step rectangles have areas 1, 5 or 25. Their contributions depend strongly on whether their sides use the weak unit links or the strong fifth links. The latest and smallest distinction is between r=12 and r=60.

For a finite observation choose the order whose predicted history minimizes the largest absolute discrepancy. Half the smallest pairwise distance is the worst-case noise margin. Below it, the decision is unique. At or above that margin the midpoint of a closest pair can agree with both hypotheses within the error budget.

| Last tick | Worst normalized margin | Orders separated at error 10⁻⁷ |
|---:|---:|---:|
| 8 | 1.11×10⁻¹⁸ | 0 of 12 |
| 70 | 6.04×10⁻¹⁰ | 0 of 12 |
| 140 | 8.39×10⁻⁸ | 10 of 12 |
| 240 | 7.30×10⁻⁷ | 12 of 12 |
| 512 | 1.03×10⁻⁶ | 12 of 12 |

The first three time windows in the output (`results.txt`) use exact path moments followed by 65-digit arithmetic. Later margins are numerical estimates. At an error allowance of 10⁻⁵ only two orders separate by 512 ticks.

If the W period is unknown among 40,60,80, allowing all three in the decoder still separates every order at tick 240 with a worst margin of 5.40×10⁻⁷. Fixing the wrong period can spoil the inference. A decoder assuming W=60 assigned the correct order in only one of twelve W=40 records and three of twelve W=80 records at tick 140. The launch convention also matters. Using full-first-kick templates on half-kick records gave only one correct order at tick 140. With matched half-kick templates all twelve separate at tick 240 at the same 10⁻⁷ error.

## A second measurement principle

Each connected component contains V r states, where V is the known number of spatial positions. The uniform mode contributes exactly 1/(V r) to the normalized point response. A temporal filter can suppress all other linear modes using weights fixed before seeing the signal. This provides a direct estimate of r without comparing waveform templates.

Using 15,360 ticks, all twelve orders were recovered. The [gap bound](methods.md) limits unwanted contributions in exact arithmetic to below 1.4×10⁻¹⁶. The smallest half-spacing between candidate weights is 3.858×10⁻⁸. This long filter explains what the observer is counting. The shorter full-template test had a larger noise margin. If V is unknown, the isolated weight gives the product V r. It does not separate the two factors.

## What the experiment cannot identify

For a fixed order the component reached from a point is the same graph after relabeling its counter by multiples of q. Unused components contribute nothing to linear propagation. For example, a three-state counter with q=1 and a nine-state counter with q=3 have identical point derivatives for all times. This argument also applies to distinct unused group operations in [R217](../../round217/nine/report.md) when the implemented permutations coincide.

Removing the unit links gives a second, stronger ambiguity. A fifth-step loop has area 25. In this control the accessible order is r/gcd(r,25). Each order dividing 12 and its fivefold multiple give identical returns, even at unbounded precision. This control holds the temporal coefficients fixed while changing the spatial graph.

## Finite nonlinear control

On 20×20×10 graphs we tested r=1,2,5,10 with m=r or m=10, giving seven cases. The R217 interaction averages over every counter state, including slots inaccessible to the linear graph. Equal-order records at distinct m agreed exactly in the linear runs. At strength .01 they differed by 8.96×10⁻⁷ to 3.49×10⁻⁶ in normalized response through tick 140.

At tick 140 the derivative templates correctly classified all seven cases for each sign at strength .01. At +.47 they classified five, and at −.47 four. A separate two-launch test averaging the sign-normalized histories at opposite polarities restored seven of seven at .47. This consumes two experiments. The nonlinear tests cover smaller graphs and four orders. They do not guarantee finite-strength performance on the 60³ family.

The result establishes observability of a specified commutator order. Determining total cardinality from the interaction is a separate experiment. Identifying the complete arithmetic of unused slots requires additional operations.

Run `./replay.sh` for [protocol](protocol.md), [methods](methods.md), paths (`paths.json`), independent verification (`checked.txt`), finite margins (`margins.json`) and nonlinear controls (`transfer.txt`).
