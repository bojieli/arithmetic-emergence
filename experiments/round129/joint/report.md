# Which arithmetic and clock tests can distinguish the revised bond force?

**Every period-five experiment here is exactly insensitive to the change of bond law.** When the arithmetic waves also carry a common axial gradient, the three laws produce different neutral fields and clock shifts. The neutral product detector still passed all 24 departure tests per law. At a later time the revised clock detector missed eight products that the original intensity detector read successfully.

## Three interactions and a common free evolution

Keep the unforced [R126 scalar field](../../round126/joint/report.md), local potential Σ S⁶/6 and affine restoring force near the alternating carrier. Use short weight K=κ₀ε², fifth weight H=1+κ₀−K, κ₀=.20890894205034952, h=.2, γ=.001 and the same positive Laplacian L=K L₁+H L₅ throughout. Here Lⱼ uses j successive steps of each spatial generator and its inverse. A signed Y step of length j shifts counter z by jqx. Let P average over the counters, T=I−L/[12(K+H)], S=TPu and v=(I−P)u+S.

Only the density in −γ Σ bε(S)M(v) changes, with bε(S)=S/√(ε²+S²). The [R128 comparison](../../round128/control/report.md) defines Mⱼ as half the sum of squared differences over incident j-step edges. We evaluate

    full     K M₁ + H M₅
    unit     K M₁
    blend    K (4M₁+M₄)/5.

The linear stencil and T retain both lengths one and five, including when differentiating the new interaction.

## Exact quotient result

Consider the repeated tile in which deviations depend only on x,y,W,z modulo five. It embeds on a 25-counter cover with compatible periods as shown in [R121/lift](../../round121/lift/report.md). For any generator G on this quotient, G⁵ is the identity and G⁴=G⁻¹. The two fourth-step neighbors exchange positions with the two unit-step neighbors. This includes the counter shift on Y. Thus M₅=0 and M₄=M₁ pointwise.

Equality of the energy restricted to a subspace alone need not imply equality of unrestricted gradients. In this case the extra force also agrees pointwise. Its terms depend on M and on

    Jᵢ = Σⱼ kᵢⱼ [bε(Sᵢ)+bε(Sⱼ)] (vᵢ−vⱼ).

The fifth differences vanish and the paired fourth differences exchange with the unit differences in J. All projections used after variation preserve the tile. The affine slope is uniform in space, and both previous and current deviations belong to the tile. Induction therefore gives the same trajectories under all three laws while the affine guard holds. This argument applies to the specified quotient and does not assume that every fifth-kernel state on a 25-counter cover has this property.

## Joint arithmetic and clock observations

As in [R125](../../round125/joint/report.md), take δ=2π/5. At x=a,y=0 write .1 cos(δz). On y=b write .1 cos[δ(z+W)]. Add a rotating second-counter free mode of amplitude .1 whose shape at q=±1 is χ(y) exp[2iδ(z−qxy)], with χ(0)=1 and χ elsewhere equal to (√5−1)/4. The untwisted control uses exp[iδ(2z+y)]. All amplitudes are normalized by ε. No drive follows preparation. The maximum physical deviation was below .301 in the 1,482 real-field records.

For each real axial profile we take twice its first Fourier coefficient, double its angle, round in fifth-turn units and multiply by three modulo five. The neutral profile averages over x,y,z. For the clock, project onto the rotating mode at each W and divide by its axial mean. Use the phase and squared modulus of this ratio as separate profiles. A known W origin, known mode shapes and a specified time are required.

The explicit full and blended scalar solvers agreed exactly in the recorded active quotient observables. At t=.8 the joint neutral detector gave all 150 expected answers at both normalized thresholds 10⁻¹² and 10⁻¹⁰. There were 100 ordinary, 25 reversed and 25 zero-twist products. At t=3.2 the relative clock phase and intensity each returned 150/150 at 10⁻¹², falling respectively to 30 and 90 at 10⁻¹⁰. None of 282 joint nulls activated at these primary samples. All primary product decisions agree with the R126 reference. The average clock shift at t=3.2 differed from the R126 modal result by at most 1.59 × 10⁻¹³ radians.

A direct 50 by 10 by 10 visible cover with all 25 counters at ε=1/2 matched quotient profiles within 5.90 × 10⁻¹⁴ through tick eight for the sampled clock-only, overlapping and disjoint preparations. This check used all three density choices and explicit fourth and fifth paths.

**Numerical failure at the late sample.** At t=6.4, q=1, ε=1/64 with only the second writer at b=0 and γ=0, both real-field laws produced a false intensity activation of 1.2745 × 10⁻¹². This differs from the archived R126 decision. At zero coupling the two counter pairs evolve independently and the exact clock has no axial modulation. The modal residual is zero. The failure illustrates that a 10⁻¹² intensity cutoff has little numerical margin in direct subtraction.

## Leaving the quotient without changing the relative wavelength

For d=1/ε in 1,2,4,8, choose axial period 50d and add ρW to both arithmetic phases with ρ=±2π/(50d). The clock is unchanged. This preserves the relative phase gradient δ. We tested a=2, b=0,1,2 and four control preparations for each sign, scale and law. The resulting 24 active cases per law are a selected subset. The receiver averages across equal W residues before taking its original harmonic.

Let jₙ(w)=4 sin²(nw/2) and let J(w) be the corresponding axial eigenvalue for the chosen interaction. At the first tick the exact normalized mean is

    h²γ/2 × [
       .01 (4K + J(ρ))/25
       + .01 (2K + J(δ+ρ))/5
       + .01 K (5−√5) mean(χ²)/2 ].

Missing writes omit their term. The initial cross term sums to zero in W. The scalar implementation agreed within 3.73 × 10⁻¹⁸ and the modal calculation within 3.31 × 10⁻²³. For the full interaction J contains H j₅(ρ), which survives after division by ε² as ε shrinks. The unit term has a nonzero derivative at δ. In the blend, 4 j₁′(δ)+j₄′(δ)=0. Thus the signed difference between ±ρ, divided by ε², starts at order ε³ for the blended source and order ε for the unit source.

At d=8, a=b=2, the first-tick signed difference divided by ε² was 4.993 × 10⁻¹⁰ for unit and 2.464 × 10⁻¹³ for blend, a reduction by a factor of 2,027. The corresponding reduction for the signed clock phase shift difference at t=3.2 was only 4.86, with a sign reversal. The common free dispersion still distinguishes the two offsets. A cancellation in the interaction alone does not guarantee the same cancellation in a complete trajectory.

For the positive offset at d=8, a=b=2, the mean clock shifts relative to clock alone were −8.293, −5.421 and −5.398 in units of 10⁻¹⁰ radians for full, unit and blend. At t=.8 every law gave 24/24 neutral products even at 10⁻¹⁰. At t=3.2 and threshold 10⁻¹² the clock phase read 16, 18 and 16 of 24, respectively. Intensity read 24, 16 and 16. All losses were blanks at b=2. All 32 controls per law remained blank at these primary times.

## Independent reduction and reproduction

The [modal check](modal.md) writes the first counter pair as exp(iρW) times a five-periodic coefficient. Squared charged bond differences remove the common phase, keeping the neutral and second pair periodic. In the first pair the true axial phases exp(±inρ) remain in n-step differences. This gives a second method for the departure experiments using the clock residual directly. Its decisions agreed with those from the explicit axial arrays. The largest differences in the departure neutral, clock phase and intensity harmonics at their specified times were respectively 3.31 × 10⁻¹⁸, 1.35 × 10⁻¹⁵ and 8.00 × 10⁻¹⁵.

Run `sh replay.sh` for archived observations or `sh replay.sh --fresh` to regenerate all trajectories with Python 3 and C++17. The [protocol](protocol.md) specifies the cases. R126 reference files are read from ../../round126/joint. The archives follow acquire.py order. Scalar samples store the tick, physical peak, rotation angle and five real values each for neutral and real and imaginary clock profiles. Modal samples store five neutral and ten residual entries. Both are little-endian binary64. In observations.json l=0,1,2 denotes full, unit and blend.
