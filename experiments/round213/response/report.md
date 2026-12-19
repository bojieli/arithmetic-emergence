# Measuring dimension from one field record

**A single local field history can give an exponent close to three on one scale and close to six on another.** In the largest ordinary three-axis graph the same point impulse gave 3.312, 3.258, 3.370, 4.192 and 5.897 as we changed the temporal filter. The microscopic field equation stayed fixed. Every input to the filter came from the source site. No random walker or second propagation rule was introduced.

There are two different questions. How many axes did the model builder assign? Over what range of scales does the field actually exhibit the growth law expected for that dimension? The first two echoes already answer the first question in most of these examples, given the equation and its equal-weight convention. They cannot establish the second.

## What the observer does

Use the graph and alternating field from [R207/echo](../../round207/echo/report.md). The first axis has length 2L and each remaining axis has length L. A Y step adds x to a five-state counter. Where a W axis exists, its wrap either preserves x or adds L. We changed the dimension from two to four and rescaled each axis weight by 3/d to keep the total fixed.

The observer changes a displacement at one location and reads the same real scalar at counter zero. A point launch changes counter zero alone. Three controls at the same location write all five counters with equal displacement or with a cosine of harmonic one or two. Each observation starts at one after normalization.

In the simplest launch, the initial displacement is present on two consecutive slices, indexed −1 and 0. The initial staggered momentum vanishes. The checker has a reflection symmetry about the midpoint of those slices. In the linear response this makes

    c₀ = 1,    cⱼ = (u₄ⱼ + u₄ⱼ₋₁)/2

an exact cosine moment of the four-tick transfer. Higher frequencies cancel in the following weighted average of the measured values.

    R(t) = [1 + 2 Σⱼ wⱼ(t)cⱼ] / [1 + 2 Σⱼ wⱼ(t)]
    wⱼ(t) = exp[−a j²/(4t)],   j = 1,…,224,   a ≈ .640006
    D(t) = log₂[R(t)/R(4t)].

Here t sets the width of an analysis window. The actual free evolution lasts 896 ticks. With an ordinary gapless d-dimensional dispersion law and enough modes in the window, R(t) scales as t^(−d/2). A band gap, finite volume or partial resolution of internal states can all invalidate this scaling. The [derivation](methods.md) gives the exact filter and its limitations.

## What the estimates recover

The [prespecified rule](protocol.md) reports an integer if both D(1) and D(2) lie within .45 of that same positive integer. This is a short-scale test. Its two windows overlap, so success supplies limited evidence of a plateau. The four source choices on each graph are controls, not independent statistical samples.

* Across 24 graph configurations and 96 linear records the rule made 36 correct decisions, 60 abstentions and no wrong decisions. It recovered the imposed dimension on nine configurations. The 36 decisions were unchanged for any additional error up to 10⁻⁷ per normalized sample using the two-slice launch.
* The 36 decisions include four two-axis records, 28 three-axis records and four four-axis records. At L=80 the ordinary four-axis point response gave 4.522 and 4.342. The rule abstained. At L=40 the sheared four-axis graph gave 4.443 and 3.716 and passed. That agreement partly reflects finite-volume effects.
* The first two samples separately recover a local coupling variance that encodes the imposed number of axes. This decoder correctly identified all 76 records at L≥20. At L=10 some forward and backward fifth links reach the same neighbor. The generic decoder gave four wrong answers and 16 abstentions there. In the ordinary three-axis graph it estimated 1.80 and reported two.

## Why the exponent changes

The [earlier graph experiment](../../round207/growth/report.md) imposed a diagnostic walk. The field record now measures a closely related spectral quantity. At L=320 and d=3 the point-launch late exponent 5.897461 differs from the independently calculated weighted-walk exponent 5.897818 by .000357. Across all twelve three-axis point records the absolute difference at that scale was below .000422. This makes the preceding explanation testable directly in the field. Fifth links preserve the fast residues while the much weaker short links mix them. Over this window the slow spatial variation contributes about 2.80 to the walk exponent and the residue cell contributes about 3.10.

Changing the internal preparation also changes the result. In the same large graph, D(64) was 5.779 for equal counters, 5.870 for harmonic one and 5.990 for harmonic two. These shifts are small at early times. At late times the measured averages are tiny. For the point source R(256) was 1.81×10⁻⁷. The same 10⁻⁷ normalized error allowance gives a conservative interval of 5.25 to 7.08 for the late exponent. Resolving the small differences between internal preparations would require more precision.

There is also an exact loss of information. A counter-independent launch remains counter-independent in the full equation. Changing the Y twist from one to zero then leaves its entire scalar history unchanged, while the graph changes from a connected cover to five disconnected copies. Counter-resolved preparations remove that particular obstruction.

## A nonlinear control and a failed preparation

The original R207 convention sets the centered momentum to zero and applies a half kick on the first step. Applying the two-slice formula to this different preparation gave **1.467 and 1.241** on the ordinary L=80 three-axis graph at strength .01. Correct interpretation requires the launch convention.

A change of polynomial basis recovers the desired filter from that same single half-kick record. It is exact for the linear equation. With the actual nonlinear law at γ=.032, the 160-tick neutral experiment gave 3.31239 and 3.24864 at strength .01, and 3.31013 and 3.24296 at strength .47. The two-slice launch gave very similar values. These calculations used reflection symmetry only to reduce storage. Neither of the original L=10 graphs resolved a short-scale dimension under the nonlinear tests.

**The field reveals a scale-dependent spectral dimension under controlled preparation.** It does not select three axes, prove that a measured power law is the geometric volume exponent, or recover all hidden structure. A useful next test would challenge the observer with uncertain launch timing, colored noise and unknown counter mixing, while requiring one preparation to predict a second response at another spatial location.

Run `./replay.sh` for the records (`records.txt`), answer key (`key.txt`), decisions (`results.txt`), nonlinear controls (`large.txt`), launch correction (`conversion.json`) and numerical checks (`verification.json`).
