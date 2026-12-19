# A nonlinear pulse can carry a large signal past the long-wave distance

At exchange rate Ωh=.5, 58.12% of the strongest packet's final squared disturbance lay beyond the entire launch interval expanded at speed √.95 plus .005 units of distance. At Ωh=.8, the corresponding fraction was 1.99 × 10⁻⁸. Both results concern a single class of packets in the compensated model at finite resolution. They measure the difference between a perturbed solution and an exact traveling background. The difference is not a separately conserved energy.

## Exact reduced dynamics

Use the traveling wave and diagonal spatial coordinate of [R1199](../../round1199/wave/report.md). Internal label dependence is through x+y modulo five. Both H₅ generators take this label forward by one. The two internal edge coordinates can be replaced by their normalized sum and the resulting incidence is D=(shift−I)/2. The other combination stays zero. The spatial sum over three identical axes similarly produces a factor √3. Unlike the linear calculation, all five internal harmonics evolve.

Write the total field as X+h u, X the exact neutral wave, s its forward strain, g=Δu the perturbation of strain, v the perturbation of physical velocity, τ=t/h. Write y,p for the normalized edge position and velocity in lattice units. Then

    F = r y + √3 D(sg+g²/2),      U = Xu + h u²/2,
    u′ = v,      y′ = p,      p′ = −rF,
    v′ = −Δ* [3Bg + √3(s+g)D*F] − h²(X+h u)D*D U.

The squared disturbance is the sum of v², 3Bg², p², F² and h²|DU|² over labels and planes. These are the squared differences between the energy variables of the two solutions. A second diagnostic keeps only field velocity and spatial difference. An [independent implementation](verify.py) evolves all 125 labels and 250 internal edges per spatial direction using total field values, an explicit graph and no internal reduction. At 96 planes and A=.1 its centroid displacement and final-to-initial disturbance ratio agreed with both rates of the reduced solver to within 4.7 × 10⁻¹⁰, limited by printed precision. The check preserves spatial plane symmetry.

## Two packet widths

The [first comparison](protocol.md) used width √N planes, with a Gaussian multiplied by a cosine-squared taper at three widths. At N=8192 and A=.001 the centroid speeds were 1.00618 and .88353, within .0016 of the two limiting rays. The broad initial interval means the measured center alone cannot establish how much traveled beyond the long-wave distance from every initially disturbed point. The first development run also sampled final velocity before its last half kick. The archived runs all include that kick.

The [compact follow-up](support.md) uses width ten planes and the same taper, vanishing outside ±30 planes. We allow 31 planes for initial support including bond differences. At N=8192 the distance cutoff at T=1 is √.95+.005+31h/√3. The following fractions use the finest time step, Δt/h approximately .0125.

| Launch | Beyond at r=.5 | Field only | Beyond at r=.8 | Field only |
|---|---:|---:|---:|---:|
| Linearized | .85916 | .86632 | 1.77 × 10⁻¹² | 2.84 × 10⁻¹² |
| A=.001 | .85917 | .86632 | 3.74 × 10⁻¹² | 5.98 × 10⁻¹² |
| A=.02 | .85930 | .86751 | 7.89 × 10⁻¹⁰ | 1.26 × 10⁻⁹ |
| A=.1 | .58120 | .60824 | 1.99 × 10⁻⁸ | 3.18 × 10⁻⁸ |

The last time-step halving changed the largest-amplitude fractions by .00123 and 5.4 × 10⁻¹¹. Both weak-launch forecasts passed. Carrier displacement scales as hA and its initial strain is of order A. With width fixed in cells the total disturbance per unit area shrinks as h decreases. The experiment therefore does not prove a bound on fixed-energy nonlinear pulses. The comparison changes edge polarization with the rate to launch the upper branch in each system. The two rates share the same field displacement profile.

For replay use sh run.sh, then the R408 Python environment on support.py, verify.py and check.py. Wide (`measured.log`) · Compact (`compact.log`) · Full graph (`verify.log`) · Scores (`check.log`). Each numerical row lists planes, step refinement, r, amplitude (zero denotes linear), centroid displacement, final-to-initial squared norm, field-only final center, boundary fraction and, for compact runs, the two exterior fractions.
