# Why time refinement moves the resonant wavelength

For the tuned lattice with nearest weight 0.25, let m be the number of time steps between sign reversals of the alternating background. The first resonant wavelength in microscopic sites is approximately **2077.14 √m** at large m. This explains both the movement of the band in [the discrete experiment](../../round85/refine/report.md) and its absence at fixed nonzero wavelength in [the continuous linearization](../../round85/continuous/report.md). The coefficient was computed from the continuous orbit, without fitting discrete wavelengths.

The mechanism is specific to the logarithmic force and to the placement of its zeros halfway between time samples. The background is retuned at every m. The calculation concerns the first variation and does not settle nonlinear stability at fixed launch error under time refinement.

## Why the logarithm supplies a first-order term

Write P for the time between successive zeros, h = P/m, s = 0.2 ln A with A the true continuous peak, and C = 15. The tangent equation in a spatial mode λ is

    v″ = (Q − λ)v,     Q = −0.8 + 0.2 ln |U|.

Let T(λ) and B(λ) be the trace and upper-right entry of the continuous transfer matrix in displacement and velocity coordinates from one zero to the next. Quantities without a mesh subscript below are evaluated at the continuous zero-pole orbit unless stated otherwise.

Consider the discrete family with samples at t = (j+½)h. Its centered difference can be represented by drift h/2, velocity update h(Q_j−λ)v, drift h/2. On a smooth orbit one expects an error of order h² in the one-period transfer. Here the simple zeros at the endpoints make Q singular. Split off 0.2 ln(2 sin(πt/P)) on 0 < t < P. Its integral vanishes. Its midpoint sum times h is exactly 0.2 h ln 2. Indeed, evaluating the factored polynomial z^m+1 at z=1 gives the product of the m positive factors 2 sin(π(j+½)/m) equal to two.

The first variation of the trace for a potential error δQ(t) is the integral of δQ times the upper-right element of the monodromy starting at t. This follows by differentiating the first-order matrix equation, inserting a unit entry in row two, column one and using cyclicity of trace. The weight takes the same value B at both endpoints. The first-order trace correction is therefore

    T_m(λ) − T(λ) = 0.2 h ln(2) B(λ) + o(h)

at matched peak, before the adjustment that sets the lowest periodic eigenvalue to zero.

Here are details of the asymptotic estimate. Near t = 0 the continuous solution is Vt + O(t³ |ln t|) with V nonzero. The regular remainder of Q has locally integrable second derivative. Replacing Q by midpoint constants incurs L¹ error O(h |ln h|), so the terms beyond first variation are O(h² ln² h) on this fixed time interval. The trace weight is Lipschitz because the derivative of a shifted monodromy is a commutator in which the singular term cancels from its upper-right entry. After subtracting B, its magnitude near each endpoint is bounded by a constant times the endpoint distance. A cell j intervals from a zero has integrated signed logarithmic error O(h/(1+j)²) and absolute error O(h/(1+j)). Weighting by distance and accounting for within-cell variation gives O(h² |ln h|). Splitting the drift and velocity update on each constant cell adds O(h³(1+|Q_j|²)) per cell.

For the background itself the acceleration is proportional to U ln |U| plus a smooth term. Its first cell contributes O(h² |ln h|) to the velocity error and its later midpoint errors sum to the same order, since the acceleration's second derivative is O(1/t) near a crossing. Drift over each half cell evaluates U at the middle with O(h²) position error. The accumulated stability factor stays bounded because h times the sum of 1+|ln |U_j|| is bounded. This estimate can be bootstrapped while the nodal error is below half the smallest sampled amplitude, which is of order h. At fixed peak the shooting time to the next zero changes by O(h² |ln h|), since the crossing speed is nonzero. Dividing these position errors by the sampled distance to the nearest zero gives total integrated logarithmic error O(h² ln² h). The equal adjacent peak samples differ from the true peak by O(h²). None of these corrections contributes at order h.

## From a missed crossing to a wavelength

At λ = 0 the continuous tuned solution y with y(0)=1, y′(0)=0 is positive and periodic. At λ = C the corresponding solution is U′/U′(0) and is antiperiodic. In both cases the lower-left transfer entry vanishes. Differentiating the Wronskian and using unit determinant gives

    D_j = −T′(j) = B(j) ∫₀ᴾ y_j² dt,     j = 0,C.

For j = 0, reduction of order gives B(0) = ∫₀ᴾ 1/y² dt. For j = C, varying the initial carrier slope V at a crossing gives B(C) = V dP/dV > 0. The last inequality follows because the quarter duration increases with peak and the crossing speed increases with peak on this branch.

Tuning forces T_m(0) = 2. With p_s the slope of the lowest periodic eigenvalue versus s, differentiating T(p(s),s) = 2 gives ∂T/∂s = D₀ p_s at the tuned point. Thus for the sampled peak s_m,

    m(s_m − s*) → −0.2 P ln(2) B(0)/(D₀ p_s) ≈ −0.1397372.

In contrast T(C,s) = −2 at every nearby continuous peak, by time translation. This removes the peak adjustment from the first-order trace at C. Set

    K = 0.2 P ln(2) B(C) ≈ 0.000604074786.
    m(T_m(C)+2) → K.
    m(a_m−C) → K/D_C ≈ 0.278177.

Here a_m is the first antiperiodic edge. If the phase at C over m steps is π−α, then α ≈ √(K/m). In a full cycle the carrier tangent has phase of magnitude 2α. The resonance requires a slow spatial phase α over that full cycle, hence T_m(λ_res) = 2 cos(α/2). Since T_m(0) = 2 and its derivative tends to −D₀,

    m λ_res → L = K/(4D₀) ≈ 0.000231042196.
    N_res / √m → π √(101/L) ≈ 2077.13588.

The second line uses the small-wave-number limit of sin²(π/N) + 4 sin²(5π/N) for the first axial sine. N_res here is a continuous estimate. A periodic lattice must use an allowed integer period, or a higher spatial mode.

## Strength and width of the band

The original [secondary forecast](protocol.md) inverted a speed conversion. It predicted a rate coefficient 5.318624. At m=4096 a discrepancy of 0.00445% remained. Expanding 2 cos(Pω) = 2 − D₀ λ gives the corrected squared speed in units of λ,

    c² = D₀/P² = ⟨y²⟩ ⟨1/y²⟩ ≈ 1.000022308.

Cauchy–Schwarz makes this greater than one for the nonconstant ground state. This quantity is a phase coefficient of the slow modes, without any claim about a universal signal speed.

The following modulation argument is a leading-order approximation. The slowly varying fractional peak perturbation of size ε changes p by about 0.2 p_s ε. Near the lower edge ω² ≈ c²(λ−p). A sinusoidal modulation of ω² at twice the mode frequency gives the resonant exponential rate equal to the modulation magnitude divided by 4ω, by retaining the resonant terms between positive and negative frequency solutions. With ω_res ≈ √(K/m)/(2P), the coefficient g_m per full 2m-step block per unit fractional peak error is consequently predicted to satisfy

    g_m / √m → 0.2 D₀ p_s / √K ≈ 5.31886134.

The ratio of the first-order band half-width to its center frequency is then about 216.408 m |ε|. This predicts a loss of the narrow-band approximation when m increases at fixed ε. The derivative limit at each m cannot be interchanged freely with time refinement. In particular, the result does not predict unlimited growth of a physical mode at fixed ε as m tends to infinity.

## Independent numerical checks

For each even m from 4 through 4096 in powers of two, we shot from a zero crossing and solved for the time scale and initial slope that put both the carrier velocity and the zero-mode tangent velocity at zero at the quarter endpoint. The transfer matrix uses physical velocities to avoid subtracting nearby displacements in the trace. A symmetry product of quarter matrices determines the half-period trace. For the coupling we propagate a complex carrier tangent with real peak displacement, take the derivative of the transfer acting on a negative-frequency spatial eigenvector, then project onto the opposite mode. Over a half cycle the projection factor ½ from taking a real part cancels the factor two converting to a full cycle. This procedure uses the full discrete first variation, without the adiabatic approximation.

At m=1024 all primary scaled estimates were within 0.18% of their continuous predictions. The peak shift had the largest relative error. At m=4096 the continuous long-wave estimate from the solved discrete resonance was 132,936.83 sites, versus 132,936.70 from the leading law. The corrected rate coefficient at that mesh agreed within 1.6 × 10⁻⁷ relative. Over the overlapping m=4 through 256 cases the largest relative difference from round 85 was 6.45 × 10⁻⁵ for the small eigenvalue and 2.17 × 10⁻⁶ for the coupling rate. Results close to band boundaries need corresponding numerical care.

After correcting the speed formula we specified a [transfer check](transfer.md) for five additional C values, changing only the common weight of the fifth hops and retuning. For C = 4, 6, 10, 20, 24 the revised rate coefficient was closer in every case at m=4096. The largest relative discrepancy was 3.30 × 10⁻⁷. The original coefficient missed by up to 0.0606%. These comparisons test the leading derivative, not finite-amplitude trajectories.

## Replay

Use `shasum -a 256 -c protocol.sha256 transfer.sha256`, `python3 run.py` and `shasum -a 256 -c replay.sha256`. Python 3.10 or newer and a C++17 compiler are required. The script combines the integration routine from round85/continuous/scan.cpp with measure.cpp in a temporary folder. It reads the independent round85/refine/results.json only for the comparison. Floating point byte equality depends on the compiler and machine.
