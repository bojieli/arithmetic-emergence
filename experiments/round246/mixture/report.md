# A fixed blend leaves little room for a gapless response

At .90c and resolution 64, all four tested axial binding corrections stay within 1% of the relativistic rate near the revised endpoint only when the full-law weight is roughly .0005845 or less. At the first threshold the predicted long-wave gapless response is about .0591% of the full-law response. Changing the action and resolving the lattice therefore do little to weaken the conflict for this family.

## One law, two consequences

Let λ interpolate from the revised short-bond coupling E to the full spatial coupling L, with the same λ for all modes. The scalar source coefficient is multiplied by

    ρ = 1 + λ(L/E−1).

At rest ρ=1. For speed β=v/c held fixed as spacing vanishes, L/E tends to Γ² with Γ=(1−β²)⁻¹ᐟ². In the dilute scalar binding reduction the normalized correction is then

    Γ ν(v)/ν(0) → [1+λ(Γ²−1)]⁴.

Exact agreement with 1 at any nonzero fixed speed in this dilute limit requires λ=0. The normalized long-wave gapless response is

    R₀ = λ + (1−λ) 4K/(K+25H),   K=K₀/d²,   H=1+K₀−K.

The factor four comes from .8·1²+.2·4², and the factor 25 from the fifth step. Thus R₀ tends to λ. At .90c a 1% dilute binding tolerance implies λ≤.0005842335. At .68c it gives λ≤.002895738. These results assume a single scalar coupling with one common mixing parameter.

## Finite action and spacing

We used the R129 axisymmetric traveling-envelope Newton calculation at both actions for each of two massive modes. The free dispersion, matched speed and curvatures are unchanged. The interaction scales the envelope radius by ρ⁻² and the field scale by ρ³. Its dimensionless fifth-power coefficient is multiplied by ρ⁸. Therefore the binding rate includes both the explicit ρ⁴ factor and the changed stationary eigenvalue. This test retains that nonlinear field contribution.

At .90c the most restrictive first 1% crossings across the four mode and action combinations were .00060139, .00058513 and .00058446 at d=8,32,64. The fractions of full gapless response at those crossings were .1034%, .0612% and .0591%. At d=64 the four crossings range from .00058446 to .00058682. At .68c the corresponding most restrictive crossings were .00243695, .00286713 and .00288858. No scanned setting with a 10% gapless response met the joint test. At λ=.1 and d=64 the normalized binding rate at .90c lies between 4.1396 and 4.1399.

The ten scanned mixing values increased the binding ratio monotonically at each setting. We bisected the first threshold in [0,.1]. The final bracket width is below 2.39×10⁻⁸. With twice the radial step, a local secant estimate differed from the fine midpoint by at most 1.16×10⁻⁸. Reducing the angular cutoff shifted the coarse estimate by less than 1.2×10⁻¹³. Repeating R129 at λ=0 gave relative differences below 2.23×10⁻¹⁶. The largest field peak was .0226.

The numerical scan cannot certify monotonicity between samples or outside its range. Its test concerns axial motion of fixed-action stationary envelopes at weak field. Finite packets, radiation, higher-order saturation and additional interacting fields lie outside the calculation. A model with different couplings for different species could avoid this specific constraint, but would need its own universality test.

Run `sh replay.sh` for stored checks. Set `SOLVE=1` to repeat the C++17 Newton calculations in a temporary directory.
