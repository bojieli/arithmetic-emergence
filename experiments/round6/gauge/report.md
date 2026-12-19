# From a central phase to moving modular flux

**Result.** A reversible finite arithmetic rule can carry two transverse waves with a controlled Maxwell limit. Gauge covariance, charge continuity and Gauss constraints hold exactly modulo q even when that limit fails. A fixed alphabet can freeze a nonzero transverse wave forever.

## Inputs and rule

Choose a periodic cubic grid with three commuting shifts, a clock, an odd modulus q, oriented links, square faces and the Euclidean counting inner product. These are assumptions. Write D for the forward differences, C = D × for curl, and * for the counting adjoint. Store the phase exponent A and staggered electric variable E on links in ℤ/q. The phase factor is exp(2πi A/q). The oriented face exponent is B = C A. On an xy square the two orders of covariant shifts differ by the plaquette phase exp(2πi B_z/q). Thus constant B_z realizes the central commutator. With q = N = 7, A_y = 2x gives B_z = 2 everywhere, including across the seam. With E zero this is a fixed point. In general the phase is now position dependent and need not commute with translations.

Let R_d take the centered integer representative, divide by d and round to nearest with ties toward zero. This is a chosen operation on representatives, not division in the ring. With prescribed integrated link current J and charge ρ, update modulo q by

    E' = E + C* R₂(B) − J
    A' = A − R₂(E')
    ρ' = ρ − D* J.

The current convention uses D* as divergence. Each shear reverses by subtraction in the opposite order given the current history. Gauge shifts A → A + Dχ with time-independent χ leave B unchanged and commute with the update. The identities C D = 0 and D·C = 0 imply D*E−ρ is invariant and D·B = 0. Rounding **before** the adjoint curl preserves the first identity even though rounding is nonlinear. Charge conservation is imposed through the current update. The model does not derive matter dynamics, a coupling constant, a geometry, a preferred clock, quantized photons, or a unique action from the original commutator.

## Exact controls

* On a full 5³ grid with q = 101, random gauge shifts, initial links and 32 current steps, every gauge, Gauss, continuity and magnetic divergence test passed exactly modulo q. Running the inverse recovered both initial fields. As ordinary integers, the centered magnetic divergence was nonzero at 1,766 of 4,000 site-times. Modular constraints alone cannot justify a smooth real lift.
* On a 7³ grid with q = 1,000,003, three successive currents of 1,000 along x, y, z and eight free steps left charges +1,000 at the origin and −1,000 at (1,1,1), with zero elsewhere. The integer Gauss and magnetic constraints held throughout.
* At fixed q, choose only A_y = round((q/16) cos(2πx/N)), with E zero. For N > 2πq/16 every adjacent unrounded difference is below one. Hence B_z takes only 0, ±1 and R₂(B) vanishes identically. At q = 257, N = 256 the script verifies a nonzero frozen pattern. The fixed-q obstruction here concerns this rule and preparation.

## Controlled limit

In the unwrapped, current-free regime divide all fields by q. Dropping bounded rounding errors gives a real leapfrog step with a = 1/2,

    E' = E + a C* B,       B' = B − a C E'.

At wave vector k put ξᵢ = exp(ikᵢ)−1 and p = ‖ξ‖. Then C*C = p²I−ξξ*. The transverse space has two complex dimensions for p ≠ 0, both with phase advance θ = 2 asin(p/4). The speed approaches 1/2 in mesh units. This speed came from the chosen shears.

**Error bound for the tested family.** In normalized spatial RMS norm the real update conserves

    ‖E‖² + ‖B‖² + a Re ⟨C E,B⟩.

Direct expansion verifies the identity. Since ‖C‖ ≤ √12, the form is uniformly equivalent to squared norm with constants 1 ± a√12/2. The two roundings introduce a one-step perturbation bounded by a constant times 1/q in RMS, since each centered rounding error is at most 1/(2q) and the stencil is fixed. Including initial quantization gives O((1+T)/q) through T steps for the lifted fields. This estimate does not claim exact conservation of the modular model's real energy.

For the tested waves T = N/2, field amplitudes scale as p = Θ(1/N), and the signal-normalized RMS error is O(N²/q). The no-wrap assumption for this family is self-consistent for large N at q = N⁴+1. Run the rounded evolution on unrestricted integers first. Along the invariant plane sector there are N distinct sites, so the maximum field error is bounded by √N times RMS, or O(N^(3/2)/q). The real normalized fields are O(1/N), hence the integer E and B remain inside the centered interval. A can always be reduced modulo q without changing B modulo q. At the tested sizes the script also checks the lifted constraints and bounds all representatives below q/6 in magnitude. The expansion θ = |k|/2 + O(|k|³) adds O(N⁻²) phase error, giving total O(N⁻²) at the chosen q. This suffices for the specified smooth modes and fixed physical duration. No minimal modulus growth rate is asserted.

## Two independent launches

Use k = 2π(1,2,−1)/N. The site argument j = x+2y−z modulo N is preserved as a one-dimensional indexing of the plane sector, even under pointwise rounding. The code evolves its N real samples by integer shifts, retaining generated harmonics. Choose orthonormal transverse vectors f proportional to (−conj ξ₂,conj ξ₁,0) and g proportional to conj(ξ × f). For each u in f,g set A to the nearest integer to (q/16) Re[u exp(2πij/N)], and E = −C*R₄(B). In the real scheme this staggered start gives a standing wave proportional to cos(Tθ).

Measure the complex spatial Fourier amplitude of B with factor 2/N. Project onto the two orthogonal columns ξ × f, ξ × g and divide by (q/16)p². The resulting two-by-two response should approach cos(π√6/2) I ≈ −0.760926 I. This is an amplitude test on two specified launches. The nonlinear finite rule has no assumed superposition principle.

| N | Max entry error, q = N⁴+1 | Absolute determinant | Max entry error, q = 257 |
|---:|---:|---:|---:|
|16|0.024496|0.61680|0.1531|
|32|0.006096|0.58832|0.2099|
|64|0.001514|0.58131|0.3186|
|128|0.00037745|0.57958|0.2916|
|256|0.00009418|0.57915|1.7580|

The fixed-q determinant was still 0.98752 at N = 256 despite the wrong response sign in the first channel. Two independent detected amplitudes alone do not establish correct propagation. The refined result tests both the relative amplitudes and the time evolution against a known target.

Run `python3 run.py` to regenerate `results.json` with the standard library. Evolution and modular checks use integers. Trigonometric launch generation and Fourier diagnostics use floating point. These are deterministic computations.
