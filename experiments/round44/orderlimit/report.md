# Does a crossing-order reversal survive joint refinement?

At axial spacing 1 and time step 0.1 the tag crosses first in the stationary packet and the carrier crosses first in the moving packet. **This reversal disappears under joint axial and temporal refinement.** On both finest grids the tag crosses first in both packets, with the order resolved by signs at consecutive ticks.

## What counts as an event

Use the full real-field solver, physical length 121, transverse periods 20 and 20, hidden period five, and matched continuum launches in [the axial refinement study](../axial/report.md). The tag amplitude is 0.01. Compare launch speeds zero and 0.4 through time 100. At every tick compute the circular centroid of the same energy diagnostic, including the axial gradient weight $1/h^2$. At this point on the axial line $x=y=0$ use cubic spatial interpolation of all five residue amplitudes. With $B=2\pi/5$ form two real signals

$$
C(t)=\frac15\sum_{r=0}^4 u_r(t),\qquad
D(t)=\frac{1}{0.025}\sum_{r=0}^4 u_r(t)\cos(Br).
$$

Both begin positive. Count strict sign changes starting from one, including both directions. No velocity or unwrapped phase enters this readout. Compare carrier event 28, an upward crossing, with tag event 35, a downward crossing. These indices were selected from the earlier time-only test. Their selection is exploratory.

A sign change belongs to the open interval between its two samples. For carrier bracket $(c_0,c_1)$ and tag bracket $(d_0,d_1)$ the possible time difference lies in $(d_0-c_1,d_1-c_0)$. The order is resolved when the intervals are disjoint, even if they share a nonzero endpoint sample. Overlapping brackets leave it unresolved by signs alone. Decimal crossing times below are estimates from linear interpolation. This convention locates a sign change between discrete samples and cannot rule out unresolved sub-tick oscillations.

## The same two events on each grid

The signed difference is tag time minus carrier time. A negative estimate means tag first.

| Axial step | Time step | Rest estimate | Moving estimate | Rest order by signs | Moving order by signs |
|---:|---:|---:|---:|---|---|
| 1 | 0.2 | −0.12205 | −0.02777 | unresolved | unresolved |
| 1 | 0.1 | −0.06774 | +0.08255 | tag first | carrier first |
| 1/2 | 0.1 | −0.06639 | −0.05941 | unresolved | tag first |
| 1/3 | 1/15 | −0.07286 | −0.06419 | tag first | tag first |
| 1/4 | 0.05 | −0.05458 | −0.06489 | tag first | tag first |

At unit spacing with time step 0.1 the stationary tag changes sign between 74.6 and 74.7, followed by the carrier between 74.7 and 74.8. The carrier at 74.7 is about −0.0040, so a small absolute signal error could affect the shared endpoint. In motion the carrier changes sign between 80.7 and 80.8 and the tag between 80.8 and 80.9. Holding this same time step while halving axial spacing changes the moving order.

On the finest grid the stationary tag crosses between 74.65 and 74.70 and the carrier between 74.70 and 74.75. The moving tag crosses between 81.40 and 81.45 and the carrier between 81.45 and 81.50. The signed differences therefore both fall in $(-0.10,0)$ by the bracket test.

## Sampling and observer dependence

Using only one reading per time unit, or starting that schedule an integer half-count of ticks later, gives the same interpolated signs for this pair. A one-unit cadence is too coarse to resolve such small separations reliably. The unshifted unit samples place both crossings in the same interval in each finest-grid run.

Tracking the centroid of the tag norm or evaluating on the nominal path $w=0.4t$ preserves the interpolated signs here. In the time-only refinement the moving difference ranges from +0.04747 on the nominal path to +0.08255 at the energy centroid. On the finest grid it ranges from −0.07125 to −0.06320. These choices sample different positions. A strictly increasing relabeling of time on the same trajectory preserves event order.

This is a comparison of two separately prepared solutions with specified real quadratures. A change of the tag phase convention, or a different hidden-residue origin without recalibration, changes the events. The comparison establishes neither reversal of causality nor exact convergence to a common time map. A robust opposite order would obstruct a single monotone map matching both chosen event sequences. Here that obstruction does not persist across the refined rules.

Run `python3 run.py` with C++17. JSON records retain the times and signal values bracketing the selected pair, event counts, and all pairs with interpolated separation below one unit. The configuration is transverse period, launch speed, steps per unit, tag amplitude, frequency multiplier, carrier flag and inverse axial spacing.
