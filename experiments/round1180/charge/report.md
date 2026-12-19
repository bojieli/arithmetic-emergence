# R1180 | What fast exchange does to the approximate rotation charge

**The reduced nonlinear stress preserves the weak-amplitude powers. It can still dominate the measured charge variation.** For the narrow one-mode x packet the gradient correction increases the peak by a factor of 12.72 on the finest grid tested. For a generic one-mode central rotation on all 125 labels the factor is 2.69. Broad packets show little change. Whether the original fast system inherits the amplitude law in a joint limit depends on the initial bond oscillations.

[Protocol](protocol.md) · Scores (`summary.log`) · Data (`data.log`) · [Refinement](refine.md) · [Micromotion](micro.md)

## Force and torque

Use the [R1178](../../round1178/exchange/report.md) fast system in the region where its positive stiffness function equals q. For a bond write s for the vector of forward strains, P for removal of its label mean and B=.95. Completing the square on the fixed-mean leaf gives

    Q = B − P(s²)/2,
    (‖q‖² + ⟨q,s²⟩)/2 = constant + ‖q−Q‖²/2 + B‖s‖²/2 − ‖P(s²)‖²/8.

Thus the reduced stress is Qs, and its strain derivative is diag(Q) − diag(s)P diag(s). This agrees with [R1179](../../round1179/limit/report.md). The derivative check (`check.log`) matches the signed stress to 6×10⁻⁹ absolute on a random test. No extension to arbitrarily large gradients is valid.

Take an order-five left translation preserving M, either X or the central Z. Its 25 cycles give signed Fourier indices k=0, ±1, ±2. Write R for the real skew generator multiplying each Fourier coefficient by ik. The scalar charge is J=−⟨Ru,u̇⟩/2 with u the displacement. The spatial term in its derivative is

    −⟨Rs, s P(s²)⟩/4.

The mean subtraction drops out by skew symmetry. Within each cycle, using Fourier coefficients normalized by 1/5 and unnormalized label sums, the same expression is (25/8) times the imaginary part of the sum of all ordered four-coefficient products with signed indices adding to 5. A numerical test gives .193751263636 by both routes. The internal term is ⟨Ru,(1+u)M(2u+u²)⟩/4. Neither term generally vanishes. The code uses adjacent time levels for J, so the two accumulated torques reproduce J−J₀ by the centered update. The maximum discrepancy relative to initial charge was 1.68×10⁻¹³ on the primary grid.

Translation preserves both energies. Only terms with nonzero integer index sum divisible by five can torque the charge. At fixed grid and finite time the solution is analytic in small launch amplitude A. With only k=±1 seeded, the k=±2 fields first appear at order A². A product whose indices sum to five therefore costs at least A⁵. With both harmonics initially O(A), the internal cubic 1+2+2 contributes already at A³, whereas the gradient energy is quartic and can use 1+1+1+2 at A⁴. Dividing by nonzero J₀ proportional to A² gives:

| Launch | Total variation bound | Gradient torque integral alone |
|---|---:|---:|
| First harmonic | O(A³) | O(A³) |
| Both harmonics | O(A) | O(A²) |

These are upper orders for the undressed scalar charge. Noncancellation requires a check for the chosen launches. This extends the [R1160](../../round1160/cycles/report.md) counting argument beyond a single internal cycle to the full graph with nonlinear spatial bonds.

## Fixed-grid measurements

[Solver](dynamics.cpp) · [Launch code](generate.py). Periodic length 64, h=.25, dt=.025, through T=20. Width W is the standard deviation of the Gaussian. The X experiment lifts the x cycle as in [R1176](../../round1176/embed/report.md). The Z experiment multiplies each harmonic by an independent unit-RMS complex Gaussian vector over the 25 (x,y) pairs, seed 1180. No projection onto a particular mass band is made. Initial displacement and velocity use the real and imaginary parts, with clockwise velocities scaled by the corresponding nearest-cycle mass in both experiments. Both harmonics, when present, have the same initial amplitude scale. Energy is not matched between one- and two-harmonic tests.

Peak values below are max |J−J₀|/|J₀| in ppm at A=.02. Powers use A/8 and A/16, the last two of five amplitudes. Spatial peaks take the maximum of the absolute **signed cumulative** spatial torque divided by initial charge. Internal and spatial peaks need not occur together.

| Rotation | W | Launch | No correction | Corrected | Spatial peak | Total power | Spatial power |
|---|---:|---|---:|---:|---:|---:|---:|
| X | .5 | first | .0811 | 2.399 | 2.310 | 2.996 | 2.994 |
| X | .5 | both | 12250 | 12168 | 283.3 | 1.000 | 2.000 |
| X | 4 | first | 9.844 | 9.842 | .00228 | 3.003 | 3.003 |
| X | 4 | both | 13224 | 13224 | .1505 | .995 | 1.996 |
| Z | .5 | first | .511 | 1.392 | .855 | 3.021 | 3.024 |
| Z | .5 | both | 2591 | 2290 | 315.5 | .988 | 2.000 |
| Z | 4 | first | 7.393 | 7.397 | .00392 | 3.024 | 3.010 |
| Z | 4 | both | 5078 | 5078 | .0429 | .984 | 2.004 |

At W=.5 the largest relative change in corrected peaks from halving dt was .154%. The spatial grid matters substantially more. The ratio of corrected to plain one-mode X peaks fell from 29.59 through 19.14 (`fine2.log`), 14.36 (`fine4.log`) to 12.72 (`fine8.log`) on successive halvings at fixed dt/h=.1. The corresponding Z ratio went from 2.73 to 2.69. At the finest resolution corrected one-mode peaks were 1.916 and 1.587 ppm respectively. All tested effective coefficients exceeded .948 and the local Hessian lower bound exceeded .943. Additional initially z-only launches (`specialscore.log`) show larger finite-amplitude power corrections (up to .083) but the same ordering. No mesh-independent coefficient is inferred.

## Joint weak-amplitude and high-frequency limit

The following estimates concern continuous time, fixed finite grid and fixed T. They apply the [R1179 fast equations](../../round1179/limit/report.md) and [second-order correction](../../round1179/limit/second.md) to charge, with a uniform margin above the cutoff, conserved means B and bounded initial contrasts. They concern the scalar charge alone, without assigning a charge to the bonds. Write ε=1/Ω. In scaled fields U=(X−1)/A, V=U̇, g=GU for spatial difference G, set y=q−Q, w=q̇/Ω and C=M†. Then

    ẏ = Ωw + A² P(g GV),      ẇ = −Ω M y,
    V̇ = f_A(U) − G*(g y),

where f_A is the smooth effective acceleration divided by A. Here f_A extends to A=0. The charge after division by A² is −⟨RU,V⟩/2. Its initial value is bounded away from zero for these data. On a fixed time interval the normalized fields and V̇ remain bounded uniformly for small A, large Ω by the same compact-tube argument as R1179 applied to this rescaled system. The free contrast oscillations must themselves allow the cutoff margin.

Substitute y=−ε C ẇ in the last force. Its integral equals

    ε [G*(g Cw)]₀ᵗ − ε ∫ G*((GV) Cw) dt.

The integral term is O(ε²) using w=ε(ẏ−A²P(g GV)) and one integration by parts. If w(0)=0, the velocity error is ε G*(g Cw) + O(ε²), and the position error is O(ε²). Indeed the displayed leading velocity correction has integral O(ε²) by the same identity, and the remaining f_A difference is Lipschitz in position only, so Gronwall closes. For y(0)=w(0)=0, the fast displacement and momentum are both O(A²ε) by integrating their forced skew evolution once by parts. The displayed bound then improves to O(A²ε²) for normalized field errors and fractional charge difference. A prepared start q=Q,p=0 thus has no order-one contrast floor.

For a lightest-band-only free oscillation even with w(0) nonzero, the order-ε velocity correction is the same endpoint expression plus a slow response to the initial velocity shift −ε G*(g(0) Cw(0)). To see this, use the effective solution with that shifted initial velocity as reference and repeat the preceding argument. Replace w by its free evolution at cost O(A²ε²) and expand the shifted solution to first order. For X-sector launches the effective field and its linearized evolution preserve central charge zero, while the free oscillation has central charge ±1. Both corrections are orthogonal to the charge derivative. For pure Z launches at A=0, the field has central charges ±1. Multiplication by the free bond contrast gives only 0, ±2, again orthogonal. Smooth dependence on A then allows an O(Aε) remainder in this latter case.

| Initial contrast | Fractional charge error vs effective | Sufficient for o(A³) on pure launch |
|---|---|---|
| Generic bounded | O(ε) | Ω A³ → ∞ |
| Lightest band, pure X | O(ε²) | Ω A^(3/2) → ∞ |
| Lightest band, pure Z | O(Aε + ε²) | Ω A² → ∞ |
| Prepared q=Q, p=0 | O(A² ε²) | Ω √A → ∞ |

For mixed launches the generic sufficient condition to see o(A) is ΩA→∞. A prepared start already has a smaller error in any joint high-frequency, weak-amplitude limit. These statements are not uniform in storage duration, spatial refinement, or inverse initial charge.

### A check on the order of limits

[Short-time calculation](micro.py) · Signed coefficients (`micro.log`). At scaled time Ωt=1 use g₀=GU(0), d₀=GV(0), L=⟨Rg₀,g₀ · (·)⟩/(2J₀/A²). The leading fractional difference for w(0)=0 and fixed initial contrast y₀ is

    ε L[sin(√M)/√M y₀] + O(ε²).

For a prepared start, integrating the newly forced y instead gives

    A² ε² L[(1−cos √M) C P(g₀ d₀)] + O(A² ε³).

For one-mode W=.5, the respective coefficients are +.002191 and −.23745 for X, −.003546 and −.41239 for Z. The generic contrast used one centered uniform draw in ±.06 per bond, seed 1181. Its first coefficient vanishes to rounding when the contrast is projected onto the lightest band. It does not vanish for mixed Z under that projection. These nonzero short-time coefficients show why the generic and prepared scale requirements cannot simply be dropped for uniform o(A³) matching of the entire normalized charge trajectory. They are analytical short-time checks, not direct simulations at finite exchange frequency.

Run `sh round1180/charge/replay.sh` from the project root on CPU.
