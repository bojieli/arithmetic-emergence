# When can a local observer recover spatial dimension?

**An observer given ball counts and diffusion returns recovered the imposed dimension in all 20 large controls, including two and four dimensions.** On the two original R205 graphs the same observer could distinguish the graphs but could not resolve a stable dimension. A finite counter, a small box and a change in diffusion rates each altered the measured exponent.

The result concerns an added probe. The [R205](../../round205/even/report.md) periodic field preparations can have indistinguishable histories on different graphs. Here we assume the observer can distinguish individual visited vertices, access unit links and launch a point disturbance. These capabilities reveal information unavailable to the periodic preparations.

## Experiment

There are d spatial axes of lengths 2L,L,…,L and a counter modulo m. A Y step adds x to the counter. In the second wrap convention a W winding also adds L to x. We use both wraps where d≥3 and only X,Y for d=2. There are 100 deterministic cases. The observer receives only the number of distinct vertices within r unit hops and the same-vertex return probability for a continuous-time walk of rate one on each unit link.

If volume scales as rᵈ and return probability as t^(−d/2), the following estimators both approach d.

    b(r) = log[B(2r)/B(r)] / log[(2r+.5)/(r+.5)]
    h(t) = log₂[P(t)/P(4t)]

The half-step volume correction removes the leading ordinary lattice boundary term. The [prespecified rule](protocol.md) pairs r=6,12,24,48 with t=1,4,16,64. A decision requires both estimates within .25 of one positive integer at two consecutive scales. Conflicts and missing plateaus count as unresolved. The [estimator](estimate.py) has no access to degree, graph size, counter period or dimension.

* In the primary 60 graphs, m=1 or 5, the rule recovered 26 dimensions and abstained 34 times. All 20 at L=160 or 320 were correct. At L=10 or 20 no case resolved.
* Among 40 additional cases with L=80 and eight other counter periods, only the five with m=2 resolved. Across all 100 cases there were **31 correct decisions, 69 abstentions and no wrong decisions**. These counts describe this finite grid and rule.
* Changing the pairing after inspection, using heat times four times longer and dropping the last ball interval, gave 53 correct decisions and 47 abstentions. Relaxing the original tolerance to .35 gave 38 correct, four wrong and 58 unresolved. All four errors at L=m=80 added two dimensions, for both wraps of d=3 and d=4. The apparent accuracy depends on the abstention rule.

## What the two R205 graphs reveal

Both have 10,000 vertices. The ordinary wrap gives 1,311 vertices within six steps, 7,263 within twelve and diameter 20. The sheared wrap gives 1,318, 8,657 and diameter 16. The first ball exponents are 2.618 and 2.878 while the first diffusion exponents are 5.016 and 5.023. Both graphs saturate before a shared plateau develops. Direct enumeration independently reproduces 638,920 and 638,918 ten-step closed walks per root.

There is a distinction between counting imposed axes and observing a scaling dimension. Within this family, a single radius-two count gives

    B(2) = 1 + 2d(d+1) + 4 × 𝟙[m>1].

The two orders of each signed X,Y pair reach distinct counter values. No other pair splits at this radius. The six possible counts for d=2,3,4 are distinct. This shortcut identifies the generator count under a strong prior, even in small graphs where the large-scale exponent is inaccessible. All 100 BFS histograms pass this identity.

## Two ways extra dimensions appear

**Counter growth.** An X,Y commutator of side lengths a,b changes the counter by ab while restoring spatial coordinates. On the infinite version an unbounded counter therefore contributes two powers of radius. A fixed finite counter eventually saturates and leaves exponent d. At d=3 and L=m=80 the first two ball estimates are 5.044 and 4.867, with diffusion estimates 5.169 and 5.304. At d=3, L=320 and m=5 the last two are 3.017 and 3.004 for volume and 3.013 and 3.003 for unit diffusion. On any fixed finite graph the ultimate exponents both tend to zero.

**Different probe rates.** With the d8 short-plus-fifth weights, a fifth link preserves all five-site residues and the counter. Rare short links let the walker change residues. In the ordinary d=3, L=320, m=5 graph, the last weighted diffusion exponent rises to **5.897818** while unit diffusion gives 3.0032 on the same interval. A parameter-free calculation splits this into 2.800706 from diffusion on the fifth-link component and 3.097104 from mixing within the 625-state residue cell. The product approximation has an analytically derived error bound. Its largest evaluated slope error across all 30 weighted graphs and four intervals was below .000013. See the [proof and validation](methods.md).

Thus a measured exponent near six is compatible with three imposed spatial axes. This experiment recovers dimension under specified observational conditions. It offers no mechanism selecting three spatial dimensions. A stronger field-based test would measure return using an actual localized perturbation of the interacting dynamics while separately varying which counter and residue information is accessible.

Replay with `./replay.sh`. The measurements (`signals.json`), predictions (`predictions.json`), answer key (`key.json`), summary (`results.txt`), [follow-up](followup.md), sensitivity checks (`diagnostics.txt`) and independent validation (`validation.json`) are saved separately.
