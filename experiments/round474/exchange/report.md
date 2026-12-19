# R474 — Repairing the force between moving sources

**The minimal correction depends on the experiment.** For static transfer between transversely moving bodies, adding a signed momentum-current response to R465 passes *every collinear velocity test*. Crossed beams require a further quartic velocity term. The complete response has three positive and three negative static directions. Only two positive quadrupole directions propagate at the target light pole. A model retaining R465's breathing scalar with its original positive massless pole cannot pass this broader test by adding independent positive-energy mediators.

## Target and assumptions

Use the forward long-range exchange between conserved symmetric sources in three spatial dimensions. The benchmark is the linear metric kernel in R446 with common matter and tensor speed one, coupling normalized to rest attraction. **This target is an input.** Scalar gravity is itself allowed by Lorentz invariance. Agreement with the full tensor benchmark is a stronger demand than relativity, clock redshift or static lensing. All tests are classical weak response or its equivalent tree-level exchange. No nonlinear metric dynamics, equivalence principle or emergence from arithmetic is assumed or established.

Use signature (−,+,+,+), transfer (ω,0,0,k), k≠0. Suppress a common positive coupling and count attraction as positive in the exchange kernel. We analyze the coefficient of the weak interaction, with common external state normalizations and the massless denominator divided out when comparing static angular dependence. The target numerator is

    2 T₁: T₂ − tr(T₁) tr(T₂)

with Lorentz contractions. This agrees with solving the R446 kinetic equations on conserved sources. At zero frequency point probes travel in the transverse plane. Normalize by T₁⁰⁰ T₂⁰⁰ and take their velocities v,w. Write a=|v|², b=|w|², d=v·w. Exact soft exchange gives

    K_tensor = 2(1−d)² − (1−a)(1−b)
             = 1+a+b−4d+(2d²−ab).
    K_465    = (1+a)(1+b).
    ΔK       = −4d − 2(ab−d²).

Thus the order-two repair is −4 v·w. The remaining error is −2|v×w|² at order four, zero for every collinear pair. When both sources are parallel, antiparallel, or one is at rest, those tests are completely blind to the last term. The formula uses energy normalization, keeping no hidden γ expansion.

A fit to 80 synthetic pairs in the seven-dimensional parity-even, symmetric polynomial family [1,a+b,d,a²+b²,(a+b)d,ab,2d²−ab] returns [1,1,−4,0,0,0,1] at full rank. The target generated these pairs. The independent check was to solve the gauge-degenerate R446 kinetic equations on 300 held-out random velocity and mass pairs. Maximum normalized absolute error was 5.33×10⁻¹⁵. This verifies algebra and conventions, not the origin of the tensor law.

| Equal speeds 0.5 | R465 | Add current | Also add quadrupole | Full target |
|---|---:|---:|---:|---:|
| Parallel | 1.5625 | .5625 | .6250 | .5625 |
| Orthogonal | 1.5625 | 1.5625 | 1.5000 | 1.4375 |
| Opposite | 1.5625 | 2.5625 | 2.6250 | 2.5625 |

Here the quadrupole is 2d²−ab=ab cos(2θ). The last correction subtracts ab from the scalar sector. At speeds .5, .25, .125, .0625 the maximum errors after adding current were .125, .0078125, .00048828, .00003052, confirming fourth-order suppression.

## Which components are necessary?

At fixed spatial transfer the normalized source features are [1,a], the two entries of v, and [vₓ²−vᵧ²,2vₓvᵧ]. The scalar block is [[1,1],[1,0]], the current block −4I₂, and the quadrupole block I₂. Thirty-two varied velocities give rank six and signature (3+,3−). Restriction to one speed lowers the rank to five. A sufficient *static* extension retains the R465 scalar response, introduces two negative current directions and one negative scalar direction coupled to a, and adds both positive quadrupole directions. The correction has rank five, minimal among factorizations into independent rank-one response channels. Rank is counted at fixed transfer. This does not count local fields in position space.

For independent, regular physical oscillators with positive potential stiffness H and reciprocal linear source coupling g, eliminating the static coordinates gives gᵀH⁻¹g, a positive semidefinite Gram kernel. No sum of these at fixed k produces the negative directions. Velocity-dependent source contacts, canonical momentum shifts and auxiliary constraints need separate treatment. The signature alone does **not** demand ghosts. A nondynamical constraint with signed response carries no kinetic pole. Static measurements alone even allow all six channels to be instantaneous, at the cost of no evidence of wave propagation.

## The dynamical test

Write u=ω/k, s=1−u². Conservation fixes Tᶻν=uT⁰ν. The independent sources are ρ=T⁰⁰, j=(T⁰ˣ,T⁰ʸ), t=Tˣˣ+Tʸʸ and h=(Tˣˣ−Tʸʸ,2Tˣʸ). Direct contraction reduces the benchmark exchange to

    [s ρ₁ρ₂ + ρ₁t₂ + t₁ρ₂ − 4 j₁·j₂]/k²
    + h₁·h₂/(k²−ω²).

This is a constructive reduced realization. The first line is instantaneous in time including a second-time derivative, with spatial inverse Laplacians. The second is the response of two canonical waves with positive energy and real sources h. No propagating time or vector polarization is necessary. At fixed k the transverse basis is tied to k. Making this a local theory of unconstrained graph variables is a separate task. R446's imposed local gauge extension is a sufficient example. Its positive TT kinetic sign follows from its quadratic form. The scalar and current terms of that example are constrained. These results say nothing about global positivity after coupling to strong sources.

Tests used 60 random source pairs per u, with u=0,.31,.82,.95,.99,.999,.99999,1.01,1.4. The reduced expression, full pseudoinverse and a second solve with 3GGᵀ added along the gauge columns all agree with the Lorentz contraction. Maximum error divided by max(1,|target|) was below 2.5×10⁻¹⁴ through .95. At .99999 the gauge-fixed inverse reaches 1.9×10⁻¹⁰. Multiplication by k²−ω² leaves four eigenvalues tending to zero and two +1. Agreement through static velocity order four alone could not infer the sign or rank of this pole.

### A retained scalar cannot be hidden by positive additions

Take the regular conserved beam pattern T⁰⁰=1, T⁰ᶻ=u, Tᶻᶻ=u², all other entries zero. It is a positive cold stream comoving with its modulation for u<1. R465's β=2 point-probe vertex divided by the same source normalization is J=1+u². This follows also from T⁰⁰+ΣTⁱⁱ for a forward free wave. The full tensor exchange multiplied by k²−ω² gives s², whereas the independent R465 breathing wave gives (1+u²)². Their difference is −4u². At u=.99999 the comparison is 4×10⁻¹⁰ versus 3.99992. The test approaches the soft limit at fixed velocity before taking the null limit.

An additional positive-energy real wave coupled reciprocally gives a nonnegative diagonal residue. Instantaneous terms regular at the cone cannot cancel a pole. Hence this scalar must lose its coupling on the cone, mix into a constrained sector, or otherwise change its response. Simply appending positive radiating fields while keeping its old pole cannot work. This is a statement about matching arbitrary conserved-source exchange under these assumptions, not an impossibility theorem for scalar theories generally.

## Discriminating experiment with actual waves

Use two independent equal-mass scalar pairs on a periodic length 4π/q. Each pair is

    (φ₁,φ₂) = √2 cos(qz/2+δ/2) (cos(P·x−Et), sin(P·x−Et))
    E² = 1 + P² + q²/4.

These are exact free modes with a static density fringe and transverse current. Compute their canonical stress by spectral differentiation. Also compute the R465 source from φ²+2|∇φ|², not an on-shell point approximation. Take just the cross-response at q, excluding the uniform background. Reverse one fringe from relative phase zero to π. Half the difference isolates the interaction amplitude in our normalization after dividing out the geometric factor, coupling, 1/q² and both energy-density fringe amplitudes. The quadrature phase π/2 gives zero within 10⁻¹⁰. In an actual simulation this quantity could be inferred from the phase-dependent interaction energy in the weak-drive limit. The present experiment solves the linear field kernel on free sources, without nonlinear trajectory evolution.

At limiting transverse speeds .5 compare the angular contrast

    C₂ = [K(0)+K(π)−K(π/2)−K(3π/2)]/4.

The target gives **1/16**, both scalar and scalar plus current give **zero**. This holds across q=.2 down to .00625 and 32 or 128 spatial samples to printed precision. The isotropic contact terms depend on q. Orthogonal amplitudes at q=.00625 are 1.562463 for the current repair and 1.437529 for the target, converging to 1.5625 and 1.4375. One stationary probe gives 1.249961 and 1.250034. The angular mean residual at q=.2 even has the wrong sign, +.004775 rather than the asymptotic −.0625. It falls to −.062434 at .00625. Multiple orientations and momentum transfers are essential.

## Replay and decision

Run exchange.py, grating.py and residue.py with Python and NumPy in this directory. The interpreter was ../../round408/clocks/.venv/bin/python. They reuse R446's local kinetic basis by loading the definitions at the beginning of its experiment.py. Corresponding text files contain the complete outputs. CPU only. No pending jobs.

For a future microscopic proposal ask first whether crossed gratings have this quadrupole and the correct isotropic remainder. Then drive a longitudinal source near its light cone and check whether an extra scalar pole persists. These tests distinguish a phenomenological static match from a candidate with the required moving-source response.
