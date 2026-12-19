# A finite-energy tail can amplify coherent waves

The [two-dimensional static model](../../round111/envelope/report.md) allows a finite-energy exterior field Φ=H/r. The [neutral instability](../../round107/stability/report.md) raises a separate question about waves propagating through such a field. In a planar version of the tail an incident unit wave produced outgoing amplitudes of 21.38 and 21.35 at a special frequency. These channels carry opposite signed currents. Their growth preserves the signed flux.

This is a linear frequency-domain test on a prescribed periodic background. The numerical scattering problem includes every temporal component in the selected symmetry sector, with outgoing conditions on infinite vacuum leads. The radial calculation below is an approximation. Neither result demonstrates spontaneous temporal growth of a localized, freely evolving object. A variational minimum under changes of width cannot by itself rule out amplification in a different channel.

## The two waves and their coupling

Use d=2 and the normalized weights from the [envelope calculation](../../round111/envelope/report.md). The time step and nearest grid spacing are h=0.2. In the neutral sector the added charged interaction vanishes identically. A perturbation around the checkerboard can be written f+σg, where σ changes sign across every spatial bond. Over four ticks let f have multiplier exp(−iθ) and g have its negative. For a real frequency, the temporal second difference with either multiplier is self-adjoint in the four-sample inner product. Let H₊ and H₋ be the onsite derivative averaged over checker parities minus the appropriate temporal second difference. Let B be the diagonal matrix of half differences of the onsite derivatives. The spatial eigenvalue equation is

    λ f = H₊ f + B g
    λ g = (C − H₋) g − B f.

The opposite off-diagonal signs follow from Lσ=σ(C−L) for the positive spatial Laplacian L. The two modes have opposite signs in the conserved current even though their group velocities point in the same direction.

Write T(λ) for the four-step vacuum transfer trace. Solve T(λ*)+T(C−λ*)=0 at the long-wave crossing and put 2 cos θ=T(λ*). We find λ*≈0.00030570929739 and θ≈0.01398770758. For the normalized vacuum temporal eigenvectors u and v at the crossing, B at first order in the ordinary mean Φ is Φ times the diagonal vector 0.2 g₀/U, with U the checker carrier and g₀ its slowly varying neutral mode of mean one. The symbol g₀ here denotes a temporal vector, separate from the perturbation g. The overlap

    m = |u† diag(0.2 g₀/U) v| ≈ 0.0016167792

gives the two spatial eigenvalues λ* ± i m Φ to first order. They split in the imaginary direction because the off-diagonal product is negative. In the long-wave approximation write λ=a₀k² with a₀=1.5(1+0.04κ). The outward spatial growth coefficient per unit bias is m/(2a₀k*) with k*=√(λ*/a₀). The full lattice eigenvalue along the axis is 6[sin²(k/2)+κ sin²(hk/2)]. Solving the complex dispersion equation on the exact local reference gave imaginary wave numbers within 0.0026% of the leading prediction at |Φ|=0.0004 and 0.00004. The discrepancy grew to 0.55% at 0.04. Both signs give the same pair of exponents.

The two folded group velocities from the trace derivatives are approximately 1.22986 and 0.006834 in the long-wave convention. This makes the distinction between spatial and temporal amplification important. In the exterior solution of the projected field equation, H=√(a/b)≈195.354, where a includes the mean-square temporal normalization and b is the cubic restoring coefficient. The predicted spatial growth power relative to radial spreading is

    ν = m H /(2a₀k*) ≈ 7.344058.

An independent estimate using the earlier temporal growth rate per unit bias gives 0.00344651 H/√(v₁v₂) ≈ 7.344061. This conversion assumes a pair of modes with constant group velocities and coherent mixing at their crossing.

## Discrete scattering through a prescribed layer

To test the prediction without reducing the number of temporal modes, use a planar layer of physical length R and ordinary mean H f(x/R)/(R+x) inside it. Write s=x/R, z=min(1,4s,4−4s) and f=10z³−15z⁴+6z⁵. Outside the layer the mean is zero. At every location solve for the local reference with that mean, using the periodic parity conditions of round 107. A spatially varying external acceleration is implicit in maintaining this profile. The prescribed profile is independent of the perturbation. It leaves the tangent onsite derivative unchanged. No radial spreading applies in this geometry.

At the crossing the leading two-mode transport theory predicts outgoing amplitudes cosh I and sinh I in magnitude for a unit first-channel incident wave, with I=ν∫₀¹ f(s)/(1+s) ds. The predicted values are 21.39354 and 21.37016. They do not vary with R. In the discrete calculation we retain the unit and fifth hops along the longitudinal axis, with only checker parity in the transverse direction. There are eight temporal variables per longitudinal location. Each vacuum temporal eigenmode has a tenth-degree spatial characteristic polynomial, reduced to a fifth-degree equation in ρ+1/ρ. We retain all decaying solutions on each exterior lead plus the propagating modes directed outward. A separate incoming wave is specified on the left. Grouping five sites at a time gives a block tridiagonal solve with blocks of size 40. This procedure uses no fitted transmission or phase factors.

* With 5,000, 10,000, 20,000, 40,000 and 80,000 sites, the first transmitted amplitudes were 2.812, 20.335, 21.113, 21.324 and 21.378. At 5,000 the discrepancy reached 87% with a reflected first amplitude of 5.50. The leading approximation neglects reflections and finite-width effects. At 80,000 both transmitted amplitudes were within 0.075% of the prediction and each reflected amplitude was below 0.000217.
* A zero field transmitted unit amplitude within 3 × 10⁻¹³ with no conversion. At 40,000 sites, reversing the profile preserved the original transmitted complex amplitude and reversed the converted one. Halving the field gave 3.34497 and 3.19199 versus 3.34616 and 3.19324 predicted.
* All tests closed the signed current within 10⁻⁹. At the crossing, both lead modes have the same longitudinal eigenvalue and identical current factors apart from sign. With transmissions t₁,t₂ and reflections r₁,r₂, the diagnostic is |t₁|²−|t₂|²+|r₁|²−|r₂|²=1. It checks numerical consistency of a scattering solution and does not identify a positive conserved energy.

## Radial and frequency controls

For the growing combination in the continuum, two-mode radial approximation, remove the geometric spreading factor r⁻¹ᐟ² and set X equal to k* times r, with k* as above. The remaining amplitude y obeys

    y″ + [1 + 1/(4X²) − 2iν/X] y = 0.

The leading outgoing solution is exp(iX) X^ν. Initialize its logarithmic derivative at X=1,000, 4,000 or 16,000 and integrate through a doubling. Restoring geometric spreading gives the predicted factor 2^(ν−1/2)≈114.88593 for the growing combination. The computed factors at step 0.25 were 114.87823, 114.88546 and 114.88590. Changing the step to 0.5 changed the last result by less than 0.00008. This model is a prescribed annulus of the ideal tail at large radius. It does not establish that the field of any particular charged trial has reached that tail by these radii.

In a separate first-order planar transport control omit the taper, inject only the first mode, and introduce relative phase slip δ across the shell. After removing uncoupled oscillations, the equations on 0≤s≤1 are u′=ν exp(iδs)v/(1+s), v′=ν exp(−iδs)u/(1+s). At δ=0,5,50 and 500 radians the first-channel magnitude at exit was 81.240, 47.939, 1.012 and 1.00024. A detuned input rapidly loses the effect. At fixed frequency mismatch the slip grows with distance. Broad pulses need not have the gain of a coherent monochromatic input.

## Interpretation and replay

The cutoff-independent radial power is a property of the assumed asymptotic coefficient H/r and the crossing. The finite-layer comparison tests the full discrete tangent equation for a different, deliberately tapered profile. The two studies share their carrier and temporal crossing. They do not test a time-dependent self-generated field, packet depletion or feedback into the charged core. Amplification under a sustained incoming wave does not decide whether a compact initial disturbance grows at a fixed position.

See the [projection protocol](protocol.md) and [finite-layer protocol](slab.md). Run `python3 run.py` then `python3 slab.py` and `shasum -a 256 -c protocol.sha256 slab.sha256 replay.sha256`. The scripts use the cell definitions in round111/envelope/cell.py and the reference solver in round107/stability/diagnostic.py. They need Python 3 and a C++17 compiler. The byte check is machine dependent. The raw complex values in slab.json retain the left-boundary projection before incident-field subtraction. The reflected field magnitudes and flux use the subtracted values.
