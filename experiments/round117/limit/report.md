# Recovering a joint clock and motion law in a restricted limit

We changed the relative strengths of the graph links as we changed scale. This produced a common dispersion, clock response and signed axial acceleration in a low-energy sector. It is not a large-box limit of the fixed R114 equation. The [arithmetic test](../arithmetic/report.md) and [source study](../scaling/report.md) reveal two costs of taking this limit.

## The microscopic family

The short and fifth-step weights are κ₀ε² and 1+κ₀−κ₀ε², with κ₀ at the [critical value](../../round110/marginal/report.md). This leaves the alternating eigenvalue C and its orbit unchanged. Both physical tick duration and site separation are .2ε in macroscopic units. A wave near axial microscopic momentum q₀=2πk/5 has q=q₀+.2εp. For either of the two lowest transverse charged harmonics, let m₀² be its original transverse eigenvalue (.215918 or .288705). Then

    λ = ε²m₀² + 4κ₀ε² sin²(q/2) + 4(1+κ₀−κ₀ε²) sin²(5q/2).
    λ/ε² → m₀² + 4κ₀ sin²(q₀/2) + (1+κ₀)p².

The four-step angle satisfies cos θ = 1+[(ab)²−(a+b)²]/2, with a=a₀−.04λ and b=b₀−.04λ. At criticality a₀b₀=a₀+b₀. Expanding gives

    D = (a₀+b₀)(a₀+b₀−2)/8 ≈ 1.00000927
    H = θ/(.8ε) → √(m²+c²p²)
    m² = D[m₀²+4κ₀ sin²(q₀/2)],   c² = D(1+κ₀).

The limiting speed is 1.09950905 in these coordinates. For k=1 there is a linear-in-ε term in the dispersion expansion. Centering momentum at the shifted local minimum removes this translation to leading order. A clock locked to the cell reads H−v(p−p₀) where p₀ is that minimum. Subtracting the full microscopic carrier momentum instead produces a divergent term for k=1. A physical detector must justify the phase convention.

## Predictions and measurements

In the infinitesimal, spatially uniform field S, the charged stiffness acquires a factor 1−2γS. Accounting for the carrier's neutral time weights gives B=∂H/∂S→−γR₀H with R₀≈1.00000618 from the zero-λ limit of the [source formula](../../round116/match/report.md). Hamilton's equations in a weak axial gradient give a coordinate acceleration coefficient

    (−H″B+vB′)/(γR₀ cε²) → 1−2(v/c)²,

where cε²=D(1+κ₀−.96κ₀ε²) is the measured small-momentum neutral speed squared. We use this speed for the comparison at each ε. This differs from the earlier unit-speed comparison. We evaluated the phase time dilation, derivative of moving phase at fixed speed and axial acceleration without tuning individual probes. The latter two tests compare with −γR₀ times the reference moving response and the formula above.

Of 512 scheduled combinations 466 had the required velocity on the stated branch. The inaccessible velocities were retained as missing cases. At ε=1 only 20 of 32 low-branch velocity and carrier combinations were accessible, and 10 met all three 1% criteria. From ε=1/32 onward all 32 did. At ε=1/128 the largest absolute normalized acceleration error was .000132 and the worst moving rate or lapse relative error was .000398. Halving ε at the last two scales reduced the largest errors by about four. At v/cε=.68 and k=0 the two low-branch predictions changed from −.02089 and −.05848 to +.075196 and +.075194 against +.0752. The [direct packet study](../packet/report.md) checks this change independently through ε=1/8.

High-branch solutions at the same speed fail. Their minimum macroscopic frequency among tested settings grew to 89.92 at ε=1/128, compared with a maximum of 2.435 for the low-branch set. This separates them at fixed bounded frequency for these axial carriers. No statement about the ability of a nonlinear observer to populate them follows. The [full cell calculation](../species/report.md) identifies other finite-energy sectors.

A 60-decimal-digit four-tick recurrence reproduced frequencies within 7 × 10⁻¹⁶ relative and the signed derivative by central differences within 1.9 × 10⁻⁹. Restoring the displayed decimal detuning changed frequencies by at most 1.6 × 10⁻¹⁰ on this sample. At fixed nonzero detuning the limit eventually fails since the tiny microscopic gap is divided by ε. The derivative check tests the diagonal projection on an isolated mode. It does not resolve coupled crossings or finite-field effects. The [held-field experiment](../../round118/field/report.md) explicitly tests those.

Run python3 run.py then python3 verify.py. Missing velocity cases in results.json contain only inputs, neutral speed, maximum speed and carrier center. The stored checks list relative frequency, derivative and detuning differences.
