# Binding energy, physical size and wave propagation

A dilute self-bound envelope in the R365 scalar theory gives two tests of uniform-background response. Within the leading approximation both tests reduce to the same equation. Requiring them therefore supplies only one independent constraint. The original family selects a wave response 4/3 times the clock response. A permitted change in clock curvature removes that selection.

## Reduction and assumptions

Write s for a uniform displacement, N for the rest-frequency multiplier and v for the acoustic speed. In vacuum N=v=N′=1. The gradient energy of a slowly varying static displacement is exp(2C)|∇s|²/2. Define χ by dχ/ds=exp(C), χ(0)=0. This canonical static coordinate matters because its gradient energy is fixed. It is harmonic in a source-free static region at leading derivative order.

Take one positive-frequency band with vacuum rest frequency m and small momentum. Its frequency is mN + v²k²/(2mN) at leading order. Treat its integrated action A as fixed and its density as the source m(dN/dχ)|ψ|². This assumes slow modulation, no substantial resonant conversion, instantaneous static field adjustment and negligible contact terms. Eliminating the field in three dimensions gives the leading effective energy

    E = mNA + K T − D I
    K = v²/N,        D = (dN/dχ)².

T is the vacuum gradient term ∫|∇ψ|²/(2m). I is the double integral of |ψ(x)|²|ψ(y)|²/|x−y| times m²/(8π) in canonical units. Only ratios of coefficients enter. This is a formal weak-binding reduction. The microscopic real-field law has no established exact wave-action invariant. Existence, lifetime and formation of corresponding lattice objects remain open.

## Two observables, one constraint

At fixed A dilation by R makes T scale as R⁻² and I as R⁻¹. Rescaling the entire variational problem therefore gives the positive binding magnitude B=mNA−E and RMS radius R relative to vacuum values B₀ and R₀.

    B/B₀ = D²/K,      R/R₀ = K/D
    B/(NB₀) = (D/v)²,      RN/(R₀v) = v/D.

A composite energy response proportional to total energy across different binding fractions requires B to scale with N. A material length tracking the distance a wave travels in one rest-clock cycle requires R to scale with v/N. Both hold throughout a connected interval containing vacuum exactly when D=v on that interval. At one background a derivative test constrains only the local logarithmic slopes. The two tests above are dependent by a dilation identity. These arguments refer to a homogeneous external background across the object. They do not establish inertial mass or free fall.

## Vacuum derivative

In the [seven-node family](../../round365/cone/report.md), t=tanh s and C=tanh[4(d−1)t]/4. Extend the kinetic exponent from t to t+h t² so that N=exp(t+h t²) and v=N exp(C). This preserves the uniform group-speed proof because N/v is unchanged. At zero background the slopes are

    (log K)′ = 2d−1,    (log D)′ = 4−2d+4h
    (log B)′ = 9−6d+8h,    (log R)′ = 4d−5−4h.

Matching the rest slope one requires d=4(1+h)/3. With h=0 the result is 4/3. With d=2 it requires h=1/2. Choosing h for that reason is a fit. It cannot count as a prediction of the light deflection.

The [protocol](protocol.md) specified five tests. At spacing .01, outer radius 64 and background increment .0002 the numerical binding slopes at h=0 were 3.000006, 0.999998, −3.000017 and −9.000032 for d=1,4/3,2,3. At d=2,h=.5 we measured 0.999995 and radius slope 1.000009. All met .002 absolute tolerance. The small quantity with a negative slope is the magnitude of binding, not the total energy.

We used vacuum units in which the radial gradient and Coulomb coefficients are one. The normalized reduced radial wave u vanishes at both ends. At each iteration build the spherical potential by summing u²/max(r,r′) and take the lowest tridiagonal eigenvector with potential −2D times this sum. Each side of the finite difference starts afresh. The code uses the unscaled grid rather than the predicted dilation. The final vacuum virial discrepancy relative to T was 6.12 × 10⁻⁶ and the eigenvector residual was below 7 × 10⁻¹². The scores (`scores.txt`) include mesh and box checks.

## Finite backgrounds and ray test

In a [follow-up](follow.md), impose the [R362 comparison clock](../../round362/rod/report.md) N=(1+χ/2)/(1−χ/2) with χ=−μ/r. Its binding-compatible speed is (1−χ/2)⁻⁴. The Schwarzschild comparison has speed (1−χ²/4) times that value. Their first derivatives agree at zero. At χ=−.2 the radial solution gives normalized binding 1.000001 and normalized radius 0.999998 for the compatible rule, versus 1.020306 and 0.989997 for the comparison rule. Across four nonzero backgrounds the largest fine-grid absolute error against the scaling calculation was below .000003.

Write ε=μ/b for impact parameter b. In the two optical laws, 1/v=1+2μ/r+a(μ/r)²+… with a=3/2 or 7/4. For u=b/r the central ray equation is u″+u=2ε+(4+2a)ε²u+… in polar angle, with incoming u=0,u′=1. Expanding the next zero gives deflection 4ε+π(2+a)ε². Thus the coefficients are 7π/2 and 15π/4.

Direct ray integration uses H=v|p|=1, with signed ε, and no inserted deflection. The first endpoint at 10,000 impact lengths missed (`first.txt`) the .00001 tolerance on the quadratic coefficient divided by π. We retained that miss. Increasing distances fourfold twice reduced the error fourfold each time. Extrapolating linearly in inverse endpoint distance gave 3.500000 and 3.750000 for both adjacent pairs. Output (`follow.txt`) includes the raw endpoint values. This is a tension between prescribed static profiles and universal weak scalar binding over a range of backgrounds. It is not a test of self-gravitating matter in general relativity. A different clock function, extra field or breakdown of the reduction changes the comparison.

Run bash remote.sh to reproduce the final cloudml CPU calculations. The first failed ray result is also reproduced as the first finite-endpoint ray row.
