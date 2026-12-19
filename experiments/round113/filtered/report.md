# Saturating the interaction protects the strong moving launch at early times

The localized upper carrier in [R110](../../round110/clockmatter/report.md) reached |u| above 10⁶ after only 53 updates. Saturating the neutral coefficient at R=1 kept both signs below 184 through 1,600 updates on the 320²×640 grid for all three tested widths.

## Interaction

Use the original twisted R96 lattice and the R110 notation. The added potential is −γ⟨b(S)w,Lw⟩ with w=Qu, S=TPu and b(s)=s/√(1+s²). The force is

    γ { T[b′(S) P(w Lw)] + b(S) Lw + L(b(S)w) }.

Thus b(0)=0 and b′(0)=1 preserve the initial integrated source on the checker and the leading response to small neutral perturbations. For a uniform S the charged stiffness factor stays between .998 and 1.002. For arbitrary S our [exact spectrum calculation](gap.md) bounds the charged spatial energy from below by .99174154 of the unmodified value. Independent finite-difference errors in the potential derivative are below 2×10⁻¹⁰ on the three mixed states in the R110 audit (`../../round110/clockmatter/audit.json`), using absolute error divided by max(1, |finite difference|). This calculation does not bound the full onsite potential or guarantee a particular trajectory. The additional saturation scale is an explicit modeling choice.

## Width controls

The [predeclared comparison](protocol.md) uses normalized projected core action, central amplitude and two RMS widths. At tick 1,600 on 320²×640, each of the six signed runs met the matched-control difference criteria. The table shows positive γ=.001. Negative γ gave almost equal projected core ratios but a distinct amplitude. All apertures scale with launch width so compare within a row.

| Width | Core, γ=0 | Core, γ>0 | Amplitude, γ=0 | Amplitude, γ>0 | Transverse width, γ>0 | Axial width, γ>0 |
|---:|---:|---:|---:|---:|---:|---:|
| 6 | .57843 | .56979 | .46836 | .46090 | 2.125 | 1.778 |
| 9.5 | .93488 | .93163 | 1.32475 | 1.31320 | 1.004 | 1.029 |
| 12 | .94070 | .93782 | 1.61087 | 1.58127 | .888 | .953 |

Near agreement with the matched reference permits substantial spreading of a narrow launch. The 120²×240 stress test also avoided the guard but could not fit the width-9.5 aperture. All boxes are periodic. A traveling pulse and its radiation can return through the boundary.

## Neutral response

The direct source and the observed mean differ. At width 9.5 on 320²×640, integrating the direct source against the positive checker tangent sequence through 128 ticks gives **5.25%** of the value computed by omitting b′ on that same observed trajectory. This is a measure of suppression along the path. A separate fully unsaturated launch already failed at tick 53. At tick 1,600 the positive trial's volume mean displacement was +1.49. At the same time on 500²×1000 the mean was −.509 despite a positive direct weighted density .727. The volume dependence and sign are important for any inference from displacement.

The site expression P(w Lw) can be negative pointwise. With variable b′ even the integrated direct source can change sign, as demonstrated by the [R114 counterexample](../../round114/edges/report.md). This motivates the distinct [positive bond experiment](../../round115/strong/report.md). Reproduction and diagnostic definitions are in [replay.md](replay.md).

## Alternative spatial filter

The [independent low-pass trial](spatial/report.md) kept both strong signs below 156 for 400 ticks. It retained only .34246% of the initial direct upper source and 88.54% of the lower source. The spectral dependence was independently recovered from finite-packet moments. This differs physically from the saturating model, which leaves the first direct source unchanged.

## Full R96 horizon

At 7,232 updates (T=1,446.4) on 500²×1000×5 both signs passed every predeclared trajectory criterion, with limited margin on the widths. The minimum over the final quarter was taken over snapshots eight ticks apart. Positive and negative denote ±.001.

| Quantity | Zero | Positive | Negative |
|---|---:|---:|---:|
| Minimum core, last quarter | .81657 | .78191 | .78191 |
| Minimum amplitude, last quarter | .90365 | .85894 | .85956 |
| Final transverse ratio | 1.37737 | 1.54819 | 1.54819 |
| Final axial ratio | 2.29778 | 2.56023 | 2.56023 |
| Last-quarter velocity | −.171100 | −.171192 | −.171192 |
| Final neutral mean | .00016 | 1.07496 | −1.07495 |

A pass here permits broadening by more than a factor of two axially. Relative to zero coupling, the transverse and axial widths grew by 12.40% and 11.42%, while the retained projected core fell 3.47 percentage points. The two signed trajectories' last-quarter speeds were within .054% of the zero value. All had slowed about 19% from launch. Thus saturation avoided the early catastrophic amplification while adding detectable spreading. The zero trajectory was reproduced independently in R110 with all 905 common observations equal to the R96 records on shared raw fields.

The center moved about 273 units on a 200-unit axial ring. The interval includes a full circuit and opportunities for radiation to return from smaller transverse periods. These tests cannot establish an infinite-volume localized solution, eventual stability or an interpretation of the projected action as mass.

## Changing volume at fixed mesh

At tick 1,600 on 540²×1360 the two signs had core .93243 and amplitude 1.3001 or 1.3002. Relative to 500²×1000, the core changed by .00021, central amplitude by at most .00060, transverse width by .054% and last-quarter velocity by .107%. **Axial RMS width increased 6.56%** to 1.12457 times launch. The positive run's neutral mean was −.183 versus −.509 on 500²×1000 and +1.493 on 320²×640. At matched volume relative to zero coupling, the larger-box axial RMS was 9.20% higher, so it still met the predeclared 15% matched-width criterion.

These results support a more limited inference for the aperture core than for the tails. The widths include all low-density radiation and use a periodic shortest distance depending on box length. The larger volume was tested through 1,600 ticks only. In particular the small margins of the long-run width thresholds need not survive a volume change. A new spacing or continuum limit was never tested here.
